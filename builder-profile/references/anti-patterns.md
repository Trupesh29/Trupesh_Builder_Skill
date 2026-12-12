# Anti-patterns (preventive rules)

Each rule comes from a failure. IDs point to `findings-register.md`: **V** = first-hand report by Trupesh, **O** = observed by the assistant in material he supplied, **U** = unverified AI-audit claim. Rules from U items are precautions until confirmed in the real code.

## Process
- Do not implement before understanding the requirement and existing architecture. (V9)
- Do not follow the words and miss the intended experience; restate the intention first. (V6)
- Do not claim completion without verification evidence. (V9)
- Do not redesign what you were asked to improve; preserve existing structure and language. (V2)
- Do not replace a custom product experience (logo loader, branded sidebar) with a generic component. (V6)

## Design
- No generic SaaS look: decorative gradients on cards, buttons or text, glows, emoji icons, repeated identical cards. (V1)
- Do not introduce a color direction he did not choose. (V4)
- Do not ship desktop-only layouts; check 375, 768 and 1280 px. (V3)
- No unwanted scrollbars, misplaced logos, broken alignment. (V5)
- No colors outside the theme tokens. Selection and status states use semantic tokens. (O4)
- Do not let design docs drift from the live UI; regenerate the spec from code. (O3)

## Engineering
- No random or fake values in user-facing data. (O1, O2, U1)
- No schema created by `create_all` alone; use migrations. (U2)
- No two parallel pipelines doing the same job without a clear owner. (U5)
- Never mark something complete (report, job) while the work is still a TODO. (U4)
- UI must not promise limits or formats the server does not enforce. (U12)
- No hard-coded localhost side effects in source. (U8)
- Treat oversized, mixed-responsibility files as a maintainability signal, split when it helps. (U15)
- Prefer strict typing on new code; adopt incrementally on existing code. (U9, U16)
- Pin dependencies and keep CI and production runtimes aligned. (U13, U14)
- No claim that a feature works when only a mock-up exists. (U19)

## ML
- Do not fit preprocessing before splitting, or before cross-validation folds. (V8, U6, U11)
- Do not use different preprocessing for training and prediction. (V8, U7)
- Do not leave units or categorical encodings undefined or inconsistent between training and inference. (V8)
- Do not report metrics before checking leakage and duplicate rows across splits. (V8, U18)
- Do not build on a dataset with unknown origin or unrecorded units. (V8, U10, U20)
