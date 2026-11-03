#!/usr/bin/env python3
"""PreToolUse guard: refuse Claude file-tool writes outside the QuantWiki vault."""
import json
import os
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2]

data = json.load(sys.stdin)
tool_input = data.get("tool_input") or {}
target = tool_input.get("file_path") or tool_input.get("notebook_path")
if not target:
    sys.exit(0)
path = Path(target).expanduser()
if not path.is_absolute():
    path = Path(data.get("cwd") or os.getcwd()) / path
real = Path(os.path.realpath(path))
if real == VAULT or VAULT in real.parents:
    sys.exit(0)
print(f"Blocked: {real} is outside the QuantWiki vault ({VAULT}). "
      "In this project Claude may only change files inside the vault.", file=sys.stderr)
sys.exit(2)
