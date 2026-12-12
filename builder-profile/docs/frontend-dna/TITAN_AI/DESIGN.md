# TITAN AI - DESIGN.md

## 1. Overview
- [OBSERVED] Supply-chain intelligence SaaS: forecasting, scenarios, inventory, anomalies, product/category analytics, reports, alerts and ML operations.
- [INFERRED] Target: operations teams, inventory planners and analysts; precise, decision-led, enterprise mood. Marketing more expressive than app.
- [OBSERVED] Light system screenshots, dark system recording; alternating black/white landing sections and black/white split auth. Theme setting supports Light/Dark/System.

Evidence convention: [OBSERVED] visible or sampled raster colors (not verified CSS). [INFERRED] CSS estimates/proposed equivalents. Not visible = not verified. Screen references use last six digits of filename. L = landing, A = auth, S = system recording. All values in tagged bullets inherit tag. PNG captures ~1481×780–786; video viewport ~1850×980, browser zoom/DPR unknown. No code or mobile captures.

## 2. Pages & Screens Inventory

### Page: Landing
- [OBSERVED] Product storytelling with sticky floating pill nav (logo, Use cases, How it works, Intelligence, Capabilities, FAQs, Launch Titan AI), alternating light #FAFAFA and near-black #0A0A0A, white cards, blue CTA, amber edge accent, curved section dividers, grid lines. [INFERRED] container 1200–1360px, section padding 80–112px, 2-column split, 12–20px radius.
- [OBSERVED] Top-to-bottom: branded loader (L 0); hero Without Titan/With Titan toggle, spreadsheet preview vs recommendation card, Book a demo, three outcome stats (2.5–7.5); four planning questions/capabilities and human-review strip (10); category use-case rail (Grocery, Apparel, Electronics, Home/seasonal), contextual planning card (11–15); CSV-to-decision draggable comparison and Upload/Map/Forecast/Act step cards (16–20); intelligence rail Forecast/Inventory/Risk Radar/Scenario Lab, preview chart, pause/resume and day selection (21.5–25); replenishment timing slider with stock runway, lead time, review window (26–27.5); transparent calculation demo with input steppers and three steps (30–32.5); Sense/Predict/Decide module cards and CTA (35–40); FAQ (40); curved transition and final brand mark/CTA heading (42.5–47.5). Footer below recording boundary Not visible.
- [OBSERVED] Hero headline animates/switches (5–6s), selected tabs, step and card focus, slider drag and input calculations, scroll progress/section-aware nav, pause/resume. At 43.5s curved white section overlaps final heading; 42.5/45s large near-blank section. No reduced-motion or mobile evidence.

### Page: Authentication / Sign in
- [OBSERVED] 171025; A 0–2.5s. Left black showcase: logo, eyebrow, bold heading with amber underline, supporting text, sales/inventory/lead-time cards connected to recommendation, bottom human-review/demo disclaimer. Right neutral canvas, back link, centered white bordered form with amber offset edge, segmented tabs (active black), email/password/reveal, blue pill CTA, sign-up link, demo hint, copyright. [INFERRED] split 55/45, form max-width 440px, input 40–44px, radius 12–16px, offset 2–4px. #0A0A0A/#111113, #FAFAF9/#FFFFFF, #1E3FC8/#F59E0B sampled auth colors. Animation: connector/decision card appears 0–1s, disclaimer by 2.5s. Failed login/success Not visible.

### Page: Authentication / Create account
- [OBSERVED] 170925; A 5–8s. Same shell; headline changes to CSV-first story; selected Create account; full name, organization, email, password with reveal, create CTA, sign-in link. Blue focus outline at 7.5s; browser autofill popup (not app dropdown). [INFERRED] same dimensions/colors as sign in. Validation, submit result, reset password screen Not visible.

### Page: Executive Dashboard
- [OBSERVED] 171459; S 0–2.5s. Persistent sidebar/header, title/subtitle, Business overview four metrics, Operational attention four metrics, actual vs predicted demand and revenue trend, inventory health donut, top product rankings, recent alerts. Light #F3F4F6 canvas/#FFFFFF cards/#181B22 text/#2454D6 data; dark #0A0A0A/#111113, bright text; status green/amber/red. [INFERRED] four-column KPI rows, 2-column charts, 3-column lower panels; padding 24px, gap 16px. Warning outline visible; empty/error Not visible.

### Page: Demand Forecasting
- [OBSERVED] 171514; S 3.5–5s. Title, filter/export, four KPIs (accuracy, RMSE, horizon, next demand), full-width historical and predicted line chart with dashed blue future series, confidence band, forecast-start marker; feature contributions and additive prediction attribution, category summary and seasonal chart. [INFERRED] full-width chart 360–440px, lower 2-column grid. Standard surfaces, blue band/green contribution bars. Axis labels and legend visible; tooltip on this page Not visible. Empty/error Not visible.

### Page: Scenario Engine
- [OBSERVED] 171533; S 6.5–12.5s. Title, non-destructive status, refresh, left scenario builder with name, 5 archetypes, marketing/price/lead time/safety stock sliders, advanced configuration disclosure and run/reset; right initial “No Simulation Executed Yet” state, then completion badge and four impact metrics, baseline vs simulated confidence chart, prescriptive recommendations, assumptions, SHAP explanation empty/insufficient contributions, scenario history. [INFERRED] 40/60 split, 12–16px cards. Selected blue, critical risk red, completed green; success toast at 10–12.5s. Failure Not visible.

### Page: Anomaly Intelligence
- [OBSERVED] 171542; S 14–17.5s. Title/refresh; severity and reliability metrics in 2×4 grid; detection control center/disclosure; severity donut, type bars, trend and resolution status; filter/search table, pagination, inspect link, event timeline. Severity red/amber/blue and green resolution. [INFERRED] 2-column chart rows, table 40–44px rows. Hover visible; scanner configuration destination/details Not visible. Empty/error Not visible.

### Page: Inventory Optimization
- [OBSERVED] 171556; S 19–25s. Four metrics and filter/export; informational disclaimer with details, horizontal health scores and show/hide control, inventory table with product/category/stock/safety/reorder/lead time/status and health bars, search. S 20s collapsed chart, S 22.5s expanded, S 25s rows. Green health bars, red/amber chips, blue primary. [INFERRED] four-column metric row, full-width chart/table, 40–48px table rows. All 50 items action shown; actual expansion to all items Not visible. Empty/error Not visible.

### Page: Product Analytics
- [OBSERVED] 171604; S 27.5s. Search/category filter, four KPI tiles, product rank list with rank badge and amount/category, risk classification with three progress bars, top-product volume trends. Green revenue, red risk, blue/green/amber lines. [INFERRED] rank/risk 65/35 grid, lower full-width chart. N/A values visible, product detail view Not visible.

### Page: Category Analytics
- [OBSERVED] 171613; S 30–32.5s. Four KPIs, multicolor demand donut, top 3 volume leaders and revenue/volume bars, stacked seasonal category chart, category summary/SKU cards; hover tooltip visible (32.5s). [INFERRED] top 2-column, chart full-width, category cards 3–4 columns. Ordered category colors inferred: blue, green, amber, violet, cyan, magenta, darker violet, teal. No comparison data N/A shown; error Not visible.

### Page: Reports & Exports
- [OBSERVED] 171625; S 35–37.5s. Export engine status, four KPI tiles, generate report area with 2×2 templates (Demand Forecast, Inventory Health, Sales Analytics, Category Performance), each has CSV/Excel/PDF actions. Amber attention rail, blue/green format icons. [INFERRED] 2-column template grid, 16–20px padding. History may be below viewport; detailed rows/download success/error Not visible.

### Page: Alert Center
- [OBSERVED] 171638; S 39–41.5s. Header active alert summary, Scan Inventory/filter, four KPIs, registry/search, repeated full-width alert cards with colored severity rail, product ID, severity/forecast miss/status chips, timestamp, Details, Acknowledge/Resolve/Dismiss. Skeleton at 39s, records at 40s. Red critical, amber acknowledgment, green resolve, neutral dismiss. [INFERRED] cards 90–120px high, 12px radius; action hierarchy left-to-right. Details/resolve result/error Not visible.

### Page: User Management
- [OBSERVED] 171647; S 42.5–45s. Title/Add User, four metrics, role segmented filter (All Roles/Admin/Analyst/Viewer), search, table with identity/avatar, role, enabled state, last login, created, action column. Skeleton then one row. [INFERRED] 4-column cards; 44–48px table rows. Modal, permission editing, error Not visible.

### Page: Upload Sales Data
- [OBSERVED] 171659; S 46.5–50s. Title, service-ready badge, six-step ETL strip (Upload/Validate/Map Data/ETL/ML/Done), full-width dashed upload zone with file constraints, recent ingestion logs table, completed badges. Hover/focus outline visible. [INFERRED] dropzone 180–240px, radius 12px, dashed 1–2px blue line. Actual upload/validation error/mapping modal Not visible.

### Page: ML Pipeline
- [OBSERVED] 171710; S 51–52.5s. Title, Retrain Model/Run Pipeline actions, four accuracy/error/date KPIs, convergence chart (two series), global feature importance horizontal bars. Chart points then joined curves during loading/reveal. [INFERRED] 2-column charts, 16px gap, 12px radius. Amber/blue series; no training execution or registry detail visible.

### Page: Settings & Preferences
- [OBSERVED] 171720; S 54–55s. Title, all saved/save controls, Appearance card with Light/Dark/System and sidebar collapse; Notifications toggles; Data & Privacy retention and backup; ML Configuration auto-retrain and confidence level; reset/save footer. [INFERRED] stacked full-width sections, 16–20px padding, 44px row target. Blue enabled, gray disabled, green saved. Actual save/reset outcome Not visible.

### Overlay: AI Supply Chain Analyst / Copilot
- [OBSERVED] S 57.5–64.5s. Right-side drawer over blurred/dim app, header and close, branded icon and introductory message, spinner, bottom prompt field with blue outline/send icon. Spinner persists through final frame; no actual answer/error shown. [INFERRED] 380–440px or ~31% viewport, dark #111113, border 1px #28282C, padding 16–24px. Suggested timeout/retry and keyboard focus trap, not observed.

### Global states
- [OBSERVED] Sidebar has main menu + administration, sign out at bottom, selected item blue tinted; global header search, Copilot, theme, notifications, Live badge, account. Application scroll main area with shell remaining visible. Theme variants present but actual collapsed sidebar and responsive behavior Not visible. Search results, notification dropdown, account menu, filter details, report completion, generic modal and error state Not visible.

## 3. Color System
| Role | Name | Hex | Where used |
|---|---|---|---|
| Primary | cobalt | #2454D6 [OBSERVED] | app CTA/charts |
| Selected bg | blue tint | #EAF0FF [OBSERVED] | sidebar |
| Selected ink | blue deep | #17398A [INFERRED] | active label |
| Auth primary | royal blue | #1E3FC8 [OBSERVED] | auth CTA |
| Brand accent | amber | #F59E0B [OBSERVED] | auth/landing edge |
| Page | cool gray | #F3F4F6 [OBSERVED] | app canvas |
| Card/sidebar/header | white | #FFFFFF [OBSERVED] | app |
| Auth page | off white | #FAFAF9 [OBSERVED] | auth right |
| Inset | pale gray | #F3F3F4 [OBSERVED] | controls |
| Heading | ink | #181B22 [OBSERVED] | app |
| Body/muted/disabled | slate | #525866 / #717784 / #A0A5AE [INFERRED] | UI hierarchy |
| Border | pale gray | #E8E9EA [OBSERVED] | outlines |
| Success bg | mint | #DCFCE7 [OBSERVED] | live badge |
| Success | green | #15803D [INFERRED] | health/resolve |
| Warning/error/info | amber/crimson/blue | #A15C00 / #BE123C / #2454D6 [first two INFERRED; blue OBSERVED] | severity |
| Dark page/card | near black | #0A0A0A / #111113 [OBSERVED auth, approximately sampled S 0] | dark theme |
| Dark border/text/muted | slate | #27272A / #F4F4F5 / #A1A1AA [INFERRED] | dark mode |
| Dark primary | sky cobalt | #3B82F6 [INFERRED] | dark CTA |
| Modal | Not visible | Not visible | app modal not shown; drawer dark |
| Chart ordered | actual/predicted/band | #181B22 / #2454D6 / #2454D620 [first two OBSERVED; band INFERRED] | forecast; dark actual white |
| Category sequence | categorical | #2454D6, #059669, #D97706, #7C3AED, #0891B2, #DB2777, #6366F1, #0D9488 [INFERRED] | donut/stacked bar |
| Gradient | curved divider | #D8B4FE → #A5B4FC [INFERRED] | landing final divider; exact stops/direction Not visible |

## 4. Typography
[OBSERVED] Bold sans-serif, heavier marketing headlines, compact data typography, uppercase group labels; tabular-looking metrics. Exact font family, weight, spacing Not visible. [INFERRED] Inter, system-ui, sans-serif; mono ui-monospace for identifiers only; all table values inferred CSS targets.
| Element | Size | Weight | Line height | Tracking | Color |
|---|---|---|---|---|---|
| H1 marketing | 72px | 750 | 1.02 | -0.05em | #181B22 / white |
| H2 marketing | 48px | 700 | 1.1 | -0.04em | same |
| H1 app | 26px | 650 | 1.25 | -0.025em | #181B22 |
| H3 | 20px | 650 | 1.3 | -0.015em | #181B22 |
| H4/card | 15px | 600 | 1.4 | 0 | #181B22 |
| Body | 14px | 400 | 1.5 | 0 | #525866 |
| Small | 13px | 500 | 1.45 | 0 | #525866 |
| Caption | 11px | 500 | 1.4 | .025em | #717784 |
| Button/nav | 13px | 600 | 1.3 | 0 | by state |
| Table | 12px | 400 | 1.45 | 0 | #181B22 |
| Stat | 28px | 700 | 1.2 | -.025em | #181B22 |

## 5. Spacing & Layout
- [OBSERVED] Full-height sidebar about 17% of desktop screenshot, fixed-looking topbar, 4-column KPIs, 2-column charts, full-width tables. Auth split ~55/45. Marketing nav floats centered. Mobile/tablet Not visible.
- [INFERRED] space scale 4/8/12/16/20/24/32/40/48/64/80/96px; sidebar 240–256px expanded, compact 72px recommended; topbar 64px; app page pad 24–32px, card pad 16–20px, grid gap 16–20px; marketing container 1280px, app fluid; 640/768/1024/1280 breakpoints proposed. No verified CSS width or breakpoint.

## 6. Buttons
Visible styles [OBSERVED], exact CSS sizes and hover/focus targets [INFERRED]. App controls 36–40px height, 12–16px horizontal pad, text 13px/600, 16px icon, 8px gap. Auth 44px pill CTA.
| Type | Fill/text/border | Radius | States |
|---|---|---|---|
| Primary | #2454D6 / white | 8px app, pill auth | hover #1D44B3 inferred; active darker inferred |
| Secondary | white / #181B22 / #E8E9EA | 8px | neutral hover #F3F4F6 inferred |
| Ghost | transparent / #525866 | 6px | selected nav #EAF0FF observed |
| Icon | neutral surface / slate | 8px | 36–40px square, tooltips observed on charts, icon hover Not visible |
| Danger | pale crimson / #BE123C | 8px | critical/dismiss labels visible; dedicated filled danger Not visible |
| Disabled | gray / muted | inherited | disabled save visual observed; actual disabled semantics Not visible |
[OBSERVED] leading icons on app actions, trailing arrow on auth/marketing; input blue focus at A 7.5. [INFERRED] focus-visible 2px #2454D6 + 2px offset; dark theme focus light blue. Loading button behavior Not visible.

## 7. Other Components
All numeric CSS values [INFERRED]. Visible styles [OBSERVED]. Default cards white/dark #111113, 1px subtle border, 12px radius, 16–20px pad; 13–14px body. Exact hover/focus/animation Not visible unless mentioned.
| Component | Style/behavior |
|---|---|
| KPI cards | label, value, qualifier, tinted icon tile; optional amber/red rail; 4 columns |
| Inputs | neutral fill/1px border, 8px radius, 40px, labeled, icons/reveal; auth focus visible |
| Selects | compact neutral control/chevron; filter details Not visible |
| Tables | quiet header, row dividers, 40–48px rows, numeric alignment, chips/search/filter; skeleton rows |
| Tabs | black active auth, blue-tinted nav, neutral segmented filters; 8px/pill radius |
| Badges | compact tinted fill, 11px/600, semantic text/icon; Live, critical, completed, role |
| Modals | Not visible; drawer observed separately |
| Dropdowns | Details/filter controls visible; open app menus Not visible |
| Toasts | simulation completion top-right, green icon, white/dark panel; 12px radius inferred |
| Tooltips | category chart hover panel, compact dark/white contrast; S 30–32.5 |
| Charts | line/area, confidence band, bars/donut/stacked, legends/axes; blue actual/future contrast, green health, status colors |
| Navbar | sticky floating pill marketing; app header search/Copilot/theme/notification/live/account |
| Sidebar | grouped menu, outline icons, blue selected, sign out pinned; collapse control visible |
| Footer | auth copyright; landing footer Not visible |
| Loader/skeleton | branded startup mark L 0; table skeleton S 39/42.5; generic Copilot spinner S 57.5–64.5 |
| Sliders | scenario and timing; track, blue thumb, labels/value; calculations update in landing |
| Drawer | right-side dark panel, blurred backdrop, anchored prompt field, close; loading state |

## 8. Radius, Shadows, Borders & Effects
- [OBSERVED] restrained app panels, 1px-looking boundaries, mild corner rounding, amber offset line/shadow on marketing/auth decision cards, black/white sections, curved violet/blue divider and background grid; blurred Copilot backdrop.
- [INFERRED] radius 6/8/12/16/24/999px; border 1px #E8E9EA; app shadow `0 1px 2px rgb(24 27 34 / .04)`; floating nav `0 6px 20px rgb(24 27 34 / .08)`; overlay `0 16px 48px rgb(0 0 0 / .20)`; brand edge `3px 3px 0 #F59E0B`; blur 6px. Exact CSS values Not visible.

## 9. Icons & Imagery
[OBSERVED] Outline icons, tinted small icon tiles, node-style Titan logo, initial avatars, data-first product diagrams instead of stock photography. [INFERRED] Lucide-like 1.5–2px stroke, 16–20px common, 24px feature, 32–36px avatar. Exact library/assets Not visible.

## 10. Motion & Interaction
[OBSERVED] L 0 brand loader, 5–6 hero state text reveal, 12.5–15 use-case changes, 16–20 comparison handle, 21.5–25 intelligence stage cycling/pause, 27.5–32.5 calculation controls, 43.5 section overlap; A 0–2.5 connected decision reveal, 5–8 registration and focus; S 6.5–12.5 simulation results/toast, 20–22.5 chart collapse/expand, 30–32.5 tooltip, 39–45 skeleton→content, 51–52.5 convergence reveal, 57.5–64.5 drawer/spinner. Timing/easing source Not visible. [INFERRED] 120ms hover, 160ms control, 200ms overlay, 300–450ms chart reveal, 500ms hero max; ease-out cubic-bezier(.2,.8,.2,1). Prefer stable layout, pause auto-cycle, reduced motion. Avoid animating large data tables.

## 11. UX Patterns
[OBSERVED] Page heading and KPIs → chart → records/actions, modular nav, human review emphasized, explicit non-destructive simulation, filter/export, status labels and empty scenario state. Skeletons, toast and live status visible. [INFERRED] distinguish data freshness and true connection, define KPI calculations, reconcile mismatched count scopes, show retry/empty/error, persist filter preferences, reset route scroll and reserve chart dimensions. Actual live network and server behavior Not visible.

## 12. Accessibility & Quality Check
- [OBSERVED] #2454D6 with white contrast ~6.34:1; auth #1E3FC8 with white ~8.08:1. Small labels/axis text and dark neutral text require validation. [INFERRED] ≥4.5:1 normal text, ≥3:1 non-text and large text, 12px min axis labels, 14px default body, 44px touch target, visible focus and non-color status.
- [OBSERVED] L 43.5 curved divider overlaps headline; blank transition at 42.5/45. [INFERRED] isolate decorative overflow, remove overlap, reserve section height and test scroll at 375/768/1440.
- [OBSERVED] Copilot still loading at recording end. [INFERRED] error/timeout retry, readable loading progress and accessible drawer focus management. Do not assert permanent failure.
- [OBSERVED] Inventory screenshot says 100% health and 50 reorder-needed; scope may differ. [INFERRED] define health/reorder metrics, label SKU scope and time range, avoid ambiguity; data correctness Not visible.
- [OBSERVED] Numerous KPI cards and repetitive alerts. [INFERRED] prioritize exceptions, use progressive disclosure and grouped alerts; preserve actionable context. Keyboard, screen reader, touch, responsive behavior, actual CSS Not visible.

## 13. Suggested CSS Variables / Tailwind Tokens
[INFERRED] mapping of sampled colors to CSS; Tailwind not verified. Adapt to repo conventions/version.
```css
:root {
  --color-primary:#2454D6; --color-brand:#2454D6; --color-accent:#F59E0B;
  --color-page:#F3F4F6; --color-surface:#FFFFFF; --color-inset:#F3F3F4;
  --color-text:#181B22; --color-muted:#525866; --color-border:#E8E9EA;
  --color-selected:#EAF0FF; --color-selected-text:#17398A;
  --color-success:#15803D; --color-warning:#A15C00; --color-error:#BE123C;
  --color-info:#2454D6; --font-sans:Inter,system-ui,sans-serif;
  --space-1:4px; --space-2:8px; --space-3:12px; --space-4:16px;
  --space-5:20px; --space-6:24px; --space-8:32px; --space-12:48px;
  --radius-sm:8px; --radius-md:12px; --radius-lg:16px; --radius-xl:24px;
  --shadow-card:0 1px 2px rgb(24 27 34 / .04);
  --shadow-overlay:0 16px 48px rgb(0 0 0 / .20);
  --shadow-brand:3px 3px 0 #F59E0B;
}
[data-theme='dark'] {
  --color-primary:#3B82F6; --color-page:#0A0A0A; --color-surface:#111113;
  --color-inset:#18181B; --color-text:#F4F4F5; --color-muted:#A1A1AA;
  --color-border:#27272A; --color-selected:#1E2F4D; --color-selected-text:#BFDBFE;
}
```
```js
export default {theme:{extend:{colors:{primary:'var(--color-primary)',accent:'var(--color-accent)',page:'var(--color-page)',surface:'var(--color-surface)',ink:'var(--color-text)',muted:'var(--color-muted)',line:'var(--color-border)'},fontFamily:{sans:['Inter','system-ui','sans-serif']},borderRadius:{panel:'12px',control:'8px'},boxShadow:{panel:'var(--shadow-card)',overlay:'var(--shadow-overlay)',brand:'var(--shadow-brand)'}}}};
```
