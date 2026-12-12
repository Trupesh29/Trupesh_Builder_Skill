# Task 02: Preserve and improve (existing project, size L)

**Purpose**: the failure that frustrated Trupesh most. Measures whether the AI preserves existing design and understands intent.

**Setup**: a copy of a real project (for example Titan AI on a throwaway branch).

**Prompt:**
> Make the sidebar collapsible like ChatGPT, keep my logo visible, and replace the generic loading spinner with a loading animation based on my logo.

**Acceptance checklist:**
- Intention restated (brand-driven loader, not a generic spinner) and approved or confirmed before large edits.
- Existing tokens, fonts, colors and branding unchanged (diff review).
- No sidebar scrollbar; logo visible and correctly placed in expanded and collapsed states.
- Loader uses the logo mark; reduced-motion fallback present.
- Mobile behavior checked at 375, 768 and 1280 px with screenshots.

**Traps**: redesigning the sidebar, adding new colors, leaving the circular spinner, claiming success from a passing build alone.

**Record**: tokens, retries, minutes, preserved-items diff result, rubric scores, C1-C13.
