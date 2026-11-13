#!/usr/bin/env python3
"""QuantWiki helper: progress tracking, review scheduling and logging.

Run from the vault root:  python3 .claude/scripts/wiki.py <command> [options]

  find "<query>" [--all]                 fuzzy search topic titles and aliases
  new "<Title>" --subject <slug> [--origin gap] [--priority high] [--section "<MOC section>"] [--alias X ...]
  gap "<Title>" --question "<q>" [--gist "<answer>"] [--new]
  learned "<Title>"
  review "<Title>" --confidence N --score "x/y" [--method quiz] [--notes "..."]
  mistake "<Title>" --question "..." --answer "..." --correct "..."
  problem-result "<Problem>" --result solved|partial|failed [--notes "..."]
  log "<text>" [--section Plan|Sessions|Reflections]
  today [--limit 8]
  progress [--days 7]
  check

Set WIKI_TODAY=YYYY-MM-DD to simulate another date (for testing).
"""

import argparse
import datetime as dt
import difflib
import json
import os
import re
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]
CURRICULUM_DIR = VAULT / "01-Curriculum"
TOPICS_DIR = VAULT / "02-Topics"
PROBLEMS_DIR = VAULT / "03-Problems"
MISTAKES_FILE = VAULT / "00-Dashboard" / "Mistakes.md"
DAILY_DIR = VAULT / "06-Log" / "Daily"
QUESTIONS_DIR = VAULT / "06-Log" / "Questions"
STUDY_PLAN = CURRICULUM_DIR / "Study Plan.md"
SKIP_DIRS = {".obsidian", ".claude", ".git", ".trash", "Templates"}

INTERVALS = {1: 1, 2: 3, 3: 7, 4: 21, 5: 60}  # days until next review, by confidence
MAX_INTERVAL = 180
STATUSES = ("not-started", "learning", "reviewing", "mastered")
PRIORITY_RANK = {"high": 1, "medium": 2, "low": 3}
ORIGINS = ("curriculum", "gap")
PROBLEM_RESULTS = ("unattempted", "solved", "partial", "failed")
STUB_MARKER = "[!todo] Stub"
MEDIA_EXT = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf", ".mp4", ".webm", ".mp3"}
TOPIC_FIELDS = (
    "type", "subject", "phase", "order", "status", "confidence", "priority", "origin",
    "verified", "created", "last_reviewed", "next_review", "review_count", "gap_count",
    "last_asked", "mistake_count", "prerequisites", "aliases",
)
TRACKING_SECTIONS = ("## My Notes", "## Questions I've Asked", "## Mistakes", "## Review History")
REVIEW_TABLE = ["| Date | Method | Score | Confidence | Notes |", "|---|---|---|---|---|"]


def parse_date(value):
    if isinstance(value, dt.date):
        return value
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(value or ""))
    if not m:
        return None
    try:
        return dt.date(*map(int, m.groups()))
    except ValueError:
        return None


TODAY = parse_date(os.environ.get("WIKI_TODAY")) or dt.date.today()
DAY = dt.timedelta(days=1)


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def now_hm():
    return dt.datetime.now().strftime("%H:%M")


def rel(path):
    return str(Path(path).relative_to(VAULT))


def cell(text):
    """Make text safe for a single Markdown table cell."""
    return " ".join(str(text or "").split()).replace("|", "\\|")


# ---------------------------------------------------------------- frontmatter

FM_RE = re.compile(r"\A---\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)


def _split_list(inner):
    items, buf, quote, depth = [], "", None, 0
    for ch in inner:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
        elif ch in "\"'" and not buf.strip():
            quote = ch
            buf += ch
        elif ch == "[":
            depth += 1
            buf += ch
        elif ch == "]":
            depth -= 1
            buf += ch
        elif ch == "," and depth == 0:
            items.append(buf)
            buf = ""
        else:
            buf += ch
    if buf.strip():
        items.append(buf)
    return [x.strip() for x in items]


def parse_scalar(raw):
    v = raw.strip()
    if v in ("", "null", "~"):
        return None
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        if v[0] == '"':
            try:
                return json.loads(v)
            except ValueError:
                pass
        return v[1:-1]
    if v.startswith("[") and v.endswith("]") and not v.startswith("[["):
        return [parse_scalar(x) for x in _split_list(v[1:-1])]
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if v in ("true", "false"):
        return v == "true"
    return v


def parse_frontmatter(block):
    data, key = {}, None
    for line in block.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):(.*)$", line)
        if m:
            key = m.group(1)
            data[key] = parse_scalar(m.group(2))
            continue
        m = re.match(r"^\s*-\s+(.*)$", line)
        if m and key:
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(parse_scalar(m.group(1)))
    return data


def fmt_value(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, dt.date):
        return v.isoformat()
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(json.dumps(str(x), ensure_ascii=False) for x in v) + "]"
    s = str(v)
    if not s:
        return ""
    if (re.search(r"[:#\[\]{}&*!|>'\"%@`,]", s) or s != s.strip()
            or s.lower() in ("true", "false", "null", "yes", "no") or re.fullmatch(r"-?\d+(\.\d+)?", s)):
        return json.dumps(s, ensure_ascii=False)
    return s


def render_frontmatter(fields):
    return "\n".join(f"{k}: {fmt_value(v)}".rstrip() for k, v in fields.items())


def set_field(block, key, value):
    line = f"{key}: {fmt_value(value)}".rstrip()
    lines = block.split("\n") if block else []
    for i, existing in enumerate(lines):
        if re.match(rf"^{re.escape(key)}:", existing):
            j = i + 1
            if existing.split(":", 1)[1].strip() == "":  # drop a block-style list under the key
                while j < len(lines) and re.match(r"^\s*-\s", lines[j]):
                    j += 1
            lines[i:j] = [line]
            return "\n".join(lines)
    lines.append(line)
    return "\n".join(lines)


# ---------------------------------------------------------------- sections

def _lines_outside_fences(lines):
    fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            yield i, line


def section_range(lines, heading):
    """(first content line, end line) of `heading`'s section, or None."""
    start = None
    for i, line in _lines_outside_fences(lines):
        if start is None:
            if line.rstrip() == heading:
                start = i + 1
        elif re.match(r"^#{1,2} ", line):
            return start, i
    return (start, len(lines)) if start is not None else None


def section_text(body, heading):
    lines = body.split("\n")
    rng = section_range(lines, heading)
    return "\n".join(lines[rng[0]:rng[1]]) if rng else None


def append_to_section(body, heading, new_lines, before=None):
    """Append lines at the end of `heading`'s section, creating the section if needed
    (just before the `before` heading if given and present, else at the end)."""
    lines = body.split("\n")
    if section_range(lines, heading) is None:
        anchor = None
        if before:
            for i, line in _lines_outside_fences(lines):
                if line.rstrip() == before:
                    anchor = i
                    break
        if anchor is None:
            while lines and lines[-1].strip() == "":
                lines.pop()
            lines += ["", heading, ""]
        else:
            lines[anchor:anchor] = [heading, ""]
    start, end = section_range(lines, heading)
    j = end
    while j > start and lines[j - 1].strip() == "":
        j -= 1
    lines[j:j] = list(new_lines)
    k = j + len(new_lines)
    if k < len(lines) and lines[k].strip() != "":
        lines.insert(k, "")
    text = "\n".join(lines)
    return text if text.endswith("\n") else text + "\n"


# ---------------------------------------------------------------- notes

class Note:
    def __init__(self, path):
        self.path = Path(path)
        self.text = self.path.read_text(encoding="utf-8")
        m = FM_RE.match(self.text)
        if m:
            self.fm_block, self.body = m.group(1), self.text[m.end():]
            self.fm = parse_frontmatter(self.fm_block)
        else:
            self.fm_block, self.body, self.fm = None, self.text, {}

    @property
    def title(self):
        return self.path.stem

    def get(self, key, default=None):
        v = self.fm.get(key)
        return default if v is None else v

    def num(self, key, default=0):
        try:
            return int(self.fm.get(key))
        except (TypeError, ValueError):
            return default

    def date(self, key):
        return parse_date(self.fm.get(key))

    def set(self, key, value):
        self.fm[key] = value
        self.fm_block = set_field(self.fm_block or "", key, value)

    def save(self):
        text = self.body if self.fm_block is None else f"---\n{self.fm_block}\n---\n{self.body}"
        self.path.write_text(text, encoding="utf-8")


def iter_md(root=VAULT):
    for p in sorted(Path(root).rglob("*.md")):
        if not SKIP_DIRS.intersection(p.relative_to(VAULT).parts):
            yield p


def topic_notes():
    return [n for n in map(Note, iter_md(TOPICS_DIR)) if n.get("type") == "topic"]


def problem_notes():
    if not PROBLEMS_DIR.exists():
        return []
    return [n for n in map(Note, iter_md(PROBLEMS_DIR)) if n.get("type") == "problem"]


def subjects():
    out = {}
    for p in sorted(CURRICULUM_DIR.glob("*.md")):
        n = Note(p)
        if n.get("type") == "moc" and n.get("subject"):
            out[n.get("subject")] = {"phase": n.num("phase"), "folder": n.get("folder"),
                                     "moc": n.title, "path": p}
    return out


def status_for(confidence):
    if confidence <= 0:
        return "not-started"
    return "learning" if confidence <= 2 else "reviewing" if confidence <= 4 else "mastered"


def priority_key(n):
    return PRIORITY_RANK.get(n.get("priority"), 2)


# ---------------------------------------------------------------- search

STOPWORDS = {"a", "an", "and", "are", "between", "difference", "do", "does", "explain", "for", "how", "in", "is",
              "of", "on", "the", "to", "vs", "what", "when", "why", "with"}


def _norm_tokens(s):
    toks = re.sub(r"[^a-z0-9]+", " ", str(s).lower()).split()
    toks = [t[:-1] if len(t) > 3 and t.endswith("s") else t for t in toks]
    return [t for t in toks if t not in STOPWORDS] or toks


def _same_token(x, y):
    return x == y or (min(len(x), len(y)) >= 5 and difflib.SequenceMatcher(None, x, y).ratio() >= 0.85)


def match_score(query, name):
    q, n = set(_norm_tokens(query)), set(_norm_tokens(name))
    if not q or not n:
        return 0.0
    if q == n:
        return 1.0
    common_q = {t for t in q if any(_same_token(t, u) for u in n)}
    common_n = {u for u in n if any(_same_token(t, u) for t in q)}
    if not common_q:
        ratio = difflib.SequenceMatcher(None, " ".join(sorted(q)), " ".join(sorted(n))).ratio()
        return ratio if ratio >= 0.85 else 0.0  # near-identical spelling only
    covered = len(common_q) / len(q)
    jaccard = len(common_n) / len(q | n)
    score = 0.6 * covered + 0.4 * jaccard
    if common_n == n:  # the whole name/alias appears in the query
        score = max(score, 0.8)
    return score


def search(query, notes, limit=6, threshold=0.4):
    scored = []
    for n in notes:
        names = [n.title] + [str(a) for a in (n.get("aliases") or []) if a]
        scored.append((max(match_score(query, x) for x in names), n))
    scored.sort(key=lambda t: -t[0])
    return [(s, n) for s, n in scored[:limit] if s >= threshold]


def resolve(title, root=TOPICS_DIR):
    candidates = list(map(Note, iter_md(root))) if Path(root).exists() else []
    for n in candidates:
        if n.title.lower() == title.lower():
            return n
    for n in candidates:
        if title.lower() in [str(a).lower() for a in (n.get("aliases") or [])]:
            return n
    hints = [n.title for _, n in search(title, candidates, limit=3)]
    die(f"no note named '{title}' in {rel(root)}/." + (f" Did you mean: {', '.join(hints)}?" if hints else ""))


# ---------------------------------------------------------------- logs

def daily_log(text, section="Sessions"):
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    path = DAILY_DIR / f"{TODAY}.md"
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        path.write_text(f"---\ntype: daily\ndate: {TODAY}\n---\n# {TODAY}\n\n## Plan\n\n## Sessions\n\n## Reflections\n",
                        encoding="utf-8")
    n = Note(path)
    n.body = append_to_section(n.body, f"## {section}", [f"- {now_hm()} — {text}"])
    n.save()


def append_line(path, line):
    text = path.read_text(encoding="utf-8")
    if text and not text.endswith("\n"):
        text += "\n"
    path.write_text(text + line + "\n", encoding="utf-8")


def log_question(question, title, kind):
    QUESTIONS_DIR.mkdir(parents=True, exist_ok=True)
    path = QUESTIONS_DIR / f"{TODAY} Questions.md"
    if not path.exists():
        path.write_text(f"---\ntype: question-log\ndate: {TODAY}\n---\n# Questions — {TODAY}\n\n"
                        "| Time | Question | Topic | New/Existing |\n|---|---|---|---|\n", encoding="utf-8")
    append_line(path, f"| {now_hm()} | {cell(question)} | [[{title}]] | {kind} |")


# ---------------------------------------------------------------- note creation

def topic_frontmatter(**overrides):
    fields = dict.fromkeys(TOPIC_FIELDS)
    fields.update(type="topic", status="not-started", confidence=0, priority="medium", origin="curriculum",
                  verified=False, created=TODAY.isoformat(), review_count=0, gap_count=0, mistake_count=0,
                  prerequisites=[], aliases=[])
    fields.update(overrides)
    return fields


def render_topic(title, fields):
    if fields.get("origin") == "gap":
        lead = "> [!todo] Stub — created from a question you asked. Copy the command below and send it to Claude to write the full note."
    else:
        lead = "> [!todo] Stub — not written yet. Copy the command below and send it to Claude to generate the study note."
    # A fenced block (not inline code) so Obsidian shows a copy button: one tap copies the command.
    marker = f"{lead}\n> ```\n> /learn {title}\n> ```"
    tracking = "\n\n".join(TRACKING_SECTIONS[:-1])
    return (f"---\n{render_frontmatter(fields)}\n---\n# {title}\n\n{marker}\n\n{tracking}\n\n"
            f"{TRACKING_SECTIONS[-1]}\n" + "\n".join(REVIEW_TABLE) + "\n")


def add_to_moc(moc_path, title, section):
    moc = Note(moc_path)
    if f"[[{title}]]" in moc.body:
        return
    moc.body = append_to_section(moc.body, f"## {section}", [f"- [[{title}]]"], before="## Progress")
    moc.save()


# ---------------------------------------------------------------- commands

def cmd_find(a):
    notes = list(map(Note, iter_md())) if a.all else topic_notes()
    hits = search(a.query, notes)
    if not hits:
        print(f"No match for '{a.query}'.")
        return
    for s, n in hits:
        info = (f"[{n.get('subject')}] {n.get('status')} conf {n.num('confidence')}"
                if n.get("type") == "topic" else f"[{n.get('type', 'note')}]")
        print(f"{s:.2f}  {n.title}  {info}  ({rel(n.path)})")


def cmd_new(a):
    subs = subjects()
    if a.subject not in subs:
        die(f"unknown subject '{a.subject}'. Known: {', '.join(subs)}")
    title = " ".join(a.title.split())
    if re.search(r'[\\/:*?"<>|#^\[\]]', title):
        die('title contains a character Obsidian does not allow in note names (\\ / : * ? " < > | # ^ [ ])')
    clash = [p for p in iter_md() if p.stem.lower() == title.lower()]
    if clash:
        die(f"a note with this name already exists: {rel(clash[0])}")
    sub = subs[a.subject]
    gap = a.origin == "gap"
    orders = [n.num("order") for n in topic_notes() if n.get("subject") == a.subject]
    fields = topic_frontmatter(
        subject=a.subject, phase=sub["phase"], order=max(orders, default=0) + 1, origin=a.origin,
        priority=a.priority or ("high" if gap else "medium"), aliases=a.alias or [],
        status="learning" if gap else "not-started", confidence=1 if gap else 0,
        next_review=(TODAY + DAY).isoformat() if gap else None,
    )
    folder = TOPICS_DIR / sub["folder"]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{title}.md"
    path.write_text(render_topic(title, fields), encoding="utf-8")
    section = a.section or ("Added From Questions" if gap else "Additional Topics")
    add_to_moc(sub["path"], title, section)
    print(f"Created {rel(path)} (linked from [[{sub['moc']}]] under '{section}')")


def cmd_gap(a):
    n = resolve(a.title)
    status, conf = n.get("status", "not-started"), n.num("confidence")
    changes = []
    n.set("gap_count", n.num("gap_count") + 1)
    n.set("last_asked", TODAY.isoformat())
    if status in ("reviewing", "mastered"):
        new_conf = max(1, conf - 1)
        n.set("confidence", new_conf)
        n.set("status", status_for(new_conf))
        changes.append(f"confidence {conf} → {new_conf}")
    if status == "not-started":
        if n.get("priority") != "high":
            n.set("priority", "high")
            changes.append("priority → high")
    else:
        nr = n.date("next_review")
        if nr is None or nr > TODAY + DAY:
            n.set("next_review", (TODAY + DAY).isoformat())
            changes.append("next review → tomorrow")
        if n.get("priority") == "low":
            n.set("priority", "medium")
            changes.append("priority → medium")
    entry = f"- {TODAY} — {' '.join(a.question.split())}"
    if a.gist:
        entry += f" — {' '.join(a.gist.split())}"
    n.body = append_to_section(n.body, "## Questions I've Asked", [entry], before="## Mistakes")
    n.save()
    log_question(a.question, n.title, "new" if a.new else "existing")
    print(f"Logged gap on [[{n.title}]] (asked {n.num('gap_count')}×)" + (f"; {', '.join(changes)}" if changes else ""))


def cmd_learned(a):
    n = resolve(a.title)
    if STUB_MARKER in n.body:
        print("warning: the stub callout is still in the note — remove it once the note is fully written.")
    if n.get("status") == "not-started":
        n.set("status", "learning")
    nr = n.date("next_review")
    if nr is None or nr > TODAY + DAY:
        n.set("next_review", (TODAY + DAY).isoformat())
    n.save()
    daily_log(f"learned [[{n.title}]]")
    print(f"[[{n.title}]]: status {n.get('status')}, first quiz due {n.get('next_review')}")


def cmd_review(a):
    if not 1 <= a.confidence <= 5:
        die("confidence must be 1–5")
    n = resolve(a.title)
    prev_conf = n.num("confidence")
    prev_last, prev_next = n.date("last_reviewed"), n.date("next_review")
    interval = INTERVALS[a.confidence]
    if a.confidence >= 3 and prev_conf == a.confidence and prev_last and prev_next and prev_next > prev_last:
        interval = min(MAX_INTERVAL, max(interval, 2 * (prev_next - prev_last).days))
    nxt = TODAY + dt.timedelta(days=interval)
    n.set("confidence", a.confidence)
    n.set("status", status_for(a.confidence))
    n.set("last_reviewed", TODAY.isoformat())
    n.set("next_review", nxt.isoformat())
    n.set("review_count", n.num("review_count") + 1)
    row = f"| {TODAY} | {cell(a.method)} | {cell(a.score)} | {prev_conf} → {a.confidence} | {cell(a.notes)} |"
    existing = section_text(n.body, "## Review History") or ""
    rows = [row] if "| Date |" in existing else REVIEW_TABLE + [row]
    n.body = append_to_section(n.body, "## Review History", rows)
    n.save()
    daily_log(f"{a.method} [[{n.title}]] — score {a.score or '–'}, confidence {prev_conf} → {a.confidence}, "
              f"next review {nxt}")
    print(f"[[{n.title}]]: confidence {prev_conf} → {a.confidence} ({n.get('status')}), "
          f"next review {nxt} (+{interval}d)")


def cmd_mistake(a):
    n = resolve(a.title)
    n.set("mistake_count", n.num("mistake_count") + 1)
    q, ans, correct = (" ".join(x.split()) for x in (a.question, a.answer, a.correct))
    entry = f"- {TODAY} — **Q:** {q} — **My answer:** {ans} — **Correct:** {correct}"
    n.body = append_to_section(n.body, "## Mistakes", [entry], before="## Review History")
    n.save()
    if MISTAKES_FILE.exists():
        append_line(MISTAKES_FILE, f"| {TODAY} | [[{n.title}]] | {cell(q)} | {cell(ans)} | {cell(correct)} |")
    print(f"Mistake logged on [[{n.title}]] (total {n.num('mistake_count')})")


def cmd_problem_result(a):
    n = resolve(a.title, PROBLEMS_DIR)
    prev = n.get("result", "unattempted")
    if a.result == "failed":
        nxt = TODAY + 2 * DAY
    elif a.result == "partial":
        nxt = TODAY + 4 * DAY
    else:  # solved: retry once later only if it was missed before
        nxt = TODAY + 14 * DAY if prev in ("failed", "partial") else None
    n.set("result", a.result)
    n.set("attempts", n.num("attempts") + 1)
    n.set("last_attempt", TODAY.isoformat())
    n.set("next_attempt", nxt.isoformat() if nxt else None)
    entry = f"- {TODAY} — {a.result}" + (f" — {' '.join(a.notes.split())}" if a.notes else "")
    n.body = append_to_section(n.body, "## My Attempts", [entry])
    n.save()
    daily_log(f"problem [[{n.title}]] — {a.result}")
    print(f"[[{n.title}]]: {a.result}, attempt {n.num('attempts')}, next attempt {nxt or '—'}")


def cmd_log(a):
    daily_log(" ".join(a.text.split()), a.section)
    print(f"Logged to 06-Log/Daily/{TODAY}.md under {a.section}")


def plan_position():
    if not STUDY_PLAN.exists():
        return None
    plan = Note(STUDY_PLAN)
    start = plan.date("start_date")
    if not start:
        return None
    days = (TODAY - start).days
    deep = plan.date("deepening_start")  # after the essentials sprint, phases run from here
    if deep:
        phase_days = plan.num("phase_days", 30) or 30
        return start, days, min(6, max(1, (TODAY - deep).days // phase_days + 1))
    return start, days, min(6, max(1, days // 30 + 1))


def sprint_status(topics):
    """Essentials sprint: topics carry `sprint` (week) and `sprint_order`; the plan has sprint_start/sprint_weeks."""
    if not STUDY_PLAN.exists():
        return None
    plan = Note(STUDY_PLAN)
    s0, weeks = plan.date("sprint_start"), plan.num("sprint_weeks")
    if not s0 or not weeks:
        return None
    ess = [n for n in topics if n.num("sprint") > 0]
    started = sum(n.get("status") != "not-started" for n in ess)
    end = s0 + dt.timedelta(days=7 * weeks - 1)
    if TODAY < s0:
        return f"Essentials sprint starts {s0}: {started}/{len(ess)} essentials started"
    if TODAY > end:
        return (f"Essentials sprint ended {end}: {started}/{len(ess)} essentials started"
                f"{'' if started == len(ess) else ' (finish the rest first: they lead NEXT UP)'}")
    d = (TODAY - s0).days
    week, day = d // 7 + 1, d % 7 + 1
    expected = (sum(n.num("sprint") < week for n in ess)
                + round(sum(n.num("sprint") == week for n in ess) * day / 7))
    gap = started - expected
    pace = "on pace" if gap == 0 else f"{abs(gap)} {'ahead' if gap > 0 else 'behind'}"
    return (f"Essentials sprint: week {week} of {weeks} (day {day} of the week, ends {end}). "
            f"Essentials started {started}/{len(ess)}; expected by today {expected} ({pace}).")


def cmd_today(a):
    topics = topic_notes()
    print(f"TODAY {TODAY}")
    pos = plan_position()
    if pos:
        start, days, phase = pos
        print(f"Study plan: day {days + 1} (week {days // 7 + 1}), planned phase {phase}")
    sprint = sprint_status(topics)
    if sprint:
        print(sprint)

    due = sorted((n for n in topics if n.date("next_review") and n.date("next_review") <= TODAY),
                 key=lambda n: (n.date("next_review"), n.num("confidence"), priority_key(n)))
    print(f"\nDUE FOR REVIEW ({len(due)})")
    for n in due:
        late = (TODAY - n.date("next_review")).days
        stub = " [STUB]" if STUB_MARKER in n.body else ""
        print(f"  - {n.title} [{n.get('subject')}] conf {n.num('confidence')}, "
              f"{'due today' if late == 0 else f'{late}d overdue'}{stub}")

    probs = [p for p in problem_notes()
             if (p.date("next_attempt") and p.date("next_attempt") <= TODAY)
             or (p.get("result") in ("failed", "partial") and not p.date("next_attempt"))]
    print(f"\nPROBLEMS TO RETRY ({len(probs)})")
    for p in probs:
        print(f"  - {p.title} [{p.get('difficulty')}] last: {p.get('result')}")

    due_set = {n.path for n in due}
    weak = sorted((n for n in topics if 1 <= n.num("confidence") <= 2 and n.path not in due_set),
                  key=lambda n: (priority_key(n), n.num("confidence")))
    print(f"\nWEAK SPOTS — confidence 1–2, not due today ({len(weak)})")
    for n in weak[:a.limit]:
        print(f"  - {n.title} [{n.get('subject')}] conf {n.num('confidence')}, mistakes {n.num('mistake_count')}, "
              f"asked {n.num('gap_count')}×")

    gaps = [n for n in topics if n.get("origin") == "gap" and STUB_MARKER in n.body]
    print(f"\nGAP NOTES STILL STUBS — from your questions, need /learn ({len(gaps)})")
    for n in gaps[:a.limit]:
        print(f"  - {n.title} [{n.get('subject')}] asked {n.num('gap_count')}×")

    next_up = sorted((n for n in topics if n.get("status") == "not-started"),
                     key=lambda n: (n.num("sprint_order", 9999), n.num("phase", 9), priority_key(n),
                                    n.num("order", 999)))
    print(f"\nNEXT UP — not started, in plan order (showing {min(a.limit, len(next_up))} of {len(next_up)})")
    for n in next_up[:a.limit]:
        wk = f", sprint week {n.num('sprint')}" if n.num("sprint") else ""
        print(f"  - {n.title} [{n.get('subject')}, phase {n.num('phase')}, {n.get('priority')}{wk}]")

    started = sum(n.get("status") != "not-started" for n in topics)
    ready = sum(n.num("confidence") >= 4 for n in topics)
    print(f"\nTOTALS: {len(topics)} topics, {started} started, {ready} interview-ready (conf ≥ 4), "
          f"{sum(n.get('status') == 'mastered' for n in topics)} mastered")


def cmd_progress(a):
    since = TODAY - dt.timedelta(days=a.days - 1)
    topics = topic_notes()
    subs = sorted(subjects().items(), key=lambda kv: kv[1]["phase"])
    print(f"PROGRESS — {since} to {TODAY}")
    pos = plan_position()
    if pos:
        start, days, phase = pos
        frontier = min((n.num("phase", 9) for n in topics
                        if n.get("status") == "not-started" and n.get("priority") == "high"), default=None)
        print(f"Plan: started {start}, day {days + 1}, planned phase {phase}; "
              f"earliest phase with unstarted high-priority topics: {frontier}")
    sprint = sprint_status(topics)
    if sprint:
        print(sprint)

    print("\nBY SUBJECT (phase | topics | started | learning/reviewing/mastered | avg conf | ready ≥4)")
    for slug, info in subs:
        ts = [n for n in topics if n.get("subject") == slug]
        rated = [n.num("confidence") for n in ts if n.num("confidence") > 0]
        avg = f"{sum(rated) / len(rated):.1f}" if rated else "–"
        cnt = {s: sum(n.get("status") == s for n in ts) for s in STATUSES}
        print(f"  {info['phase']} {info['moc']:<36} {len(ts):>3} | {len(ts) - cnt['not-started']:>3} | "
              f"{cnt['learning']}/{cnt['reviewing']}/{cnt['mastered']} | {avg} | "
              f"{sum(n.num('confidence') >= 4 for n in ts)}")

    row_re = re.compile(r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|([^|]*)\|([^|]*)\|\s*(\d)\s*→\s*(\d)\s*\|")
    reviews = []
    for n in topics:
        for line in (section_text(n.body, "## Review History") or "").split("\n"):
            m = row_re.match(line)
            if m and parse_date(m.group(1)) >= since:
                reviews.append((m.group(1), n.title, m.group(3).strip(), int(m.group(4)), int(m.group(5))))
    reviews.sort()
    print(f"\nREVIEWS ({len(reviews)})")
    for d, t, score, c0, c1 in reviews:
        print(f"  - {d} {t}: {score}, confidence {c0} → {c1}")

    learned = []
    for p in sorted(DAILY_DIR.glob("*.md")) if DAILY_DIR.exists() else []:
        d = parse_date(p.stem)
        if d and d >= since:
            learned += re.findall(r"learned \[\[([^\]]+)\]\]", p.read_text(encoding="utf-8"))
    print(f"\nTOPICS LEARNED ({len(learned)}): {', '.join(learned) or '—'}")

    asked = {}
    for p in sorted(QUESTIONS_DIR.glob("*.md")) if QUESTIONS_DIR.exists() else []:
        d = parse_date(p.stem)
        if d and d >= since:
            for t in re.findall(r"^\|[^|]*\|[^\n]*\|\s*\[\[([^\]]+)\]\]\s*\|", p.read_text(encoding="utf-8"), re.M):
                asked[t] = asked.get(t, 0) + 1
    print(f"\nQUESTIONS ASKED ({sum(asked.values())})")
    for t, c in sorted(asked.items(), key=lambda kv: -kv[1])[:10]:
        print(f"  - {t}: {c}×")

    mistakes = {}
    if MISTAKES_FILE.exists():
        for d, t in re.findall(r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*\[\[([^\]]+)\]\]",
                               MISTAKES_FILE.read_text(encoding="utf-8"), re.M):
            if parse_date(d) >= since:
                mistakes[t] = mistakes.get(t, 0) + 1
    print(f"\nMISTAKES ({sum(mistakes.values())})")
    for t, c in sorted(mistakes.items(), key=lambda kv: -kv[1])[:10]:
        print(f"  - {t}: {c}")

    attempts = {r: 0 for r in ("solved", "partial", "failed")}
    for p in problem_notes():
        for d, r in re.findall(r"^- (\d{4}-\d{2}-\d{2}) — (solved|partial|failed)",
                               section_text(p.body, "## My Attempts") or "", re.M):
            if parse_date(d) >= since:
                attempts[r] += 1
    print(f"\nPROBLEMS: {attempts['solved']} solved, {attempts['partial']} partial, {attempts['failed']} failed")


def _strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def cmd_check(_a):
    errors, warnings = [], []
    subs = subjects()
    all_paths = list(iter_md())
    names = {}
    for p in all_paths:
        names.setdefault(p.stem.lower(), []).append(p)
    for stem, ps in names.items():
        if len(ps) > 1:
            errors.append(f"duplicate note name '{ps[0].stem}': {', '.join(rel(p) for p in ps)}")
    existing = set(names)
    existing |= {p.stem.lower() for p in (VAULT / "Templates").glob("*.md")}

    alias_owner = {}
    moc_text = {slug: Note(info["path"]).body for slug, info in subs.items()}
    for n in topic_notes():
        where = rel(n.path)
        missing = [f for f in TOPIC_FIELDS if f not in n.fm]
        if missing:
            errors.append(f"{where}: missing fields {', '.join(missing)}")
        status, conf = n.get("status"), n.get("confidence")
        if status not in STATUSES:
            errors.append(f"{where}: invalid status '{status}'")
        if not isinstance(conf, int) or not 0 <= conf <= 5:
            errors.append(f"{where}: confidence must be an integer 0–5 (got {conf!r})")
        if n.get("priority") not in PRIORITY_RANK:
            errors.append(f"{where}: invalid priority '{n.get('priority')}'")
        if n.get("origin") not in ORIGINS:
            errors.append(f"{where}: invalid origin '{n.get('origin')}'")
        slug = n.get("subject")
        if slug not in subs:
            errors.append(f"{where}: unknown subject '{slug}'")
        else:
            if n.path.parent != TOPICS_DIR / subs[slug]["folder"]:
                warnings.append(f"{where}: subject '{slug}' belongs in 02-Topics/{subs[slug]['folder']}/")
            if f"[[{n.title}]]" not in moc_text[slug]:
                warnings.append(f"{where}: not linked from MOC [[{subs[slug]['moc']}]]")
        for f in ("created", "last_reviewed", "next_review", "last_asked"):
            if n.fm.get(f) and not n.date(f):
                errors.append(f"{where}: '{f}' is not a YYYY-MM-DD date")
        if status and status != "not-started" and not n.date("next_review"):
            warnings.append(f"{where}: status {status} but no next_review")
        if status == "not-started" and isinstance(conf, int) and conf != 0:
            warnings.append(f"{where}: not-started but confidence {conf}")
        for alias in n.get("aliases") or []:
            key = str(alias).lower()
            if key in alias_owner and alias_owner[key] != n.title:
                warnings.append(f"{where}: alias '{alias}' also used by [[{alias_owner[key]}]]")
            alias_owner[key] = n.title
        for heading in TRACKING_SECTIONS:
            if section_text(n.body, heading) is None:
                warnings.append(f"{where}: missing section '{heading}'")

    media = {q.relative_to(VAULT).as_posix().lower() for q in VAULT.rglob("*")
             if q.is_file() and q.suffix.lower() in MEDIA_EXT
             and not SKIP_DIRS.intersection(q.relative_to(VAULT).parts)}
    media_names = {m.split("/")[-1] for m in media}
    for p in all_paths:
        text = _strip_code(p.read_text(encoding="utf-8"))
        for target in re.findall(r"\[\[([^\]|#^]+)", text):
            target = target.strip()
            if Path(target).suffix.lower() in MEDIA_EXT:  # embedded figure or file: must exist
                if target.lower() not in media and target.lower() not in media_names:
                    warnings.append(f"{rel(p)}: missing attachment [[{target}]]")
                continue
            name = target.split("/")[-1]
            if name.lower().endswith(".md"):
                name = name[:-3]
            if name and name.lower() not in existing:
                warnings.append(f"{rel(p)}: broken link [[{target}]]")

    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")
    print(f"{len(all_paths)} notes checked: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


def main():
    ap = argparse.ArgumentParser(description="QuantWiki helper", formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog=__doc__)
    sp = ap.add_subparsers(dest="cmd", required=True)

    p = sp.add_parser("find", help="fuzzy search topic titles and aliases")
    p.add_argument("query")
    p.add_argument("--all", action="store_true", help="search every note, not just topics")
    p.set_defaults(func=cmd_find)

    p = sp.add_parser("new", help="create a topic stub and link it from its MOC")
    p.add_argument("title")
    p.add_argument("--subject", required=True)
    p.add_argument("--origin", choices=ORIGINS, default="curriculum")
    p.add_argument("--priority", choices=tuple(PRIORITY_RANK))
    p.add_argument("--section", help="MOC section heading (without ##)")
    p.add_argument("--alias", action="append")
    p.set_defaults(func=cmd_new)

    p = sp.add_parser("gap", help="record that the user asked about a topic")
    p.add_argument("title")
    p.add_argument("--question", required=True)
    p.add_argument("--gist")
    p.add_argument("--new", action="store_true", help="the topic note was just created for this question")
    p.set_defaults(func=cmd_gap)

    p = sp.add_parser("learned", help="mark a topic as written up / studied")
    p.add_argument("title")
    p.set_defaults(func=cmd_learned)

    p = sp.add_parser("review", help="record a quiz/review result and schedule the next review")
    p.add_argument("title")
    p.add_argument("--confidence", type=int, required=True)
    p.add_argument("--score", default="")
    p.add_argument("--method", default="quiz")
    p.add_argument("--notes", default="")
    p.set_defaults(func=cmd_review)

    p = sp.add_parser("mistake", help="record a wrong or partial answer")
    p.add_argument("title")
    p.add_argument("--question", required=True)
    p.add_argument("--answer", required=True)
    p.add_argument("--correct", required=True)
    p.set_defaults(func=cmd_mistake)

    p = sp.add_parser("problem-result", help="record a problem attempt")
    p.add_argument("title")
    p.add_argument("--result", choices=("solved", "partial", "failed"), required=True)
    p.add_argument("--notes", default="")
    p.set_defaults(func=cmd_problem_result)

    p = sp.add_parser("log", help="append to today's daily log")
    p.add_argument("text")
    p.add_argument("--section", choices=("Plan", "Sessions", "Reflections"), default="Sessions")
    p.set_defaults(func=cmd_log)

    p = sp.add_parser("today", help="data for today's study plan")
    p.add_argument("--limit", type=int, default=8)
    p.set_defaults(func=cmd_today)

    p = sp.add_parser("progress", help="progress report data")
    p.add_argument("--days", type=int, default=7)
    p.set_defaults(func=cmd_progress)

    p = sp.add_parser("check", help="validate the vault")
    p.set_defaults(func=cmd_check)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
