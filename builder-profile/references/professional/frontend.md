# Frontend engineering

**Load when:** implementing interactive UI, component systems, application state, forms or client/server integration.

- Inspect routing, component conventions, existing tokens, accessibility primitives and state libraries. Preserve branding and working behavior. Use the existing architecture unless approved otherwise.
- Separate server state, local interaction state, URL/shareable state and derived values. Avoid duplicated state that can drift. Define loading, stale, error, empty and permission states for remote data. Cancel or ignore obsolete requests; invalidate affected queries after writes. Use optimistic updates only with a reliable rollback and server reconciliation.
- Prefer meaningful reusable components, typed props and boundaries. Avoid monolithic compressed files, excessive wrapper components, premature global stores or duplicative CSS. Use semantic tokens and responsive rules; use stable identifiers for lists. Do not rely on visual hiding as an authorization boundary.
- Validate forms in the UI for feedback and on the server for enforcement. Preserve form inputs on recoverable failure; prevent accidental duplicate submission. Show actionable error messages. Handle stale data and conflicting edits when the domain requires them.
- Build a thin route/component connected to actual data before expanding. Mock only explicitly labeled demo/test paths; never replace production metrics with randomness. Verify errors, edge cases, navigation and data updates.

## Evidence
Run the relevant typecheck, lint and production build; add focused behavior tests when behavior changes. Test real interaction and responsive layout in a permitted browser for user-facing changes. Source checks establish only source-level facts. Where browser access is unavailable, preserve evidence and report the gap; never fabricate screenshots or claim visual acceptance. For a small local edit, target only affected checks.
