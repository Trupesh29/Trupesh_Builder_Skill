# FRONTEND TASTE PROFILE — Copy into any AI

Derived from two visual project audits (DataVision, TITAN AI). Colors sampled from screenshots are observed anchors; all exact future dimensions, durations, font choices and stack are inferred recommendations, not verified existing CSS.

## Design philosophy
- Product-led, function-first UI with strong visual craft; the product's workflow is the design.
- Use calm workspaces, bold marketing typography, real charts and meaningful product demonstrations.
- Light-first neutral surfaces; dark theme parity. Choose one accent per product, not a fixed universal brand color.
- Prefer clear module navigation or a stage tracker depending on workflow; prioritize decisions over decoration.
- Data should be understandable, traceable and actionable, with units, context and honest uncertainty.
- Use restrained motion to reveal transformation, progress and feedback; don't interrupt the user.
- Prefer reusable semantic components and measurable spacing, accessibility and responsive rules.

## Exact recommended tokens
Cool enterprise: page #F3F4F6, surface #FFFFFF, inset #F3F3F4, text #181B22, muted #525866, border #E8E9EA, primary #2454D6, hover #1D44B3, selected #EAF0FF, selected text #17398A, accent #F59E0B.
Warm editorial: page #F5F3EF, surface #F7F6F2, inset #ECE8DF, text #25221E, muted #625C54, border #DBD6CB, primary #A24625, hover #84371C, selected #F3E2D9, selected text #84371C, visual accent #D9663F.
Cool dark: page #0A0A0A, surface #111113, inset #18181B, text #F4F4F5, muted #A1A1AA, border #27272A, primary #3B82F6, selected #1E2F4D, selected text #BFDBFE.
Warm dark: page #20201E, surface #2A2A28, inset #232321, text #F7F6F2, muted #B6B0A7, border #403D38, primary #F29978, selected #492E25, selected text #FFD2C3.
Primary foreground white in light mode, dark ink in dark mode. Status light: success #15803D, warning #A15C00, error #BE123C, info #2454D6; dark: #4ADE80, #FBBF24, #FB7185, #60A5FA. Test actual contrast.
Typography: Inter/system-ui/sans-serif (inferred); display clamp(40px,5vw,72px)/1.02/750/-0.05em; marketing section clamp(32px,3.6vw,48px)/1.1/700/-0.04em; app title 26/1.25/650; h3 20/1.3/650; card title 16/1.4/600; metric 28/1.2/700; body 14/1.5/400; nav/button 13/1.45/600; tables/axes 12/1.45/400; caption 11/1.4/500. Use tabular numerals. Optional Georgia italic for one editorial accent.
Spacing px: 4,8,12,16,20,24,32,40,48,64,80,96. Radius px: 6,8,12,16,24,999. Border 1px semantic border. Shadow card 0 1px 2px rgb(24 27 34 / .04); floating 0 6px 20px rgb(24 27 34 / .08); overlay 0 16px 48px rgb(0 0 0 / .18). Optional Titan marketing edge 3px 3px 0 #F59E0B. No heavy global shadows.

## Layout
- App: 248px sidebar (72px compact), 64px header, 24px desktop /16px mobile padding, 16px grid gap, 16–20px card padding. 4 KPI columns, 2 chart columns, 1 detail column; adapt to content. Title/action → summary → analysis → records.
- Landing: centered 1200–1280px max, 80–96px section gaps, editorial hero with product demonstration, real use cases, proof/FAQ and CTA. Marketing may be expressive; application remains restrained.
- Auth: 52/48 or 55/45 split, 420–480px max form, mobile prioritizes form. Left showcase explains core product using diagrams, not stock imagery.
- Responsive: <640 single column; 640–767 2 when possible; 768–1023 compact rail; ≥1024 expanded shell. Test 375,390,768,1024,1440 and 200% zoom. Never force page-wide horizontal scrolling.

## Components
Buttons: 40px desktop/44px touch, 8px radius, 16px horizontal padding, 13px/600, 16px icon, 8px gap; one main action, secondary neutral, ghost minimal, danger explicit. Pill auth/marketing only where useful. 2px visible focus ring + 2px offset. Cards: 12px radius, 1px border, quiet shadow; KPI label/value/units/qualifier. Inputs: 40–44px, visible labels, helper/error, 8px radius. Tables: 44px row, 12–14px text, subtle dividers, numeric alignment, status text, filter/search/sort/pagination, local overflow. Charts: 12px ticks, units, legends, tooltips, actual neutral / forecast dashed primary / 12–18% band, distinct status colors, accessible data alternative. Drawer 400–440px/full width mobile, modal focus trap, toast confirms action; skeleton matches final content, explicit empty/error/retry. Outline icons 16/20/24px, stroke 1.75–2px.

## Motion
120ms hover; 160ms control; 200ms overlay; 300–450ms chart; hero ≤500ms. Ease-out cubic-bezier(.2,.8,.2,1). Use transform/opacity, reserve layout, respect reduced motion. Pause automated demos, avoid scroll-jacking and heavy parallax. Distinguish brand startup loading from data fetching; never leave a spinner without recovery.

## Tech stack (inferred, not source-verified)
React + TypeScript, CSS variables plus existing CSS/Tailwind convention, accessible primitives, Lucide-like icons, Recharts/ECharts or equivalent, routing and server-state caching. Prefer existing repository conventions. Avoid unnecessary dependencies or stack rewrites.

## DO
Use one accent pack; real product visuals; evidence and next action; accessible semantic tokens and states; shared components; plan first and audit screenshots after changes; preserve approved layouts.

## DON'T
Generic AI purple gradients, gratuitous glass, heavy shadows, decorative KPI clutter, fake metrics, tiny chart labels, redundant tabs, uncontrolled animation, permanent spinners, unnecessary redesign or claims of unverified functionality.

## Ready-to-use instruction
When building a frontend for me, follow this taste profile. First understand the users, workflow, product type and primary decision. Present a design plan with hierarchy, accent pack, component structure and responsive states before implementation. Preserve existing approved patterns. Apply the semantic tokens and measurable component rules. Make the product itself the visual, keep the workspace calm, and use motion only to clarify meaningful transitions. Include accessible loading, empty, error, success and keyboard states; validate light and dark themes, chart labels and mobile layout. Verify real functionality, production build and screenshots at 375/768/1024/1440px. Report changes, evidence, deviations and unresolved issues. Do not redesign unrelated pages without approval.
