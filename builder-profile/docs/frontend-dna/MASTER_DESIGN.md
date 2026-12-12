# MASTER_DESIGN.md — Personal Frontend Taste Profile

Scope: DataVision + TITAN AI only. 37 screenshots, 5 recordings, 199 sampled frames. [OBSERVED] visible patterns and sampled colors. [INFERRED] personal taste, proposed exact tokens and implementation rules; not verified source. These are a starting design contract, not a requirement to clone either project. The project-specific DESIGN.md files contain original visual details.

## 1. My Design DNA

[INFERRED from repeated patterns]
1. Build products that make complex workflows understandable, not pages that merely look attractive.
2. Use clean, high-contrast typography, restrained surfaces, clear hierarchy and one dominant product accent.
3. Make the product itself the visual: live data, charts, before/after demos, diagrams and real decision outputs instead of generic stock imagery.
4. Separate expressive marketing from calm, efficient application workspaces; preserve the same design language across both.
5. Design navigation around the user's mental model: modules for independent tasks, stage trackers for sequential workflows.
6. Use motion to communicate state, progress, causality and meaningful transformation; decoration must not interrupt work.
7. Show evidence, uncertainty, exceptions, empty states and next actions; do not imply that a metric is meaningful without context.
8. Maintain a shared semantic token system and light/dark parity, then adapt product color and density to the domain.

Evidence: DataVision's landing 12.5–20s guided four-stage demo, dataset screenshot 204940, cleaning S 57.5–62.5s undo/redo and intelligence map S 127.5–142.5s; TITAN landing 2.5–7.5s before/after, 16–20s comparison, dashboard 171459, scenario S 6.5–12.5s and inventory S 20–22.5s. Both auth screens show split showcase/form. Both app shells use semantic cards, navigation and status feedback. Both have dark mode; DataVision's warm brand and Titan's cool enterprise brand are intentionally not identical.

## 2. Unified design tokens

All exact future tokens [INFERRED / recommended defaults], with palette anchors [OBSERVED] where marked. Use neutral base + one product accent pack, not a mix of the two. Default new enterprise app: cobalt; warm analytical/educational app: terracotta. Select pack after product brief. Do not force a dark-first theme just because AI is involved.

| Token | Cool default light | Warm alternate light | Cool dark | Warm dark |
|---|---|---|---|---|
| page | #F3F4F6 | #F5F3EF | #0A0A0A | #20201E |
| surface | #FFFFFF | #F7F6F2 | #111113 | #2A2A28 |
| inset | #F3F3F4 | #ECE8DF | #18181B | #232321 |
| text | #181B22 | #25221E | #F4F4F5 | #F7F6F2 |
| muted | #525866 | #625C54 | #A1A1AA | #B6B0A7 |
| border | #E8E9EA | #DBD6CB | #27272A | #403D38 |
| primary | #2454D6 | #A24625 | #3B82F6 | #F29978 |
| on-primary | #FFFFFF | #FFFFFF | #0A0A0A | #20201E |
| primary-hover | #1D44B3 | #84371C | #60A5FA | #FDB393 |
| selected | #EAF0FF | #F3E2D9 | #1E2F4D | #492E25 |
| selected-text | #17398A | #84371C | #BFDBFE | #FFD2C3 |
| accent | #F59E0B | #D9663F | #FBBF24 | #F29978 |
| success | #15803D | #008563 | #4ADE80 | #6EE7B7 |
| warning | #A15C00 | #A15C00 | #FBBF24 | #FBBF24 |
| danger | #BE123C | #B4233A | #FB7185 | #FB7185 |
| info | #2454D6 | #2563EB | #60A5FA | #93C5FD |

[OBSERVED] Cool #FFFFFF/#F3F4F6/#181B22/#2454D6/#EAF0FF/#F59E0B, warm #F5F3EF/#F7F6F2/#ECE8DF/#DBD6CB/#D9663F/#A24625, dark #0A0A0A/#111113/#20201E/#2A2A28/#F29978. [INFERRED] remaining roles and contrasts. Warm primary deliberately differs from observed system coral: #D9663F + white is 3.55:1; #A24625 + white 6.11:1. Use coral for charts, decorative emphasis or large text, not small white text. Cool primary/white 6.34:1. Validate all actual pairs and status backgrounds; dark primary uses dark foreground.

Typography [INFERRED]: Inter, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif. Optional Georgia italic for one editorial emphasis on warm marketing; mono ui-monospace for identifiers/code. Do not assume exact font from screenshots. Tabular numerals for KPIs and tables.
| Token | Size / line height | Weight | Tracking |
|---|---|---|---|
| display | clamp(40px,5vw,72px) / 1.02 | 750 | -0.05em |
| section-title | clamp(32px,3.6vw,48px) / 1.1 | 700 | -0.04em |
| page-title | 26px / 1.25 | 650 | -0.025em |
| h3 | 20px / 1.3 | 650 | -0.015em |
| card-title | 16px / 1.4 | 600 | 0 |
| metric | 28px / 1.2 | 700 | -0.025em |
| body | 14px / 1.5 | 400 | 0 |
| small/nav/button | 13px / 1.45 | 500–600 | 0 |
| table/axis | 12px / 1.45 | 400–500 | 0 |
| caption | 11px / 1.4 | 500 | .025em |

Spacing: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96px. Page padding 24px desktop, 16px mobile; card padding 16–20px; grid gap 16px; section gap 32px app / 80–96px landing. Radius: 6px small chip, 8px control, 12px card, 16px large panel, 24px marketing preview, 999px pill. Borders 1px semantic border. Shadows: card `0 1px 2px rgb(24 27 34 / .04)`; floating `0 6px 20px rgb(24 27 34 / .08)`; overlay `0 16px 48px rgb(0 0 0 / .18)`; optional Titan marketing edge `3px 3px 0 #F59E0B`. Do not add big shadows to every card. Dark theme use border rather than heavy shadow. Icons outline 1.75–2px, 16/20/24px; avatar 32/36px.

## 3. Standard component rules

- Buttons: primary solid semantic color, 40px desktop/44px touch, 8px radius, horizontal padding 16px, 13px/600, 16px icon + 8px gap. One dominant CTA per decision region. Secondary border neutral, ghost transparent, danger explicit label, disabled and loading distinguishable, focus-visible 2px ring + 2px offset. Use pill for auth/marketing or intentional segmented control, not all data tools.
- Cards: title + meaningful content + optional action; white/warm surface, subtle border, 12px radius, 16–20px pad. KPI label, value, units/timeframe, qualifier or trend. No decorative badge unless meaningful. Group related metrics, keep critical exceptions visible.
- Inputs: 40–44px, 8px radius, persistent label, 8px label gap, helper and inline error, leading icon only when useful; password reveal; native keyboard and autocomplete support. Forms show validation, submitting, success and retry. Selects accessible and searchable only when needed.
- Tables: 12–14px text, 44px rows, subtle dividers, tinted header, sort/filter/search, sticky header if long, numeric alignment, pagination or virtualization, scoped horizontal scrolling. Use status text+icon, not color alone. Preserve header/body alignment and expose full raw precision on demand.
- Charts: one main question per chart; visible units/axis, legend/labels, readable 12px ticks, accurate scales and tooltips. Actual neutral, forecast primary dashed, band primary 12–18% opacity; risk uses semantic amber/red/green, categorical colors from distinct palette. Avoid mixing arbitrary colors or presenting confidence as certainty. Reserve chart height 280–400px. Add text summary and accessible data alternative. Respect no-data, loading and error.
- Tabs/nav: clear active fill + text, icon optional, use 36–40px rows, sidebar groups, one current-route state; pipeline tracker only when sequential. Avoid duplicate hierarchy. Modals 16px radius/24px pad, focus trap and return; drawer 400–440px desktop, full screen mobile; toasts include action result and optional retry; skeleton matches final dimensions; brand startup loader only when startup really waits.

## 4. Layout and motion rules

[INFERRED] app shell: 248px sidebar, compact 72px rail, 64px topbar; 12-column content grid. Desktop 4 metric columns, 2 analytical columns, 1 full-width detail; allow five metrics only if clearly related. Page starts with title/description and one principal action, followed by summary → analysis → records/actions. Header controls grouped; global search optional based on product need. Landing max-width 1200–1280px; strong hero promise and real product preview, interactive use-case demo, evidence/FAQ and CTA. Authentication 52/48 or 55/45 split, centered form width 420–480px, product-specific explanatory showcase; on mobile prioritize form.

Responsive targets [INFERRED, not observed]: <640px 1 column, 16px padding; 640–767px 2 columns if content allows; 768–1023px compact sidebar/2-column KPIs; ≥1024px full shell and 4 KPI columns where width allows; ≥1280px wide layouts. Test 375/390/768/1024/1440px and 200% zoom. Never let controls collide or chart labels overflow. No global horizontal scroll; local table overflow is allowed.

Motion [INFERRED]: 120ms hover, 160ms control, 200ms overlay, 300–450ms chart, ≤500ms hero state; cubic-bezier(.2,.8,.2,1) or ease-out. Animate opacity/transform, not layout-heavy dimensions except bounded expansion. Pause/resume automatic demos, respect reduced motion, no forced parallax, no scroll-jacking. No spinner without a status, timeout/retry path or bounded backend progress. Keep overlays from covering headlines. Skeleton for data loads; brand mark for actual startup. Exact existing durations/easing Not visible.

## 5. DO / DON'T

DO: choose product-specific accent; use real product UI visuals; distinguish landing vs app; show stages, states, data freshness, units and next action; use theme-aware semantic tokens; prove accessibility, responsive layout and error flows; discuss design plan before implementation; preserve approved existing UI; audit against screenshots after changes.

DON'T: default purple gradients/glassmorphism, generic AI sparkle/stock assets, oversized dashboard hero cards, gratuitous badges, unbounded animation, auto-advancing essential content without controls, hard-coded colors per page, redundant nested containers, illegible metadata, fake metrics/live status or nonfunctional demo controls. Avoid full redesigns without explicit approval; avoid assuming code stack from rendered UI.

## 6. Production-grade improvement priorities

1. Contrast/legibility: fix DataVision small white-on-coral controls; test both themes and all states, body ≥14px, charts ≥12px, normal text ≥4.5:1, visible focus and 44px touch targets.
2. Density: reduce KPI and nested-card overload; prioritize one decision per panel; deduplicate sidebar/stepper/tab layers when possible.
3. Motion: isolate Titan curved landing transitions from content, remove blank gaps, pause demos and respect reduced motion; keep startup vs data loads distinct.
4. States: Copilot spinner unresolved within supplied recording; add timeout/retry/error, test empty/loading/error/success and stale data on every route; preserve semantic focus.
5. Engineering consistency: central tokens and variants, shared AppShell/PageHeader/KpiCard/ChartCard/DataTable/FormField/StatusBadge/AsyncState, responsive snapshots and keyboard/axe checks. Verify data semantics, e.g. health vs reorder-needed and model metrics. Source-code quality cannot be judged from screenshots.

Tech stack [INFERRED, not visible]: React + TypeScript as a suitable SPA default; CSS variables with CSS modules or Tailwind (choose repo convention); accessible primitives, Lucide-like icons, Recharts/ECharts or equivalent; router and server-state caching. No claim that either project uses these from visual evidence. Keep existing stack unless user asks to change it. No dependency churn for styling alone.

## 7. Final instruction block

When building a frontend for me, read this DESIGN.md first and follow it strictly. Use it as a design contract, not as an excuse to clone previous pages. First identify the product, users, core workflow and decisions. Propose the layout, accent pack, component hierarchy, responsive states and interaction plan before implementing. Respect existing approved code and tokens. Build a clean product-led UI with real data, compact semantic cards, clear navigation, meaningful charts, one dominant action and explicit asynchronous states. Apply the exact recommended token system and component rules, adapting only where the product requires it. Use restrained motion, light/dark parity, keyboard access and 44px touch targets. Never invent functionality or data. Before handoff, verify the actual routes, screenshots at 375/768/1024/1440px, focus and contrast, layout overflow, chart labels, loading/empty/error states, and production build. Report decisions, deviations, unresolved issues and evidence. Do not redesign unrelated pages without approval.
