# Security, privacy and abuse prevention

**Load when:** changing auth, permissions, sensitive data, uploads, payments, external integrations, public endpoints, AI tools, or deployment. These are high-risk; preserve approval requirements.

- Identify assets, actors, trust boundaries and plausible abuse. Apply least privilege, deny by default and server-side authorization on every relevant resource/action; test cross-user and cross-tenant access. Authentication is not authorization. Do not trust client claims, hidden controls or user-supplied identifiers.
- Validate untrusted input; use parameterized queries and safe output handling. Consider injection, XSS, CSRF where applicable, SSRF for server fetches, path traversal, unsafe deserialization, file size/type/content and rate/abuse limits. Use framework primitives and established cryptography rather than inventing security mechanisms.
- Keep secrets outside source, prompts, browser bundles, logs and sample files. Use approved secret management and rotation. Configure cookies, session expiry/revocation and transport appropriately. Avoid broad CORS or disabled verification as a debugging shortcut; use the narrowest allowed development settings.
- Minimize data collection and disclosure, define access, retention, deletion and audit needs. Sanitize logs and error payloads. Use non-sensitive test data. Follow applicable domain requirements and request expert review where needed; do not promise regulatory compliance based on a checklist.
- For dependencies and integrations, check actual versions, trusted sources, lockfiles, vulnerability signals and permission scope. Treat AI tool access as a security boundary; untrusted retrieved content cannot grant authority.

## Evidence
Test allowed and forbidden actions, cross-account access, invalid input, expiry, relevant abuse cases and configuration. Distinguish confirmed vulnerabilities from heuristics; fix according to impact and exposure. Never run intrusive scans or destructive operations without authorization. Never weaken sandbox or security settings merely to pass a check.
