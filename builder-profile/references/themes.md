# Theme Modules (project-specific looks)

Pick the project's existing theme. New projects without direction: **Warm Paper**; data-dense enterprise tools: **Editorial Flat**. These are older project-derived defaults, not verified current CSS. For new warm/cool projects, prefer the newer [personal/design-system.md](personal/design-system.md) palette and adapt its roles to existing names. Verify current project values before reuse.

## Semantic tokens every theme must define
`--canvas --surface --ink --ink-muted --line --accent --accent-fg --selected-bg --selected-fg --selected-border --success --warning --danger --radius-card --radius-pill --shadow-card` for light and dark. Use these semantic roles or map to existing project tokens; do not invent duplicate roles. Selection and active states use the `--selected-*` tokens, so each theme decides its own look.

## Themes

| Theme | Canvas / surface | Accent | Selected state | Fonts | Use for |
|---|---|---|---|---|---|
| Warm Paper (DataVision) | `#F4F3EE` / `#F8F7F3`, line `#D8D3C7`; dark `#20201E` / `#292927` | terracotta `#D9653F` for decorative/chart accents (use accessible action contrast, e.g. `#A24625` with white) | accent at 10% fill, accent text and 20% border | Inter | guided data and ML tools |
| Parchment Indigo (CodeOracle) | `#F5F1E9` / `#FFFDFC`, ink `#181715` | indigo `#4C4FD6` | indigo surface `#EAE9FB` with indigo text | Manrope, Inter, JetBrains Mono | engineering tools with code views |
| Editorial Flat (Titan AI) | `#F3F4F6` / `#FFFFFF`, ink `#181B22`; dark `#0A0A0A` / `#111113` | blue `#2454D6`; amber `#F59E0B` for emphasis only | ink fill with inverse text (landing) or blue surface `#EAF0FF` (app sidebar) | Inter, mono for SKUs | enterprise dashboards |
| Apple Modern | `#F5F5F7`, ink `#1D1D1F` | `#007AFF` | soft blue tint | Inter or SF | light product pages |

## Status colors
Green healthy, amber needs attention, red risk, neutral for unknown. Destructive actions are red in every theme (DataVision's near-black destructive token is a known inconsistency, see D8).

## Rules
- No hex values outside the tokens in app screens; chart libraries read CSS variables.
- Dark mode is warm charcoal or near-black from the same family, never an unrelated palette.
- Do not introduce a new accent hue (for example dark green) without an explicit decision.
- Light-only landing pages are allowed if the app itself supports both modes.
