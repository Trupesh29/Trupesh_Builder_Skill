# Design Principles

Craft rules that hold across all of Trupesh's projects. Palette and fonts live in `themes.md`; project choices live in `project-decisions.md`. Existing projects keep their design language.

## Three modes
- **Showcase** (landing, auth): story-led, cinematic, interactive mini-demos. Intro and closing mirror each other.
- **Work** (dashboards, tools): flat, calm, dense, tabular numbers. No hover lift on cards that are not clickable.
- **Conversation** (prompt-first builder screens): one large rounded composer, personalized greeting, suggestion chips, collapsed step cards, side pane for files and preview.

## Invariants
- One accent color. Status colors keep fixed meaning: green healthy, amber attention, red risk.
- **Selection** uses the theme's semantic tokens (`--selected-bg`, `--selected-fg`, `--selected-border`), never a hard-coded black.
- Use soft rounded cards with thin borders and pills where appropriate, not as a universal wrapper.
- Products explain before acting (expected impact), allow undo (history), and show lineage (how a result was made).
- Multi-stage flows have a step tracker.
- Code and diffs sit in dark panels in every theme. Paths truncate in the middle.
- Numbers use tabular figures. Provide a usable mobile representation of tables (stacked records or scoped scrolling for true two-dimensional data).
- Every data view has loading, empty, error, success and disabled states.
- Gradient only as one soft atmospheric background layer behind a hero or prompt. Never on cards, buttons or text.
- Italic serif accent words: showcase mode only.
- Every element must have a purpose. Remove filler cards and decoration.

## Responsive
Design and check at 375, 768 and 1280 px. No horizontal page scroll, no clipped controls, touch targets of at least 44 px. Do not scale a desktop layout down; restructure it.

## Motion
- Easing: `cubic-bezier(0.22, 1, 0.36, 1)` default, `cubic-bezier(0.16, 1, 0.3, 1)` for entrances.
- Durations: instant 100-120 ms, fast 180-200, base 280-320, slow 450-600, draw 800-900.
- Motion gives feedback, shows hierarchy, or eases a transition. Nothing random.
- Hover effects only for real pointers. Always provide a reduced-motion fallback. Pause when the tab is hidden.
- Landing pages: CSS, IntersectionObserver and one shared scroll loop. Apps may use Framer Motion.
- Heavy 3D needs a static fallback and a performance tier that degrades on slow devices.
- Toolkit: Motion, GSAP, three.js, React Three Fiber. Inspiration: Efferd, 21st.dev, React Bits, Motionsites. Design knowledge default: UI UX Pro Max.

## Showcase pattern (Titan AI landing as reference)
Problem/solution toggle in the hero, alternating light and dark sections, real interactive demos, honest "illustrative" labels, concrete example data, a header that adapts to the section beneath it, and an auth page with a story panel plus form.

## Brand motion kit (opt-in)
Logo-driven set: intro (mark assembles and travels into the header while a curtain reveals the page), loading (also before the framework loads), refreshing (gentle pulse), idle beat on auth. Skip on small screens or when asked, respect reduced motion, pause when hidden.

## Improve, do not redesign
Inspect, name the existing language, list problems with reasons, propose, then change. Keep structure and branding unless approved.

## Purpose and personal routing
For substantive UI work, select the relevant personal playbooks via [personal-preferences.md](personal-preferences.md). Check the primary user journey, information density, repeated content, chart usefulness, contrast, keyboard/focus and essential content at every breakpoint. Use cards/pills only where useful, not automatically. Stacked records or scoped accessible table scroll may be appropriate based on data. Preserve brand and approved visual language. A rendered review, not a source-only check, supports visual claims.
