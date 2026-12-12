#!/usr/bin/env python3
"""Aggregate evaluation runs into a baseline-vs-profile comparison. Standard library only.

Usage:
  python eval-framework/score.py [runs_dir] [--format md|json] [--include-examples]

Each run is one JSON file (see run-record.example.json). Records marked
"example": true are synthetic and ignored unless --include-examples is given.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

QUALITY_WEIGHTS = {
    "functionality": 0.25, "runnability": 0.15, "backend": 0.15,
    "frontend": 0.15, "intent_fidelity": 0.20, "verification_honesty": 0.10,
}
COMPLIANCE_KEYS = [f"C{i}" for i in range(1, 15)]
CONDITIONS = ("baseline", "profile")


def validate(rec: dict) -> list[str]:
    problems = []
    for key in ("task_id", "condition", "run", "tokens", "retries", "minutes", "quality"):
        if key not in rec:
            problems.append(f"missing field: {key}")
    if problems:
        return problems
    if rec["condition"] not in CONDITIONS:
        problems.append("condition must be 'baseline' or 'profile'")
    tok = rec["tokens"]
    if not all(isinstance(tok.get(k), (int, float)) and tok[k] >= 0 for k in ("input", "output")):
        problems.append("tokens.input and tokens.output must be non-negative numbers")
    if rec["retries"] < 0 or rec["minutes"] < 0:
        problems.append("retries and minutes must be non-negative")
    for dim, val in rec["quality"].items():
        if dim not in QUALITY_WEIGHTS:
            problems.append(f"unknown quality dimension: {dim}")
        elif val is not None and not (0 <= val <= 5):
            problems.append(f"quality.{dim} must be 0-5 or null")
    for key, val in rec.get("compliance", {}).items():
        if key not in COMPLIANCE_KEYS:
            problems.append(f"unknown compliance key: {key}")
        elif val not in (True, False, None):
            problems.append(f"compliance.{key} must be true, false or null")
    return problems


def quality_score(q: dict) -> float | None:
    """Weighted 0-100 score over the dimensions that apply (null dimensions are skipped)."""
    present = {k: v for k, v in q.items() if v is not None and k in QUALITY_WEIGHTS}
    if not present:
        return None
    wsum = sum(QUALITY_WEIGHTS[k] for k in present)
    return round(sum(QUALITY_WEIGHTS[k] * v for k, v in present.items()) / wsum / 5 * 100, 1)


def compliance_rate(c: dict) -> tuple[int, int]:
    """Return (rules followed, rules applicable)."""
    vals = [v for v in c.values() if v is not None]
    return sum(1 for v in vals if v), len(vals)


def load_runs(runs_dir: Path, include_examples: bool = False) -> tuple[list[dict], list[str]]:
    runs, problems = [], []
    for path in sorted(runs_dir.glob("*.json")):
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append(f"{path.name}: invalid JSON ({e})")
            continue
        if rec.get("example") and not include_examples:
            continue
        errs = validate(rec)
        if errs:
            problems.extend(f"{path.name}: {e}" for e in errs)
            continue
        rec["_file"] = path.name
        runs.append(rec)
    return runs, problems


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(statistics.mean(xs), 2) if xs else None


def summarize(runs: list[dict]) -> dict:
    if not runs:
        return {"n": 0}
    total_tokens = [r["tokens"]["input"] + r["tokens"]["output"] for r in runs]
    qualities = [quality_score(r["quality"]) for r in runs]
    followed = applicable = 0
    for r in runs:
        f, a = compliance_rate(r.get("compliance", {}))
        followed += f
        applicable += a
    q = _mean(qualities)
    mean_tokens = _mean(total_tokens)
    return {
        "n": len(runs),
        "tokens_total_mean": mean_tokens,
        "tokens_total_median": statistics.median(total_tokens),
        "retries_mean": _mean([r["retries"] for r in runs]),
        "minutes_mean": _mean([r["minutes"] for r in runs]),
        "quality_mean": q,
        "compliance_rate": round(followed / applicable * 100, 1) if applicable else None,
        "scan_errors_mean": _mean([r.get("scan", {}).get("errors") for r in runs]),
        "scan_warnings_mean": _mean([r.get("scan", {}).get("warnings") for r in runs]),
        "questions_mean": _mean([r.get("questions_asked") for r in runs]),
        "approvals_mean": _mean([r.get("approvals_requested") for r in runs]),
        "tokens_per_quality_point": round(mean_tokens / q, 1) if q else None,
        "estimated_token_runs": sum(1 for r in runs if r["tokens"].get("estimated")),
    }


def pct_change(base, new):
    if base in (None, 0) or new is None:
        return None
    return round((new - base) / base * 100, 1)


def compare(runs: list[dict]) -> dict:
    by_cond = {c: [r for r in runs if r["condition"] == c] for c in CONDITIONS}
    summary = {c: summarize(rs) for c, rs in by_cond.items()}
    deltas = {}
    if summary["baseline"]["n"] and summary["profile"]["n"]:
        b, p = summary["baseline"], summary["profile"]
        for key in ("tokens_total_mean", "retries_mean", "minutes_mean", "quality_mean", "tokens_per_quality_point"):
            deltas[key] = {"baseline": b[key], "profile": p[key], "change_pct": pct_change(b[key], p[key])}
    tasks = sorted({r["task_id"] for r in runs})
    per_task = {}
    for t in tasks:
        row = {}
        for c in CONDITIONS:
            rs = [r for r in by_cond[c] if r["task_id"] == t]
            row[c] = summarize(rs) if rs else None
        per_task[t] = row
    return {"summary": summary, "deltas": deltas, "per_task": per_task}


def fmt(v):
    return "n/a" if v is None else (f"{v:,.1f}" if isinstance(v, float) else f"{v:,}")


def render_md(result: dict, problems: list[str]) -> str:
    s = result["summary"]
    lines = ["# Evaluation summary", "",
             f"Runs: baseline {s['baseline'].get('n', 0)}, profile {s['profile'].get('n', 0)}", ""]
    if not (s["baseline"]["n"] and s["profile"]["n"]):
        lines.append("Both conditions need at least one run before a comparison is meaningful.")
    else:
        lines += ["| Metric | Baseline | Profile | Change |", "|---|---:|---:|---:|"]
        labels = {"tokens_total_mean": "Tokens per run (input + output)", "retries_mean": "Corrective prompts (retries)",
                  "minutes_mean": "Minutes to acceptance", "quality_mean": "Quality score (0-100)",
                  "tokens_per_quality_point": "Tokens per quality point"}
        for key, label in labels.items():
            d = result["deltas"][key]
            ch = "n/a" if d["change_pct"] is None else f"{d['change_pct']:+.1f}%"
            lines.append(f"| {label} | {fmt(d['baseline'])} | {fmt(d['profile'])} | {ch} |")
        for key, label in (("compliance_rate", "Rule compliance (%)"), ("scan_errors_mean", "Scan errors per run"),
                           ("scan_warnings_mean", "Scan warnings per run"), ("questions_mean", "Questions asked per run"),
                           ("approvals_mean", "Approval requests per run")):
            lines.append(f"| {label} | {fmt(s['baseline'][key])} | {fmt(s['profile'][key])} | |")
    est = s["baseline"].get("estimated_token_runs", 0) + s["profile"].get("estimated_token_runs", 0)
    if est:
        lines += ["", f"Note: {est} run(s) use estimated token counts."]
    lines += ["", "## Per task", "", "| Task | Condition | n | Tokens | Retries | Minutes | Quality |", "|---|---|---:|---:|---:|---:|---:|"]
    for t, row in result["per_task"].items():
        for c in CONDITIONS:
            r = row[c]
            if r:
                lines.append(f"| {t} | {c} | {r['n']} | {fmt(r['tokens_total_mean'])} | {fmt(r['retries_mean'])} | {fmt(r['minutes_mean'])} | {fmt(r['quality_mean'])} |")
    lines += ["", "Small samples are anecdotes, not proof. Report n, spread and any task where the profile did worse."]
    if problems:
        lines += ["", "## Skipped records", ""] + [f"- {p}" for p in problems]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("runs_dir", nargs="?", default=str(HERE / "runs"))
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--include-examples", action="store_true")
    args = ap.parse_args(argv)
    runs_dir = Path(args.runs_dir)
    if not runs_dir.is_dir():
        print(f"not a directory: {runs_dir}", file=sys.stderr)
        return 3
    runs, problems = load_runs(runs_dir, args.include_examples)
    result = compare(runs)
    if args.format == "json":
        print(json.dumps({**result, "skipped": problems}, indent=2))
    else:
        print(render_md(result, problems))
    return 0


if __name__ == "__main__":
    sys.exit(main())
