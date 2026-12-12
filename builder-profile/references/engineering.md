# Engineering

**Requirements** apply to every project. **Defaults** apply to new projects only. An existing project keeps its stack; changing it is an L task needing approval.

## Requirements
- One documented command sets up and starts the project from a clean machine, and it was actually run.
- Schema changes use migrations (upgrade and downgrade tested in CI).
- No fake, random or hard-coded values in analytics. Demo data is labeled and isolated.
- Layering: routers call services, services call repositories, models and schemas stay separate.
- Consistent error envelope with request IDs; structured logging; config from environment; production config rejects insecure settings.
- Tests cover critical paths: auth, permissions, uploads, the main user flow, and ML correctness. Add Playwright journeys for key screens.
- Pin dependencies and use a lock file. CI and production use the same runtime versions.
- Jobs and reports report real status; never "complete" before the work finishes.
- UI claims (limits, formats, permissions) match server enforcement; derive both from one config where possible.
- Long files and mixed responsibilities are a **maintainability signal**: split when it helps testing or reading, not to hit a number. Guideline: look again above about 500 lines or 25 top-level definitions.

## Defaults for new projects
- Frontend: React 19, TypeScript strict, Vite, React Router 7, TanStack Query 5, Zustand 5, Tailwind 4, Radix, Recharts, Lucide, react-hook-form with zod, Framer Motion in apps and CSS-only on landing pages.
- Backend: FastAPI, SQLAlchemy 2, Pydantic 2, Alembic, PostgreSQL 16, Redis, Celery, Python 3.12.
- Delivery: Docker Compose with Nginx, GitHub Actions, pytest, Vitest, Playwright, Node 22. Confirm versions per D7.
- Optional modules: tenant-aware auth dependencies, task status with Redis pub/sub bridged to WebSockets, storage adapter (local and S3-compatible), Prometheus metrics.

## Starter layout
```
backend/   app/{routers,services,repositories,models,schemas,tasks,core}, tests
frontend/  src/{app,pages,components,services,stores,hooks,styles,types}, e2e
database/  migrations, seeds
ml/        pipelines (only if needed)
docs/      api contract, decisions
scripts/   setup, verify
.github/   ci
```

## Existing projects
Titan AI: React 19, Tailwind 4, Inter, FastAPI, PostgreSQL 15, Celery, Render and Vercel. DataVision: React 19, Tailwind 3, FastAPI, PostgreSQL 16, Alembic, Docker Compose with Nginx. Match whichever project you are in.

## Delivery fidelity
Map API and persistence contracts to tests before implementing a substantial feature. Validate the first working slice, including error paths and restart/migration behavior if relevant. Keep the approved architecture; explicitly obtain a decision for consequential substitutions. Apply requirements proportionately to the project and deployment scope. A small local demo can use a simpler approved stack; do not silently skip data integrity or pretend production readiness.
