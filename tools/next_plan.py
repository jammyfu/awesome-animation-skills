#!/usr/bin/env python3
"""Write the next CURRENT_PLAN.md template, or --check its structure."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRENT_PLAN = ROOT / "CURRENT_PLAN.md"
SECTIONS = [
    "## Plan ID",
    "## Goal",
    "## Current Focus",
    "## In Scope",
    "## Out of Scope",
    "## Tasks",
    "## Verification",
    "## Next Candidates",
]

TEMPLATE = """# CURRENT_PLAN.md

## Plan ID

PLAN-NEXT

## Goal

Based on the last worklog, run the next smallest stable catalog loop (see TODO_BACKLOG.md).

## Current Focus

Next iteration

## In Scope

- One catalog intake or repair loop

## Out of Scope

- Do not expand several large directions in parallel
- Do not merge to main unless a human asks
- Do not create another repository

## Tasks

- [ ] Fill tasks from the last worklog

## Verification

- `python3 tools/verify.py`
- `python3 tools/check_links.py`

## Next Candidates

- Refine from the backlog and verification results
"""


def check(text: str) -> list[str]:
    return [s for s in SECTIONS if s not in text]


def main() -> int:
    if "--check" in sys.argv:
        missing = check(CURRENT_PLAN.read_text(encoding="utf-8"))
        if missing:
            print("CURRENT_PLAN.md missing sections: " + ", ".join(missing))
            return 1
        print("CURRENT_PLAN.md structure OK.")
        return 0
    CURRENT_PLAN.write_text(TEMPLATE, encoding="utf-8")
    print(f"Updated {CURRENT_PLAN.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
