# Personal design system starting values
**Load when:** choosing or implementing theme, typography, layout, tokens or shared components. The frontend DNA provides sampled raster anchors and inferred CSS proposals; these are starting values, not verified source CSS. Existing tokens and current design direction take precedence. Never impose a new palette on a working product without approval. The compact themes.md lists older starting packs; use existing project values first. For a new warm/cool design, prefer this newer frontend-DNA palette; map primary to the project’s action/accent token, and keep its naming convention. Do not create two competing token sets.

| Semantic role | Cool light | Warm light | Cool dark | Warm dark |
|---|---|---|---|---|
| page | #F3F4F6 | #F5F3EF | #0A0A0A | #20201E |
| surface | #FFFFFF | #F7F6F2 | #111113 | #2A2A28 |
| inset | #F3F3F4 | #ECE8DF | #18181B | #232321 |
| text | #181B22 | #25221E | #F4F4F5 | #F7F6F2 |
| muted | #525866 | #625C54 | #A1A1AA | #B6B0A7 |
| border | #E8E9EA | #DBD6CB | #27272A | #403D38 |
| primary | #2454D6 | #A24625 | #3B82F6 | #F29978 |
| primary hover | #1D44B3 | #84371C | #60A5FA | #FDB393 |
| selected-bg | #EAF0FF | #F3E2D9 | #1E2F4D | #492E25 |
| selected-fg | #17398A | #84371C | #BFDBFE | #FFD2C3 |

Light primary foreground white, dark primary foreground dark ink. Success/warning/danger/info use semantic green/amber/red/blue; recommended light #15803D/#A15C00/#BE123C/#2454D6, dark #4ADE80/#FBBF24/#FB7185/#60A5FA. Titan amber #F59E0B for deliberate emphasis, DataVision coral #D9663F for charts/large accent (small white text contrast insufficient on coral; use darker CTA). Validate actual pairs and states. Use selection border token too. Define theme-aware CSS variables once and use them across components and charts; avoid raw literals scattered through mixed CSS.

Typography proposed: Inter/system sans, tabular numerals, mono for IDs/code. Marketing display clamp(40px,5vw,72px) with tight tracking and 1.02 line-height; section 32–48; app title 26; card heading 16; metrics 28; body 14–16; controls 13–14; table/axis 12–14. Use accessible readable text; avoid 9–11px essential metadata. Serif italic accent only showcase, optional. Spacing 4/8/12/16/20/24/32/40/48/64/80/96. Radius 6/8/12/16/24/pill; thin borders, quiet shadows, no universal floating cards.

Layout suggested: shell 248px sidebar/72px rail, header 64px, desktop 24px/mobile 16px content padding, 16px grid gap, 16–20px card padding. Adjust based on content and avoid large sidebar for tiny nav. Work mode can use flat sections/table with fewer cards. Auth 52/48 or 55/45, 420–480px form. Landing max-width 1200–1280. At <640 stack; tablet rail and 2 columns where appropriate; desktop content-driven. Test 375/390/768/1024/1280/1440 and zoom for major design work, at least 375/768/1280 for routine UI acceptance.

Controls: 40px desktop/44px touch preferred, visible focus, labels and errors; 16–20px outline icon, 8px gap. Cards 12px radius default, tables ~44px row, clear header and dividers; drawer 400–440px desktop/full mobile, focus trap/return in modal. One dominant CTA per region. Semantic statuses text+icon. Skeleton matches final geometry. Motion recommended 120ms hover, 160–200ms control/overlay, 300–450ms chart, bounded longer brand sequence when approved; prefer existing motion tokens. Do not override established timings gratuitously.
