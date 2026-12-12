#!/usr/bin/env python3
"""Estimate token cost of the skill pack and enforce the SKILL.md budget.

The estimate is deliberately conservative: max(words * 1.35, chars / 3.8).
Real tokenizer counts for English markdown are usually lower. Use your tool's
own usage display to confirm.

Usage: python scripts/budget.py [--limit 800] [--pack PATH]
Exit code 1 if SKILL.md exceeds the limit.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def estimate_tokens(text: str) -> int:
    return round(max(len(text.split()) * 1.35, len(text) / 3.8))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=800)
    ap.add_argument("--pack", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args(argv)
    pack = Path(args.pack)
    skill = pack / "SKILL.md"
    if not skill.is_file():
        print(f"SKILL.md not found in {pack}", file=sys.stderr)
        return 3
    core = estimate_tokens(skill.read_text(encoding="utf-8"))
    print(f"SKILL.md (always loaded when the skill triggers): ~{core} tokens, limit {args.limit}")
    total = 0
    for ref in sorted((pack / "references").rglob("*.md")):
        n = estimate_tokens(ref.read_text(encoding="utf-8"))
        total += n
        print(f"  {ref.relative_to(pack).as_posix()}: ~{n} tokens (loaded only when relevant)")
    print(f"All references together: ~{total} tokens; typical task loads 1-3 of them")
    return 0 if core <= args.limit else 1


if __name__ == "__main__":
    sys.exit(main())
