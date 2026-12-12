# Project Decisions

Project-specific choices Trupesh has made. Decided on 2026-12-10 unless noted. "Default" means used for new projects and never forced on existing ones.

## Profile-wide decisions (D1-D8) with his refinements

| ID | Decision | Notes |
|---|---|---|
| D1 | Tailwind: v4 is the default for new projects | Existing projects keep their version (Titan 4, DataVision 3) |
| D2 | Italic serif accent word: showcase mode only | Never in app screens |
| D3 | Default auth page: story panel plus form (Titan style) | Existing auth pages are preserved |
| D4 | Brand motion kit: opt-in per project | |
| D5 | TypeScript strict: on for new projects | Existing projects adopt incrementally, with approval |
| D6 | Default theme: Warm Paper; Editorial Flat for data-dense enterprise tools | |
| D7 | Pin exact versions. New-project defaults: Python 3.12, PostgreSQL 16, Node 22 | Newest versions he has run; confirm before first use |
| D8 | Destructive color is red in every theme | DataVision's near-black token is to be corrected when that project is touched |

## Refinements (apply everywhere)
- R1: His stack is a default, not a mandate.
- R2: Preserve the technology and design language of existing projects.
- R3: Selection states use theme semantic tokens, not always black.
- R4: Automated checks are context-aware, not blanket rejections.
- R5: File size is a maintainability signal, not a rigid limit.
- R6: Explicit approval for large and high-risk tasks; no extra friction for simple ones.

## Per-project preserve notes

| Project | Preserve | Known open issues (see register) |
|---|---|---|
| Titan AI | Inter, blue `#2454D6` action color, amber for emphasis only, flat work-mode app, logo mark and intro/loader motion, light and dark `--ds-*` tokens | U1-U10, O1-O3 |
| DataVision | Warm paper and terracotta tokens, floating frosted shell, grid backgrounds, light-only landing, saved pipeline artifact design | U11-U20, O4, O5 |
| CodeOracle | Parchment canvas, charcoal ink, indigo accent, Manrope/Inter/JetBrains Mono, dark code panels | no audit yet |

## Not yet decided
- Default stack for landing-heavy sites (for example a Next.js option).
- Whether to correct DataVision and Titan open issues now or only when each project is touched.
