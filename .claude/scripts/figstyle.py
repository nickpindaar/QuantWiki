"""Shared figure style for QuantWiki notes.

Usage, from the vault root:
    import sys; sys.path.insert(0, ".claude/scripts")
    from figstyle import *          # plt, palette constants, save()
    fig, ax = plt.subplots()
    ...
    save(fig, "OLS Regression", "squared-misses")   # -> Attachments/OLS Regression/squared-misses.svg

Palette: categorical slots 1-3 of the dataviz reference palette (validated all-pairs for colour-vision
deficiency in light and dark). Use at most these three colours per figure. Aqua is below 3:1 contrast
on the light surface, so always label it directly. Figures render on a light "paper" surface so they
read the same in Obsidian's light and dark themes.
"""
import os

os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS, SURFACE = "#e1e0d9", "#c3c2b7", "#fcfcfb"
VAULT = Path(__file__).resolve().parents[2]

plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 11, "text.color": INK,
    "axes.labelcolor": INK2, "axes.titlecolor": INK, "axes.titlesize": 12, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.titlepad": 10,
    "axes.edgecolor": AXIS, "axes.linewidth": 1, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "grid.linestyle": "-", "axes.axisbelow": True,
    "xtick.color": AXIS, "ytick.color": AXIS, "xtick.labelcolor": INK2, "ytick.labelcolor": INK2,
    "lines.linewidth": 2, "lines.markersize": 8, "lines.solid_capstyle": "round",
    "legend.frameon": False, "legend.fontsize": 10, "legend.labelcolor": INK2,
    "svg.hashsalt": "quantwiki",  # stable SVG ids, so regenerating a figure doesn't churn git
})


def dots(ax, x, y, color=BLUE, size=8, **kw):
    """Scatter markers with a 2px surface-coloured ring, so overlapping points stay distinct."""
    return ax.plot(x, y, "o", color=color, markersize=size, markeredgecolor=SURFACE,
                   markeredgewidth=2, linestyle="none", **kw)


def save(fig, topic, name):
    """Save as SVG to Attachments/<topic>/<name>.svg and return the embed path to use in the note."""
    out = VAULT / "Attachments" / topic / f"{name}.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, format="svg", bbox_inches="tight", pad_inches=0.15, metadata={"Date": None})
    plt.close(fig)
    rel = out.relative_to(VAULT).as_posix()
    print(f"saved {rel}  ->  embed with ![[{rel}]]")
    return rel
