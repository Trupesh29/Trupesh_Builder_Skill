# DataVision - DESIGN.md

## 1. Overview
- [OBSERVED] No-code ML SaaS: dataset profiling, cleaning, training, analysis, lineage and exports. Landing explicitly addresses students, analysts, researchers and small teams (landing 26.5–30s).
- [INFERRED] Warm, guided, editorial, approachable analytical workspace; more explanatory than operational.
- [OBSERVED] Light and dark auth (204713–204748); light workspace screenshots and dark overview (system 182.5–184.5s). Landing light.

**Evidence convention:** [OBSERVED] indicates a visible element or exact sampled raster color, not verified CSS. [INFERRED] indicates estimated CSS sizing or a proposed translation of visual evidence. Not visible = not verified; no source code supplied. Screenshot references use the final six filename digits. L = landing recording; S = system recording. All untagged descriptive values within an explicitly tagged bullet inherit that tag. Captures ~1478–1481 × 780–786 px; browser zoom/device pixel ratio unknown.

## 2. Pages & Screens Inventory

### Page: Landing / marketing
- [OBSERVED] Purpose: explain no-code ML and convert visitors. Floating pill header (logo, Product, Workflow, Models, Explainability, Sign in, Try DataVision); thin colored scroll-progress line. Light canvas, black CTA, teal/purple/terracotta data graphics, warm beige section alternation.
- [INFERRED] Centered container 1120–1280 CSS px; 64–100px section padding; 2-column editorial split or centered single column; 20–32px preview radius.
- [OBSERVED] Top-to-bottom: hero “See the story inside your data” with translucent rounded vertical bars, prompt/upload example (L 0); dataset-health demo, metrics, distribution and score (1.5–3.5); industry selector with six cards surrounding circular chart (5–11); four-stage Profile/Clean/Train/Explain demo, left rail/right preview (12.5–20); 18-algorithm/four-stage/three-format/two-problem/full undo-redo bento facts (22.5); prediction lab, input sliders and awaiting result (24–25); four audience cards (26.5–30); traceability flow Original/Cleaned/Compared/Explained and six evidence tiles (32.5–35); FAQ accordion (37.5–41.5); large CTA and footer (43.5–46).
- [OBSERVED] Hover/active industry and workflow state, accordion open, sticky header, scroll progress, example waiting state. Prediction success/error Not visible.

### Page: Authentication / Sign in
- [OBSERVED] 204713, 204748. Two-pane split; left logo, eyebrow, headline with italic serif emphasis, workflow illustration, five labeled stages, stage indicator/footer; right theme control, centered card, Sign in/Create account segmented tabs, Google button, separator, session-expired notice, email, password with reveal, remember checkbox, forgotten password link, submit, alternate-account link, terms/privacy footer.
- [OBSERVED] Light #F5F3EF/#EFECE5, form #F7F6F2, CTA #A24625; dark #20201E/#2A2A28, CTA #F29978. Notice #E0F0E6 sampled in light. Theme shown in both modes; stage illustration differs by snapshot; exact animation Not visible (no auth video).
- [INFERRED] 52/48 split, form 420–480px max, inputs 42–46px, radius 12–24px. Focus/validation/success Not visible; session expiry state visible.

### Page: Authentication / Create account
- [OBSERVED] 204725, 204737. Same split shell and stage illustration, selected registration tab, Google CTA, full name/work email pair, optional workspace name, password/confirm password pair, consent checkbox, create account CTA, sign-in link, theme and legal footer. Light and dark; no completed registration visible.
- [INFERRED] Two-column form subgrid, 12px gap, stack at narrow widths. Colors and dimensions as sign in. Hover/focus/error Not visible.

### Page: Dataset Profiler
- [OBSERVED] 204940/204958/205015/205030; S 0–27.5s. Sidebar and header persistent; five-step pipeline pill. Dataset identity/version selector, Manage datasets, Proceed to Cleaning, five KPI tiles, seven tabs, main content. Cream cards #F7F6F2, table/control fill #ECE8DF, accent #D9663F, green status. [INFERRED] 5-column metrics, full-width analytical panel, 16–24px gaps.
- [OBSERVED] Preview: search, pagination, columns selector, CSV action, table and row count (S 6s). Columns: searchable sortable metadata, role/type/missing/unique/quality chips (10–12.5s). Outliers: feature selector, IQR/Z-score/percentile segmented control, bounds, histogram, flagged rows (14–17.5s). Distribution: feature/target selector, summary statistics, histogram (19–20s). Missing Values: matrix and column table (22.5s). Correlation: Pearson/Spearman/Kendall controls, heatmap, strongest pairs (25s). Data Quality: score and check table (27.5s).
- [OBSERVED] Manage Datasets modal at 2.5–5s: backdrop blur/dim, drop zone, dataset list, active badge, close; dataset dropdown, version menu, focus orange border, no-issue and review badges. OS energy saver popup in recording is not a product toast. Upload completion/error Not visible.

### Page: Data Cleaning
- [OBSERVED] 205049/205104/205115; S 30–68.5s. Shared shell/stepper, dataset summary, quality delta and proceed button, six KPI tiles, left operation editor and right history rail, cleaned data preview below. Warm base #F7F6F2, inset #ECE8DF, active #D9663F, green clean/red destructive/amber review. [INFERRED] Main grid ~70/30, 16px gap.
- [OBSERVED] Missing Values: column/strategy selects, instructional notice, apply/reset. Duplicates: no duplicate rows empty state (40s). Outliers: method/action/bounds/apply (42.5–47.5s). Data Types: current/target type and warning (50s). Column Ops: rename/drop/merge/split (52.5s). Encoding & Scaling: target/transformation (55s). History lists operation types and status, reset-all, undo/redo (57.5–62.5s), success banner and quality change 100→97→100; cleaned table, pagination and export (65–68.5s). Focus outline and native selects visible. Destructive confirmation/error Not visible.

### Page: Model Training
- [OBSERVED] 205202/205218; S 70–97.5s. Shared shell, readiness badges and target/dataset/champion/quality KPI strip; seven-stage horizontal wizard. [INFERRED] full-width wizard, four-column metrics, 2-column algorithm cards; 12–20px radius.
- [OBSERVED] Configure Target: selector, numeric stats, recommendation, classification/regression toggle, target distribution, optimization metric (70–80s). Split & Validation: holdout / k-fold / stratified options, split visualization, folds selector, leakage notice (82.5s). Configure Sampling: enable switch, ratio/row count, slider, seed, preview stats, caution (85s). Select Features: searchable checklist table (87.5s). Select Algorithms: two-column cards with recommendation tags (90–92.5s). Configure Tuning tab visible, content Not visible. Compare & Results: model leaderboard, metrics, champion, continue to analysis (95–97.5s); 205202 shows no models trained/empty leaderboard; 205218 shows reconnecting/progress 0%, stage tracking, cancel/refresh/log. Active coral pills, colored KPI rails, green ready and muted empty states. Training error Not visible.

### Page: Analysis Center
- [OBSERVED] 205255/205309/205319/205330; S 99–125s. Model metadata header, model picker, return to training/export, five segmented tabs. Coral and pale coral series, black comparison series, warm cards. [INFERRED] Overview 1:2 controls/chart, performance 2×2 charts, prediction 1:2 form/result.
- [OBSERVED] Overview: five metrics (including negative R² and ready), comparison checkboxes and metric selection, horizontal benchmark chart, model leaderboard; model switching XGBoost/CatBoost (99–108.5s). Performance: actual vs predicted, residual vs predicted, histogram, error by target range (110–112.5s). Explainability: method controls, feature-count select and feature importance (115s). Errors: heatmap and segment bars, searchable expandable error records (117.5–120s). Prediction: single-record fields and run/reset, Awaiting Input empty result (122.5–125s). Result/error Not visible. Negative model scores are visually disclosed rather than hidden.

### Page: Intelligence Map
- [OBSERVED] 205357; S 127.5–142.5s. Header, legend and zoom/Fit View, horizontal node canvas, right lineage inspector; bottom pipeline health and alerts. Nodes shown: Dataset, Cleaning, Feature Selection, Target Setup, Model Training, Champion Model, Predictions. Node selection changes orange outline and inspector title/metrics/links; inspector tabs Overview/Metrics/Parameters/Artifacts visible, non-overview contents Not visible. Green completed, coral running, amber warning, gray not run. [INFERRED] canvas ~70%, inspector ~30%; 16px card radius; overflow horizontal within canvas. Keyboard pan/zoom/accessibility Not visible.

### Page: Reports & exports
- [OBSERVED] 205415; S 145–147.5s. Title/subtitle and refresh; three status cards, export type select/context scope and create export CTA, history panel with zero shown/empty state. #F7F6F2 cards, #D9663F action, status accents. [INFERRED] 3-column KPI grid, full-width export and history. Job success/download/error Not visible.

### Page: Help Guide
- [OBSERVED] 205428; S 149–162.5s. Completion/quick-start panel, four progress cards, eight end-to-end workflow cards (Account, Import, Profiling, Cleaning, Training, Evaluation, Reports, Intelligence Map); feature-reference cards for pages and technical limits row. 4-column workflow, 3-column feature cards; warm white, coral links, tinted icon tiles. [INFERRED] 16px gap, 16–24px card padding. Completed state visible; alternate progress states Not visible.

### Page: Account Settings
- [OBSERVED] 205438; S 165–172.5s. Title and four tabs. Profile: email read-only, full name and workspace fields, save; Password & Security: set/confirm password, set password CTA; Connected SSO tab visible, content Not visible (transient blank while switching); Active Sessions: device list, current-session badge, refresh/sign out/revoke. [INFERRED] main width 1120px, profile fields ~600px, 16–24px radius. Colors warm cream/coral; save result/validation Not visible.

### Page: Overview Dashboard
- [OBSERVED] 205451; S 175–184.5s. Header, active dataset selector and Review Analysis/Export, five summary cards, four pipeline progress cards, dual quality trend/model comparison charts, recommended next action and readiness checks, recent pipeline activity table/search/filter. Completion badges, dropdown and theme switch. Light cream/terracotta; dark charcoal and coral at 182.5s. [INFERRED] 5-column metrics, 4-column stage grid, 2-column charts; 16–24px spacing. Empty dashboard Not visible.

### Additional global screens/states
- [OBSERVED] Header dataset picker (S 0, 177.5–180), export button, search, theme, notification/user controls. Dataset modal detailed above. Sidebar collapse control visible; collapsed result Not visible. Hover tooltips (S 32.5, 61, 62.5), focus outlines, native selects; keyboard paths and toast queue Not visible. Forgotten password link visible; destination Not visible.

## 3. Color System
| Role | Name | Hex | Where used |
|---|---|---|---|
| Primary | terracotta | #D9663F [OBSERVED] | system CTA, active stage |
| Accessible action | deep rust | #A24625 [OBSERVED] | light auth CTA; [INFERRED] use for system normal white text |
| Accent | peach | #EBBDAA [OBSERVED] | benchmark comparison |
| Selected bg | blush | #F3E2D9 [INFERRED] | selected sidebar |
| Page | warm canvas | #F5F3EF [OBSERVED] | workspace shell |
| Card/sidebar | porcelain | #F7F6F2 [OBSERVED] | panels |
| Inset | oat | #ECE8DF [OBSERVED] | controls/table headers |
| Auth showcase | cream | #EFECE5 [OBSERVED] | left pane |
| Modal | warm white | #F7F6F2 [INFERRED] | dataset modal |
| Heading/body | ink / taupe | #25221E / #625C54 [INFERRED] | text |
| Muted/disabled | taupe / gray | #777166 / #A8A29A [INFERRED] | secondary text / disabled |
| Border | sand | #DBD6CB [OBSERVED] | outline |
| Success | green | #008563 [INFERRED] | clean, complete |
| Success bg | pale mint | #E0F0E6 [OBSERVED] | auth notice |
| Warning/error/info | amber/crimson/blue | #A15C00 / #B4233A / #2563EB [INFERRED] | badges, operation rails |
| Dark canvas/card | charcoal | #20201E / #2A2A28 [OBSERVED] | dark auth; similar dark overview |
| Dark text/muted | ivory/gray | #F7F6F2 / #B6B0A7 [INFERRED] | dark mode |
| Dark CTA | salmon | #F29978 [OBSERVED] | dark auth |
| Landing accent | teal/purple | #2BC6C6 / #7865D9 [INFERRED] | data viz |
| Chart sequence | coral, peach, black | #D9663F, #EBBDAA, #171717 [first two OBSERVED; black INFERRED] | analysis comparison |
| Landing gradient | pastel wash | #D8F5E6, #E5DCF9, #FAE9BC [INFERRED] | hero and CTA; exact stops/direction Not visible |

## 4. Typography
[OBSERVED] Sans-serif UI, italic serif accent on auth, compact numeric/table labels. Exact families, tracking and line heights Not visible. [INFERRED] Inter, system-ui, sans-serif; editorial accent Georgia, serif; mono ui-monospace, monospace only when needed. All values below inferred CSS targets, not measured source.
| Element | Size | Weight | Line height | Tracking | Color |
|---|---|---|---|---|---|
| H1 marketing | 72px | 700 | 1.02 | -0.05em | #25221E |
| H2 marketing | 48px | 650 | 1.1 | -0.04em | #25221E |
| H1 app | 26px | 700 | 1.25 | -0.025em | #25221E |
| H3 | 20px | 650 | 1.3 | -0.015em | #25221E |
| H4/card | 15px | 650 | 1.4 | 0 | #25221E |
| Body | 14px | 400 | 1.5 | 0 | #625C54 |
| Small | 13px | 500 | 1.45 | 0 | #625C54 |
| Caption | 11px | 500 | 1.4 | 0.025em | #777166 |
| Button/nav | 13px | 600 | 1.3 | 0 | foreground by state |
| Table | 12px | 400 | 1.45 | 0 | #25221E |
| Stat | 26px | 700 | 1.2 | -0.025em | #25221E |

## 5. Spacing & Layout
- [OBSERVED] Inset sidebar and header panels, subtle grid behind app, horizontal stepper, dense cards and long scrolling main region. Auth ~52/48 visual split. Sidebar ~18–19% of screenshot. Landing centered sections. No phone/tablet screenshots.
- [INFERRED] spacing 4/8/12/16/20/24/32/40/48/64/80/96px; application padding 24px, gap 16px, card pad 16–20px, sidebar 248–272px, header 64px, shell inset 12px, max width 1600px app/1200px marketing. Suggested breakpoints 640/768/1024/1280px: 1/2/4+ grid, sidebar drawer <768px, compact rail 768–1023px. Actual responsive behavior Not visible.

## 6. Buttons
All numeric values [INFERRED]; visible shapes/colors [OBSERVED] unless stated. Height 36–40px app / 44px auth, 12–16px horizontal padding, 13px/600, icon 16px, gap 8px.
| Type | Fill/text/border | Radius | States |
|---|---|---|---|
| Primary | #D9663F / white / none | 999px | active coral observed; use #A24625 for AA, hover #84371C inferred |
| Secondary | #F7F6F2 / #25221E / #DBD6CB | 999px | hover #ECE8DF inferred |
| Ghost | transparent / #625C54 / none | 8px | hover warm inset inferred |
| Icon | neutral / #625C54 / subtle border | 8px | 36px square; focus observed on controls, icon focus Not visible |
| Danger | pale red / #B4233A | 8px | destructive label and disabled apply visible; hover Not visible |
| Disabled | muted coral/neutral | inherited | noninteractive appearance observed; semantics Not visible |
Dark auth salmon #F29978 with dark text recommended. Focus 2px #A24625 plus 2px offset inferred; reduced motion inferred. Leading icons, trailing arrow for forward actions observed.

## 7. Other Components
Dimensions are [INFERRED]; visible components [OBSERVED]. Default text 13–14px, border 1px #DBD6CB, radius 12–16px, pad 16px, light #F7F6F2, dark #2A2A28. Exact shadow/hover/focus behavior Not visible unless called out.
| Component | Style/behavior |
|---|---|
| Cards | warm white, minimal border, 12–16px radius, metric 24–28px; tinted status rails |
| Inputs | #ECE8DF or warm white, 38–42px height, 8px/pill radius, label above; orange focus observed S 17.5/35 |
| Select | rounded neutral field, native menus observed, 38px; orange focus |
| Tables | oat header, subtle row dividers, 36–44px rows, 12–13px; search, filters, pagination, status chips |
| Tabs | pill active terracotta, neutral inactive; pipeline pills distinct from task tabs |
| Badges | muted green/amber/peach background, 11px/600, compact pill; semantic text |
| Modal | centered warm panel, 16px radius, 24px padding, blurred/dim backdrop; close; S 2.5–5 |
| Dropdown | warm surface, border, shadow, selected dataset; native selects also observed |
| Toast/banner | inline mint success undo/redo, S 57.5; floating app toast Not visible |
| Tooltip | compact neutral overlay observed on quality controls; exact values Not visible |
| Charts | coral/peach bars, scatter, correlation heatmap, thin grid, legend, small axes; chart controls and download icons |
| Navbar | floating pill marketing, logo/links/black CTA; app header search/dataset/status/export |
| Sidebar | inset surface, outline icons, peach selected fill + left accent |
| Footer | marketing links + legal; auth legal links; workspace footer Not visible |
| Loader/skeleton | training status/progress/log, awaiting input; skeleton and branded loader Not visible |

## 8. Radius, Shadows, Borders & Effects
- [OBSERVED] Soft round cards, pill controls, low-elevation surfaces; background grid, blurred modal backdrop, pastel marketing wash. No prominent glassmorphism.
- [INFERRED] Radius 6/8/12/16/24/999px; border 1px #DBD6CB. Shadow-sm `0 1px 2px rgb(37 34 30 / 0.04)`; shadow-panel `0 8px 24px rgb(37 34 30 / 0.06)`; shadow-overlay `0 16px 48px rgb(37 34 30 / 0.15)`; backdrop blur 6px; grid 32px. Exact CSS and gradient stops Not visible.

## 9. Icons & Imagery
[OBSERVED] Small outline symbols, tinted icon containers, initials avatar, product diagrams/charts instead of stock photos. [INFERRED] Lucide-like 1.5–2px stroke, 16–20px UI icons, 24px feature icons; library Not visible. Avatar 32–36px inferred. Auth diagram uses schematic tables and bars.

## 10. Motion & Interaction
[OBSERVED] L 5–11 industry change, 12.5–20 workflow switch, 37.5–41.5 accordion, scroll-progress; S 2.5–5 modal, 57.5–62.5 undo/redo, 127.5–142.5 selected node inspector, 182.5 dark switch. Exact duration/easing Not visible. [INFERRED] hover 120ms, controls 160ms, overlays 200ms, charts/reveals 300–450ms; easing cubic-bezier(.2,.8,.2,1). Respect reduced motion, don't animate long tables, no layout shift. Auth stage variations visible only as stills, no timing claim.

## 11. UX Patterns
[OBSERVED] Sidebar plus stage tracker; dataset context and version; progressive training wizard, operation history, data quality feedback, model comparison, traceable lineage; explicit awaiting input, zero export, duplicate-free and reconnecting states. [INFERRED] persist selections, preserve scroll only within same view, reset route scroll, allow undo, show retry and non-blocking recovery; test error paths, keyboard flow, real upload and prediction. Actual backend behavior Not visible.

## 12. Accessibility & Quality Check
- [OBSERVED] #D9663F with white yields 3.55:1; normal white button text risks AA failure. #A24625 with white 6.11:1. [INFERRED] use deep rust for filled controls, coral for data accents; dark text on salmon (white gives ~2.19:1).
- [OBSERVED] Small axes, dense labels, warm low-contrast separators; nested panels and sidebar+stepper+tabs+wizard compete. [INFERRED] body ≥14px, table/axis ≥12px, muted contrast ≥4.5:1; combine panel layers, separate global and local hierarchy.
- [OBSERVED] Raw long decimal precision in distribution stats (205030); [INFERRED] format to 2–3 significant decimals and expose full value in detail.
- [INFERRED] focus-visible 2px, touch targets 44px, semantic headings/tables, status icon+text, keyboard modal trap/return, chart alternatives and reduced motion. Actual keyboard support/tap target CSS/accessibility tree/mobile Not visible.

## 13. Suggested CSS Variables / Tailwind Tokens
[INFERRED] implementation mappings from sampled colors, with accessible action adjustment. Exact repo/Tailwind usage Not visible.
```css
:root {
  --color-primary:#A24625; --color-brand:#D9663F; --color-accent:#EBBDAA;
  --color-page:#F5F3EF; --color-surface:#F7F6F2; --color-inset:#ECE8DF;
  --color-text:#25221E; --color-muted:#625C54; --color-border:#DBD6CB;
  --color-success:#008563; --color-warning:#A15C00; --color-error:#B4233A;
  --color-info:#2563EB; --color-selected:#F3E2D9;
  --font-sans:Inter,system-ui,sans-serif; --font-serif:Georgia,serif;
  --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px;
  --space-5:20px; --space-6:24px; --space-8:32px; --space-12:48px; --space-16:64px;
  --radius-sm:8px; --radius-md:12px; --radius-lg:16px; --radius-xl:24px;
  --shadow-card:0 1px 2px rgb(37 34 30 / .04);
  --shadow-overlay:0 16px 48px rgb(37 34 30 / .15);
}
[data-theme='dark'] {
  --color-primary:#F29978; --color-page:#20201E; --color-surface:#2A2A28;
  --color-inset:#232321; --color-text:#F7F6F2; --color-muted:#B6B0A7;
  --color-border:#403D38; --color-selected:#492E25;
}
```
```js
// Tailwind v3-style theme extension; adapt to installed version.
export default {theme:{extend:{colors:{primary:'var(--color-primary)',brand:'var(--color-brand)',page:'var(--color-page)',surface:'var(--color-surface)',ink:'var(--color-text)',muted:'var(--color-muted)',line:'var(--color-border)'},fontFamily:{sans:['Inter','system-ui','sans-serif'],serif:['Georgia','serif']},borderRadius:{panel:'16px',control:'8px'},boxShadow:{panel:'var(--shadow-card)',overlay:'var(--shadow-overlay)'}}}};
```
