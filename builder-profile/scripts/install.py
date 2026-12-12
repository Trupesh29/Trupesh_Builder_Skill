#!/usr/bin/env python3
"""Install the Builder Profile skill pack.

Targets (skills directory conventions as documented by each tool; verify with current docs):
  claude-user         ~/.claude/skills/builder-profile
  claude-project      <project>/.claude/skills/builder-profile
  codex-user          ~/.agents/skills/builder-profile
  codex-project       <project>/.agents/skills/builder-profile
  antigravity-user    ~/.gemini/antigravity/skills/builder-profile
  antigravity-project <project>/.agent/skills/builder-profile
  agents-md           <project>/.builder-profile (+ prints the AGENTS.md snippet to add)
  path                any folder given with --dest

Examples:
  python scripts/install.py --target claude-user
  python scripts/install.py --target claude-project --project D:/work/titan-ai
  python scripts/install.py --target path --dest ./out --dry-run
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

PACK = Path(__file__).resolve().parent.parent
NAME = "builder-profile"
IGNORE = shutil.ignore_patterns("__pycache__", ".pytest_cache", "*.pyc", ".git", "runs")


def destination(target: str, project: str | None, dest: str | None, home: Path) -> Path:
    if target == "path":
        if not dest:
            raise SystemExit("--dest is required for --target path")
        return Path(dest).expanduser() / NAME
    user = {"claude-user": home / ".claude" / "skills", "codex-user": home / ".agents" / "skills",
            "antigravity-user": home / ".gemini" / "antigravity" / "skills"}
    proj = {"claude-project": Path(".claude/skills"), "codex-project": Path(".agents/skills"),
            "antigravity-project": Path(".agent/skills")}
    if target == "codex-user":
        canonical = home / ".agents" / "skills" / NAME
        legacy = home / ".codex" / "skills" / NAME
        if canonical.exists() and legacy.exists():
            raise SystemExit("Duplicate Builder Profile user installations; back up and resolve them before installing")
        if legacy.exists():
            return legacy
    if target in user:
        return user[target] / NAME
    if target in proj:
        if not project:
            raise SystemExit("--project is required for project targets")
        return Path(project).expanduser() / proj[target] / NAME
    if target == "agents-md":
        if not project:
            raise SystemExit("--project is required for agents-md")
        return Path(project).expanduser() / ".builder-profile"
    raise SystemExit(f"unknown target: {target}")


def validate(dest: Path) -> list[str]:
    problems = []
    skill = dest / "SKILL.md"
    if not skill.is_file():
        return ["SKILL.md missing after copy"]
    head = skill.read_text(encoding="utf-8").split("---")[1] if skill.read_text(encoding="utf-8").startswith("---") else ""
    if f"name: {NAME}" not in head:
        problems.append("SKILL.md frontmatter name does not match the folder name")
    for sub in ("references", "scripts"):
        if not (dest / sub).is_dir():
            problems.append(f"{sub}/ missing")
    res = subprocess.run([sys.executable, str(dest / "scripts" / "budget.py"), "--pack", str(dest)], capture_output=True, text=True)
    if res.returncode != 0:
        problems.append("SKILL.md exceeds its token budget:\n" + res.stdout)
    env = {**os.environ, "BP_VALIDATING": "1"}  # stops the install test from recursing into itself
    res = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=dest,
                         capture_output=True, text=True, env=env)
    if res.returncode != 0:
        problems.append("tests failed in the installed copy:\n" + (res.stderr or res.stdout)[-1500:])
    return problems


def main(argv=None, home: Path | None = None) -> int:
    ap = argparse.ArgumentParser(description="Install the Builder Profile skill pack")
    ap.add_argument("--target", required=True,
                    choices=["claude-user", "claude-project", "codex-user", "codex-project",
                             "antigravity-user", "antigravity-project", "agents-md", "path"])
    ap.add_argument("--project")
    ap.add_argument("--dest")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="replace an existing installation")
    ap.add_argument("--skip-validate", action="store_true")
    args = ap.parse_args(argv)

    actual_home = home or Path.home()
    try:
        dest = destination(args.target, args.project, args.dest, actual_home).resolve()
    except SystemExit as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if dest == PACK or PACK in dest.parents or dest in PACK.parents:
        print("source and destination overlap; extract a separate source first", file=sys.stderr)
        return 1
    print(f"source: {PACK}\ndestination: {dest}")
    if dest.exists() and not args.force:
        print("destination exists; use --force to replace it", file=sys.stderr)
        return 1
    if args.dry_run:
        print("dry run: nothing copied")
        return 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    backup = None
    try:
        with tempfile.TemporaryDirectory(prefix=".bp-stage-", dir=dest.parent.parent) as stage:
            candidate = Path(stage) / NAME
            shutil.copytree(PACK, candidate, ignore=IGNORE)
            if not args.skip_validate:
                problems = validate(candidate)
                if problems:
                    print("validation FAILED before installation:", file=sys.stderr)
                    for problem in problems:
                        print(" -", problem, file=sys.stderr)
                    return 2
            if dest.exists():
                stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
                backup = actual_home / "builder-profile-backups" / f"{NAME}-{stamp}"
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(dest, backup)
                # Hold the prior version on the same filesystem until cutover succeeds.
                previous = Path(stage) / "previous"
                dest.rename(previous)
                try:
                    candidate.rename(dest)
                except OSError:
                    previous.rename(dest)
                    raise
            else:
                candidate.rename(dest)
        print("installed")
        if backup:
            print(f"backup: {backup}")
        if not args.skip_validate:
            print("validation passed (frontmatter, token budget, tests)")
    except OSError as exc:
        print(f"installation failed: {exc}; backup: {backup}", file=sys.stderr)
        return 2
    if args.target == "agents-md":
        print("\nAdd this to your AGENTS.md (or copy .builder-profile/adapters/AGENTS.md):\n")
        print((dest / "adapters" / "AGENTS.md").read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
