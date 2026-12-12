#!/usr/bin/env python3
"""Builder Profile verifier. Read-only, standard library only.

Two commands:

  scan   Heuristic, context-aware scan of a project for patterns that past
         projects got wrong. Findings are signals with severities, not verdicts.
  report Lint a completion report for the required sections and real evidence.

Exit codes: 0 ok, 1 errors present, 2 warnings present with --strict, 3 usage error.

Suppress a finding on its line or the line above:
  // builder-profile: allow random-data -- jitter for particle animation
A suppression without a reason is itself reported and does not suppress.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

SEVERITY_ORDER = {"error": 0, "warn": 1, "info": 2}

SKIP_DIRS = {
    ".git", "node_modules", "venv", ".venv", "env", "__pycache__", "dist", "build",
    ".next", ".nuxt", "coverage", ".pytest_cache", ".mypy_cache", "site-packages",
    ".idea", ".vscode", "target", "out", ".turbo", ".cache", ".tox", "vendor", "generated",
}
CODE_EXT = {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte"}
STYLE_EXT = {".css", ".scss", ".sass", ".less"}
FRONTEND_EXT = CODE_EXT - {".py"} | STYLE_EXT | {".html"}
TEXT_EXT = CODE_EXT | STYLE_EXT | {".html", ".json", ".md", ".txt", ".yml", ".yaml", ".toml", ".ini", ".cfg", ".env"}
MAX_BYTES = 1_500_000

TEST_PARTS = {"test", "tests", "__tests__", "spec", "specs", "e2e", "fixtures", "__mocks__",
              "mocks", "mock", "stories", "storybook", "cypress", "playwright"}
DEMO_PARTS = {"seed", "seeds", "demo", "demos", "sample", "samples", "example", "examples",
              "scripts", "docs", "doc", "documentation", "notebooks", "verification-data",
              "presentation_sources", "scratch"}
USER_FACING_PARTS = {"pages", "components", "stores", "store", "services", "hooks", "features",
                     "views", "routes", "routers", "api", "app", "state", "tasks", "src"}

DATA_WORDS = {
    "score", "health", "growth", "accuracy", "forecast", "revenue", "metric", "metrics", "rating",
    "stock", "inventory", "demand", "price", "count", "total", "kpi", "trend", "confidence",
    "risk", "alert", "alerts", "percent", "percentage", "rate", "margin", "sales", "units",
    "amount", "delta", "variance", "probability", "prediction", "predicted", "mae", "rmse",
    "quality", "usage", "orders", "profit", "balance",
}
BENIGN_WORDS = {
    "id", "uuid", "key", "nonce", "token", "session", "jitter", "backoff", "delay", "timeout",
    "shuffle", "particle", "particles", "angle", "rotation", "rotate", "offset", "opacity", "hue",
    "color", "colour", "position", "pos", "velocity", "speed", "radius", "animation", "anim",
    "stagger", "wobble", "float", "twinkle", "noise", "sparkle", "star", "stars", "confetti",
}
RANDOM_RE = re.compile(
    r"Math\.random\s*\(|\brandom\.(?:random|randint|uniform|choice|choices|gauss|normalvariate|"
    r"sample|shuffle|randrange)\s*\(|\b(?:np|numpy)\.random\.(?!seed)\w+\s*\(|\bFaker\s*\("
)
ID_GEN_RE = re.compile(r"toString\(\s*36\s*\)|uuid|nanoid|crypto\.random", re.I)
SUPPRESS_RE = re.compile(
    r"builder-profile:\s*allow\s+([a-z0-9-]+(?:\s*,\s*[a-z0-9-]+)*)\s*(?:(?:--|—|:)\s*(.*?))?\s*(?:\*/|-->)?\s*$"
)
ENV_ACCESS_RE = re.compile(
    r"import\.meta\.env|process\.env|os\.environ|getenv|settings\.|Field\(|environ\.get|config\.", re.I
)
LOCALHOST_RE = re.compile(r"https?://(?:localhost|127\.0\.0\.1|0\.0\.0\.0)(?::\d+)?")
NETWORK_CALL_RE = re.compile(r"fetch\(|axios|\.post\(|\.get\(|requests\.|httpx|XMLHttpRequest|http\.", re.I)
HEX6_RE = re.compile(r"(?<![\w#&/-])#([0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?)\b(?![\w-])")
HEX3_RE = re.compile(r"(?<=[:(,\"'\s])#([0-9a-fA-F]{3})\b(?![\w-])")
COLOR_HINT_RE = re.compile(r"color|background|border|fill|stroke|shadow|gradient|outline|bg-|text-|var\(|:\s*#", re.I)
CSS_VAR_HEX_RE = re.compile(r"--[\w-]+\s*:\s*(#[0-9a-fA-F]{3,8})\b")
CSS_VAR_DEF_RE = re.compile(r"--[\w-]+\s*:")
TOKEN_FILE_NAME_RE = re.compile(r"(design-)?tokens?\.|theme\.(css|ts|js)|tailwind\.config\.|variables\.(css|scss)", re.I)
SPLIT_RE = re.compile(r"\btrain_test_split\s*\(")
PREPROC_FIT_RE = re.compile(
    r"\b([A-Za-z_]*(?:scaler|imputer|encoder|vectorizer|pca|normalizer|preprocess\w*|transformer|standardizer)[A-Za-z_]*)"
    r"\.(?:fit|fit_transform)\s*\(", re.I
)
CV_CALL_RE = re.compile(
    r"\b(cross_val_score|cross_validate|cross_val_predict|GridSearchCV|RandomizedSearchCV|"
    r"HalvingGridSearchCV|BayesSearchCV)\s*\("
)
SEARCH_FIT_RE = re.compile(r"\b\w*(?:search|grid|tuner|randomized|cv)\w*\.fit\s*\(([^)]*)\)", re.I)
PROCESSED_NAME_RE = re.compile(r"processed|transformed|scaled|encoded|preprocessed|_prep\b|_enc\b", re.I)
ML_IMPORT_RE = re.compile(r"^\s*(?:import|from)\s+(sklearn|xgboost|lightgbm|catboost)\b", re.M)


@dataclass
class Finding:
    rule: str
    severity: str
    path: str
    line: int
    message: str
    hint: str = ""


# ----------------------------------------------------------------------------
# context helpers
# ----------------------------------------------------------------------------

def parts_lower(path: Path) -> set[str]:
    return {p.lower() for p in path.parts[:-1]}


def is_test(path: Path) -> bool:
    name = path.name.lower()
    if parts_lower(path) & TEST_PARTS:
        return True
    return bool(
        fnmatch.fnmatch(name, "*.test.*") or fnmatch.fnmatch(name, "*.spec.*")
        or fnmatch.fnmatch(name, "test_*.py") or fnmatch.fnmatch(name, "*_test.py")
        or name == "conftest.py" or fnmatch.fnmatch(name, "*.stories.*")
    )


def is_demo(path: Path) -> bool:
    name = path.name.lower()
    return bool(parts_lower(path) & DEMO_PARTS) or name.startswith(("seed", "demo", "sample"))


def is_config_like(path: Path) -> bool:
    name = path.name.lower()
    if name in {"config.py", "settings.py", "package.json", "vite.config.ts", "vite.config.js"}:
        return True
    return bool(
        fnmatch.fnmatch(name, "*.config.*") or name.startswith((".env", "docker-compose", "dockerfile", "nginx"))
        or path.suffix.lower() in {".yml", ".yaml", ".toml", ".ini", ".cfg", ".json"}
    )


def is_user_facing(path: Path) -> bool:
    return bool(parts_lower(path) & USER_FACING_PARTS)


def ident_tokens(text: str) -> set[str]:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    return {w for w in re.split(r"[^A-Za-z0-9]+", text.lower()) if w}


def is_comment(line: str) -> bool:
    s = line.strip()
    return s.startswith(("//", "#", "*", "/*", "<!--"))


def suppression_state(lines: list[str], idx: int, rule: str) -> str | None:
    """Return 'suppressed', 'needs-reason' or None for a finding at lines[idx]."""
    for j in (idx, idx - 1):
        if j < 0 or j >= len(lines):
            continue
        m = SUPPRESS_RE.search(lines[j])
        if not m:
            continue
        rules = {r.strip() for r in m.group(1).split(",")}
        if rule in rules or "all" in rules:
            reason = (m.group(2) or "").strip()
            return "suppressed" if len(reason) >= 3 else "needs-reason"
    return None


# ----------------------------------------------------------------------------
# scanner
# ----------------------------------------------------------------------------

class Scanner:
    def __init__(self, root: Path, mode: str = "existing", config: dict | None = None):
        self.root = root.resolve()
        self.mode = mode
        self.cfg = config or {}
        self.findings: list[Finding] = []
        self.files: list[Path] = []
        self._text: dict[Path, str] = {}
        self.overrides: dict[str, str] = self.cfg.get("severity_overrides", {})
        thr = self.cfg.get("thresholds", {})
        self.file_info = int(thr.get("file_info", 500))
        self.file_warn = int(thr.get("file_warn", 1000))
        self.file_bytes_info = int(thr.get("file_bytes_info", 50000))
        self.max_line_info = int(thr.get("max_line_info", 1000))
        self.allow_hex = {self._norm_hex(h) for h in self.cfg.get("allow_hex", ["#fff", "#ffffff", "#000", "#000000"])}
        self.token_hex: set[str] = set()
        self.token_files: set[Path] = set()
        self.has_tokens = False
        self.lockfiles: set[str] = set()

    # ---- file collection
    def collect(self) -> None:
        ignore = list(self.cfg.get("ignore", []))
        for p in sorted(self.root.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(self.root)
            if any(part in SKIP_DIRS for part in rel.parts[:-1]):
                continue
            if any(fnmatch.fnmatch(rel.as_posix(), g) for g in ignore):
                continue
            name = rel.name.lower()
            if name in {"poetry.lock", "uv.lock", "pipfile.lock", "pdm.lock", "requirements.lock"} or name.startswith("constraints"):
                self.lockfiles.add(name)
            if name.endswith((".min.js", ".min.css", ".d.ts", ".lock", ".map")) or name in {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}:
                continue
            if rel.suffix.lower() not in TEXT_EXT and not name.startswith(".env") and name not in {"dockerfile"}:
                continue
            try:
                if p.stat().st_size > MAX_BYTES:
                    continue
            except OSError:
                continue
            self.files.append(rel)

    def text(self, rel: Path) -> str:
        if rel not in self._text:
            try:
                self._text[rel] = (self.root / rel).read_text(encoding="utf-8", errors="ignore")
            except OSError:
                self._text[rel] = ""
        return self._text[rel]

    # ---- reporting
    @staticmethod
    def _norm_hex(h: str) -> str:
        h = h.lower().lstrip("#")
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return "#" + h[:6]

    def add(self, rule: str, severity: str, rel: Path, line: int, message: str, hint: str = "",
            lines: list[str] | None = None) -> None:
        severity = self.overrides.get(rule, severity)
        if lines is not None and line > 0:
            state = suppression_state(lines, line - 1, rule)
            if state == "suppressed":
                return
            if state == "needs-reason":
                self.findings.append(Finding(
                    "suppression-needs-reason", "warn", rel.as_posix(), line,
                    f"suppression for '{rule}' has no reason", "write: builder-profile: allow RULE -- reason"))
        self.findings.append(Finding(rule, severity, rel.as_posix(), line, message, hint))

    # ---- rules
    def run(self) -> list[Finding]:
        self.collect()
        self._find_tokens()
        for rel in self.files:
            suffix = rel.suffix.lower()
            if suffix in CODE_EXT or suffix in {".html"} | STYLE_EXT:
                text = self.text(rel)
                lines = text.splitlines()
                if suffix in CODE_EXT:
                    self._random_data(rel, lines)
                    self._placeholders(rel, lines)
                    self._localhost(rel, lines)
                if suffix in CODE_EXT | STYLE_EXT:
                    self._file_size(rel, lines)
                if suffix in FRONTEND_EXT:
                    self._colors(rel, lines)
                if suffix == ".py":
                    self._ml(rel, text, lines)
        self._migrations()
        self._tsconfig()
        self._limit_drift()
        self._python_pins()
        self._provenance()
        self.findings.sort(key=lambda f: (SEVERITY_ORDER[f.severity], f.path, f.line))
        return self.findings

    def _random_data(self, rel: Path, lines: list[str]) -> None:
        if is_test(rel) or is_demo(rel):
            return
        for i, line in enumerate(lines):
            if is_comment(line) or not RANDOM_RE.search(line):
                continue
            window = " ".join(lines[max(0, i - 2): i + 2])
            tokens = ident_tokens(window)
            data = tokens & DATA_WORDS
            benign = (tokens & BENIGN_WORDS) or ID_GEN_RE.search(window)
            ufp = is_user_facing(rel)
            if data and not benign:
                sev = "error" if ufp else "warn"
                msg = f"randomness near metric-like names ({', '.join(sorted(data)[:4])}); user-facing values must come from real data"
            elif data and benign:
                sev, msg = "warn", "randomness near both metric-like and visual/id names; confirm it never reaches a displayed number"
            elif benign:
                sev, msg = "info", "randomness used for ids or visuals"
            else:
                sev = "warn" if ufp else "info"
                msg = "randomness in non-test code; confirm it never reaches user-facing numbers"
            self.add("random-data", sev, rel, i + 1, msg,
                     "use real data, or add: builder-profile: allow random-data -- reason", lines)

    def _placeholders(self, rel: Path, lines: list[str]) -> None:
        if is_test(rel) or is_demo(rel):
            return
        todo_lines = []
        for i, line in enumerate(lines):
            if re.search(r"lorem ipsum", line, re.I):
                self.add("placeholder-content", "warn", rel, i + 1, "lorem ipsum placeholder text in source", "", lines)
            elif re.search(r"\b(mockData|mock_data|dummyData|dummy_data|fakeData|fake_data)\b", line):
                self.add("placeholder-content", "warn", rel, i + 1, "mock/dummy data name in non-test code",
                         "label as demo data or replace with real data", lines)
            if re.search(r"\b(TODO|FIXME)\b", line):
                todo_lines.append(i)
        for i in todo_lines:
            window = lines[max(0, i - 15): i + 16]
            done = [w for w in window if re.search(r"""["']\s*(complete|completed|done|ready)\s*["']|status\s*[=:]\s*\S*(complete|done)""", w, re.I)]
            if done:
                self.add("placeholder-content", "warn", rel, i + 1,
                         "TODO sits near a status that says complete or done; do not report finished work that is not",
                         "make the status follow real completion", lines)
        if todo_lines and not any(f.rule == "placeholder-content" and f.path == rel.as_posix() and f.severity == "warn" for f in self.findings):
            self.add("placeholder-content", "info", rel, todo_lines[0] + 1, f"{len(todo_lines)} TODO/FIXME comment(s)", "", lines)

    def _localhost(self, rel: Path, lines: list[str]) -> None:
        if is_test(rel) or is_demo(rel) or is_config_like(rel):
            return
        for i, line in enumerate(lines):
            if is_comment(line) or not LOCALHOST_RE.search(line):
                continue
            if ENV_ACCESS_RE.search(line):
                continue
            window = " ".join(lines[max(0, i - 1): i + 2])
            sev = "warn" if NETWORK_CALL_RE.search(window) else "info"
            self.add("hardcoded-localhost", sev, rel, i + 1, "hard-coded localhost URL in source",
                     "read it from environment config", lines)

    def _file_size(self, rel: Path, lines: list[str]) -> None:
        if is_test(rel):
            return
        n = len(lines)
        size = len(self.text(rel).encode("utf-8"))
        longest = max((len(line) for line in lines), default=0)
        if n < self.file_info and size < self.file_bytes_info and longest < self.max_line_info:
            return
        if rel.suffix.lower() == ".py":
            defs = sum(1 for ln in lines if re.match(r"(async\s+)?(def|class)\s", ln))
        else:
            defs = sum(1 for ln in lines if re.match(r"export\s+(default\s+)?(async\s+)?(function|const|class)\b", ln))
        sev = "warn" if n >= self.file_warn else "info"
        self.add("file-size", sev, rel, 1,
                 f"{n} lines, {size} bytes, longest line {longest} chars, {defs} top-level definitions; maintainability signal, split only if responsibilities are mixed")

    @staticmethod
    def _css_declarations(text: str):
        """Yield (property, value, line) from declaration-like CSS segments.

        Small lexical heuristic, not a full CSS/SCSS parser. Ignore comments and
        delimiters inside quoted text/functions; preserve line positions.
        """
        text = re.sub(r"/\*.*?\*/", lambda m: "".join("\n" if c == "\n" else " " for c in m.group()), text, flags=re.S)
        start = 0
        depth = 0
        quote = None
        escape = False
        for i, c in enumerate(text):
            if quote:
                if escape:
                    escape = False
                elif c == "\\":
                    escape = True
                elif c == quote:
                    quote = None
                continue
            if c in ("'", '"'):
                quote = c
                continue
            if c == "(": depth += 1
            elif c == ")": depth = max(0, depth - 1)
            elif depth == 0 and c in "{;}":
                if c != "{":
                    seg = text[start:i]
                    m = re.match(r"\s*([\w-]+)\s*:\s*(.*)\Z", seg, re.S)
                    if m:
                        line = text.count("\n", 0, start + m.start(1)) + 1
                        yield m.group(1), m.group(2), line
                start = i + 1

    def _find_tokens(self) -> None:
        for rel in self.files:
            suffix = rel.suffix.lower()
            if suffix not in STYLE_EXT | CODE_EXT:
                continue
            text = self.text(rel)
            hexes = CSS_VAR_HEX_RE.findall(text)
            defs = len(CSS_VAR_DEF_RE.findall(text)) if suffix in STYLE_EXT else 0
            is_tok = TOKEN_FILE_NAME_RE.search(rel.name) is not None or len(hexes) >= 3 or defs >= 8
            if str(rel.as_posix()) in set(self.cfg.get("token_files", [])):
                is_tok = True
            if suffix in STYLE_EXT:
                # Token declarations are allowed, not the entire stylesheet.
                for prop, value, _ in self._css_declarations(text):
                    if prop.startswith("--"):
                        self.has_tokens = True
                        for m in re.finditer(r"#[0-9a-fA-F]{3,8}\b", value):
                            if len(m.group()) in (4, 7, 9):
                                self.token_hex.add(self._norm_hex(m.group()))
                continue
            if is_tok:
                self.token_files.add(rel)
                self.has_tokens = self.has_tokens or defs >= 3 or len(hexes) >= 1 or suffix in CODE_EXT
                for h in hexes:
                    self.token_hex.add(self._norm_hex(h))
                if suffix in CODE_EXT:
                    for m in HEX6_RE.finditer(text):
                        self.token_hex.add(self._norm_hex(m.group(1)))

    def _colors(self, rel: Path, lines: list[str]) -> None:
        if rel in self.token_files or is_test(rel) or is_demo(rel) or not self.has_tokens:
            return
        seen: dict[str, int] = {}
        if rel.suffix.lower() in STYLE_EXT:
            for prop, value, line_no in self._css_declarations(self.text(rel)):
                if prop.startswith("--"):
                    continue
                value = re.sub(r"url\([^)]*\)", "", value, flags=re.I)
                for m in re.finditer(r"#[0-9a-fA-F]{3,8}\b", value):
                    if len(m.group()) not in (4, 7, 9):
                        continue
                    h = self._norm_hex(m.group())
                    if h in self.token_hex or h in self.allow_hex:
                        continue
                    if suppression_state(lines, line_no - 1, "off-token-color") == "suppressed":
                        continue
                    seen.setdefault(h, line_no)
            if seen:
                sev = "warn" if len(seen) >= 3 else "info"
                self.add("off-token-color", sev, rel, min(seen.values()),
                         f"{len(seen)} hex color(s) outside the project tokens: {', '.join(list(seen)[:5])}",
                         "use semantic tokens, or explain legitimate exceptions", lines)
            return
        for i, line in enumerate(lines):
            if is_comment(line) or "href=" in line or "url(#" in line:
                continue
            found = [m.group(1) for m in HEX6_RE.finditer(line)]
            if COLOR_HINT_RE.search(line):
                found += [m.group(1) for m in HEX3_RE.finditer(line)]
            if re.search(r"var\([^)]*,\s*#", line):
                continue
            for raw in found:
                h = self._norm_hex(raw)
                if h in self.token_hex or h in self.allow_hex:
                    continue
                if suppression_state(lines, i, "off-token-color") == "suppressed":
                    continue
                seen.setdefault(h, i + 1)
        if seen:
            sev = "warn" if len(seen) >= 3 else "info"
            first = min(seen.values())
            sample = ", ".join(list(seen)[:5])
            self.add("off-token-color", sev, rel, first,
                     f"{len(seen)} hex color(s) outside the project tokens: {sample}",
                     "use semantic tokens, or explain (charts and brand art can differ)")

    def _migrations(self) -> None:
        create_all = []
        for rel in self.files:
            if rel.suffix.lower() == ".py" and not is_test(rel):
                for i, line in enumerate(self.text(rel).splitlines()):
                    if re.search(r"\.create_all\s*\(", line) and not is_comment(line):
                        create_all.append((rel, i + 1))
        if not create_all:
            return
        has_revisions = any(
            f.suffix.lower() == ".py" and "versions" in f.parts and ({"alembic", "migrations"} & {p.lower() for p in f.parts})
            for f in self.files
        )
        rel, line = create_all[0]
        lines = self.text(rel).splitlines()
        if has_revisions:
            self.add("missing-migrations", "info", rel, line, "create_all present next to migrations; keep it out of production startup", "", lines)
        else:
            self.add("missing-migrations", "warn", rel, line, "create_all used and no migration revisions found",
                     "add Alembic revisions so existing databases can evolve", lines)

    def _tsconfig(self) -> None:
        by_dir: dict[Path, list[Path]] = {}
        for rel in self.files:
            if re.fullmatch(r"tsconfig[\w.-]*\.json", rel.name):
                by_dir.setdefault(rel.parent, []).append(rel)
        for d, files in by_dir.items():
            if any(re.search(r'"strict"\s*:\s*true', self.text(f)) for f in files):
                continue
            sev = "warn" if self.mode == "new" else "info"
            hint = "enable strict" if self.mode == "new" else "existing project: adopt incrementally (for example strictNullChecks first), with approval"
            self.add("ts-not-strict", sev, files[0], 1, "tsconfig does not enable strict mode", hint)

    @staticmethod
    def _eval_product(expr: str) -> float | None:
        expr = expr.replace("_", "").strip()
        if not re.fullmatch(r"\d+(\.\d+)?(\s*\*\s*\d+(\.\d+)?)*", expr):
            return None
        total = 1.0
        for part in expr.split("*"):
            total *= float(part)
        return total

    def _limit_drift(self) -> None:
        server: set[float] = set()
        pat = re.compile(
            r"(?i)\b([A-Za-z_]*(?:max|limit)[A-Za-z_]*(?:upload|file|size)[A-Za-z_]*|[A-Za-z_]*(?:upload|file)[A-Za-z_]*(?:max|limit)[A-Za-z_]*)"
            r"\s*(?::\s*[A-Za-z_][\w\[\], .|]*)?\s*[:=]\s*([\d_*\s.]+)")
        for rel in self.files:
            if rel.suffix.lower() in {".py", ".yml", ".yaml", ".toml", ".env"} or rel.name.lower().startswith(".env"):
                if is_test(rel):
                    continue
                for line in self.text(rel).splitlines():
                    m = pat.search(line)
                    if not m:
                        continue
                    val = self._eval_product(m.group(2).strip().split("#")[0])
                    if val is None:
                        continue
                    name = m.group(1).lower()
                    if re.search(r"(^|_)mb($|_)", name):
                        server.add(round(val, 2))
                    elif val >= 1_048_576:
                        server.add(round(val / 1_048_576, 2))
        if not server:
            return
        for rel in self.files:
            if rel.suffix.lower() not in {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte"} or is_test(rel):
                continue
            lines = self.text(rel).splitlines()
            for i, line in enumerate(lines):
                if is_comment(line):
                    continue
                for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(?:MB|Mb|mb)\b", line):
                    if not re.search(r"upload|file|size|max|limit|up to|drop", line, re.I):
                        continue
                    val = round(float(m.group(1)), 2)
                    if val not in server:
                        shown = ", ".join(f"{s:g} MB" for s in sorted(server))
                        self.add("limit-drift", "warn", rel, i + 1,
                                 f"UI mentions {val:g} MB but the server config sets {shown}",
                                 "derive the displayed limit from the same config", lines)

    def _python_pins(self) -> None:
        reqs = [f for f in self.files if re.fullmatch(r"requirements[\w.-]*\.txt", f.name)]
        if not reqs:
            return
        has_lock = bool(self.lockfiles)
        for rel in reqs:
            unpinned = 0
            for line in self.text(rel).splitlines():
                s = line.split("#")[0].strip()
                if not s or s.startswith(("-", "git+", "http")):
                    continue
                if "==" not in s:
                    unpinned += 1
            if unpinned and not has_lock:
                sev = "warn" if self.mode == "new" else "info"
                self.add("unpinned-python", sev, rel, 1, f"{unpinned} requirement(s) without exact pins and no lock file",
                         "pin with == or add a lock file")

    def _ml(self, rel: Path, text: str, lines: list[str]) -> None:
        if is_test(rel) or not ML_IMPORT_RE.search(text):
            return
        func_of: list[int] = []
        current = -1
        for i, ln in enumerate(lines):
            if re.match(r"\s*(async\s+)?def\s", ln):
                current = i
            func_of.append(current)
        split_idx = [i for i, ln in enumerate(lines) if SPLIT_RE.search(ln) and not is_comment(ln)]
        for s in split_idx:
            for i, ln in enumerate(lines):
                if i >= s or is_comment(ln) or func_of[i] != func_of[s]:
                    continue
                if PREPROC_FIT_RE.search(ln):
                    self.add("ml-fit-before-split", "warn", rel, i + 1,
                             "preprocessor is fitted before train_test_split in the same function",
                             "heuristic: trace the call order; fit on training data only", lines)
                    break
            break
        for m in CV_CALL_RE.finditer(text):
            start = m.end()
            depth, end = 1, start
            while end < len(text) and depth and end - start < 600:
                depth += text[end] == "("
                depth -= text[end] == ")"
                end += 1
            args = text[start:end]
            if PROCESSED_NAME_RE.search(args):
                line = text[: m.start()].count("\n") + 1
                self.add("ml-cv-on-processed", "warn", rel, line,
                         f"{m.group(1)} receives pre-transformed data; fold statistics can leak",
                         "pass the whole pipeline and raw features", lines)
        for i, ln in enumerate(lines):
            m = SEARCH_FIT_RE.search(ln)
            if m and PROCESSED_NAME_RE.search(m.group(1)) and not is_comment(ln):
                self.add("ml-cv-on-processed", "warn", rel, i + 1,
                         "hyperparameter search fitted on pre-transformed data", "search over the whole pipeline", lines)

    def _provenance(self) -> None:
        ml_files = [f for f in self.files if f.suffix.lower() == ".py" and not is_test(f) and ML_IMPORT_RE.search(self.text(f))]
        if not ml_files:
            return
        for rel in self.files:
            if re.search(r"provenance|data[_-]?card|datasheet", rel.name, re.I):
                return
            if rel.suffix.lower() in {".md", ".txt", ".yml", ".yaml", ".json"} and re.search(r"provenance|data source|dataset licen", self.text(rel), re.I):
                return
        self.add("ml-no-provenance", "info", ml_files[0], 1,
                 "ML code found but no dataset provenance record (source, license, units)", "add a data card")


# ----------------------------------------------------------------------------
# completion report lint
# ----------------------------------------------------------------------------

SECTION_NAMES = r"(changed|evidence|not verified|risks?(?:[ \t]+and[ \t]+follow-?ups?)?)"
SECTION_MARKED_RE = re.compile(
    r"(?im)^[ \t]{0,3}(?:#{1,6}[ \t]*|\*\*[ \t]*|[-*][ \t]+\*\*[ \t]*)(?:\d+[.)][ \t]*)?" + SECTION_NAMES + r"\b[^\n]*$")
SECTION_BARE_RE = re.compile(r"(?im)^[ \t]{0,3}(?:\d+[.)][ \t]*)?" + SECTION_NAMES + r"[ \t]*:?[ \t]*$")
VAGUE_RE = re.compile(r"\b(should work|looks good|looks fine|appears to|i believe|probably|seems to|ought to)\b", re.I)
EVIDENCE_MARKER_RE = re.compile(
    r"`[^`]+`|\b(passed|failed|exit code|exit 0|screenshot|screenshots|375|768|1280|px|pytest|vitest|playwright|npm|curl|http|status)\b", re.I)


def parse_report(text: str) -> dict[str, str]:
    found = {m.start(): (m.start(), m.end(), m.group(1).lower())
             for rx in (SECTION_MARKED_RE, SECTION_BARE_RE) for m in rx.finditer(text)}
    marks = [found[k] for k in sorted(found)]
    sections: dict[str, str] = {}
    for idx, (start, end, name) in enumerate(marks):
        key = "risks" if name.startswith("risk") else name
        nxt = marks[idx + 1][0] if idx + 1 < len(marks) else len(text)
        sections.setdefault(key, text[end:nxt].strip())
    return sections


def lint_report(text: str, size: str = "M", ui: bool = False) -> list[Finding]:
    out: list[Finding] = []
    sections = parse_report(text)
    required = ["changed", "evidence", "not verified"] if size == "S" else ["changed", "evidence", "not verified", "risks"]
    for name in required:
        if name not in sections:
            out.append(Finding("report-section", "error", "report", 0, f"missing section: {name}"))
        elif not sections[name].strip():
            out.append(Finding("report-section", "error", "report", 0, f"section is empty: {name}"))
    ev = sections.get("evidence", "")
    if ev:
        if not EVIDENCE_MARKER_RE.search(ev):
            out.append(Finding("report-evidence", "error", "report", 0,
                               "evidence has no commands, results, screenshots or measurements"))
        if VAGUE_RE.search(ev):
            out.append(Finding("report-evidence", "warn", "report", 0, "evidence contains vague claims such as 'should work' or 'looks good'"))
        if ui and not all(w in ev for w in ("375", "768", "1280")):
            out.append(Finding("report-responsive", "warn", "report", 0, "UI task: evidence does not mention 375, 768 and 1280 px checks"))
    return out


# ----------------------------------------------------------------------------
# output
# ----------------------------------------------------------------------------

def load_config(root: Path, path: str | None) -> dict:
    cfg_path = Path(path) if path else root / ".builder-profile.json"
    if cfg_path.is_file():
        try:
            return json.loads(cfg_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"warning: could not parse {cfg_path}: {e}", file=sys.stderr)
    return {}


def render(findings: list[Finding], header: str, fmt: str, show_info: bool, scanned: int | None = None) -> str:
    counts = {s: sum(1 for f in findings if f.severity == s) for s in SEVERITY_ORDER}
    if fmt == "json":
        return json.dumps({"header": header, "scanned_files": scanned, "counts": counts,
                           "findings": [asdict(f) for f in findings]}, indent=2)
    out = [header]
    if scanned is not None:
        out.append(f"files scanned: {scanned}")
    out.append(f"errors: {counts['error']}  warnings: {counts['warn']}  info: {counts['info']}")
    for f in findings:
        if f.severity == "info" and not show_info:
            continue
        loc = f"{f.path}:{f.line}" if f.line else f.path
        out.append(f"[{f.severity.upper()}] {f.rule}  {loc}\n    {f.message}" + (f"\n    hint: {f.hint}" if f.hint else ""))
    if counts["info"] and not show_info:
        by_rule: dict[str, int] = {}
        for f in findings:
            if f.severity == "info":
                by_rule[f.rule] = by_rule.get(f.rule, 0) + 1
        out.append("info (hidden, use --show-info): " + ", ".join(f"{k} x{v}" for k, v in sorted(by_rule.items())))
    out.append("Scan results are signals. A clean scan is not proof the project is correct; report what was not verified.")
    return "\n".join(out)


def exit_code(findings: list[Finding], strict: bool) -> int:
    if any(f.severity == "error" for f in findings):
        return 1
    if strict and any(f.severity == "warn" for f in findings):
        return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Builder Profile verifier (read-only)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sc = sub.add_parser("scan", help="scan a project directory")
    sc.add_argument("path", nargs="?", default=".")
    sc.add_argument("--mode", choices=["existing", "new"], default=None,
                    help="existing (default) keeps strictness advisory; new enforces defaults")
    sc.add_argument("--config", help="path to .builder-profile.json")
    sc.add_argument("--format", choices=["text", "json"], default="text")
    sc.add_argument("--strict", action="store_true", help="exit 2 when warnings exist")
    sc.add_argument("--show-info", action="store_true")
    rp = sub.add_parser("report", help="lint a completion report")
    rp.add_argument("file")
    rp.add_argument("--size", choices=["S", "M", "L"], default="M")
    rp.add_argument("--ui", action="store_true", help="require 375/768/1280 px evidence")
    rp.add_argument("--format", choices=["text", "json"], default="text")
    rp.add_argument("--strict", action="store_true")
    args = ap.parse_args(argv)

    if args.cmd == "scan":
        root = Path(args.path)
        if not root.is_dir():
            print(f"error: not a directory: {root}", file=sys.stderr)
            return 3
        cfg = load_config(root.resolve(), args.config)
        mode = args.mode or cfg.get("mode", "existing")
        sc_ = Scanner(root, mode, cfg)
        findings = sc_.run()
        print(render(findings, f"builder-profile scan: {root.resolve()} (mode={mode})", args.format, args.show_info, len(sc_.files)))
        return exit_code(findings, args.strict)

    path = Path(args.file)
    if not path.is_file():
        print(f"error: not a file: {path}", file=sys.stderr)
        return 3
    findings = lint_report(path.read_text(encoding="utf-8", errors="ignore"), args.size, args.ui)
    print(render(findings, f"builder-profile report lint: {path} (size={args.size})", args.format, True))
    return exit_code(findings, args.strict)


if __name__ == "__main__":
    sys.exit(main())
