# Findings Register

How far to trust each rule. **Verified** means a first-hand report or something the assistant saw directly in material Trupesh supplied. **Unverified** items come from AI-written code audits that did not run the code and that the assistant never saw. Treat unverified items as leads. Confirm with the command in the last column, then update this file.

## V: First-hand reports by Trupesh (verified as his experience)

| ID | Finding |
|---|---|
| V1 | Titan AI got a generic, AI-looking SaaS interface with decorative gradients and unnecessary cards |
| V2 | AI redesigned components instead of improving their existing structure |
| V3 | Desktop designs were not properly adapted for mobile |
| V4 | A dark green color direction did not match his taste |
| V5 | Sidebar showed an unwanted scrollbar; logo visibility and position were wrong |
| V6 | Loading stayed a generic spinner; AI followed the words and missed the brand intention; many revisions needed |
| V7 | Heart & Diabetes app had mixed structure and pages with no purpose |
| V8 | Heart & Diabetes: inconsistent training/inference preprocessing, incompatible age units, categorical inconsistencies, data leakage in evaluation, dataset provenance unverified |
| V9 | General: AI acts before understanding, ships surface-level quality, claims completion without enough verification |

## O: Observed by the assistant in supplied screenshots and documents (not runtime-verified)

| ID | Observation |
|---|---|
| O1 | Titan inventory screen shows items at "0 units" labeled healthy with health score 100, and "Reorder needed 50" next to "100% healthy" |
| O2 | Titan dashboard and products screens show "Products at risk 0" while the alert screens show 941 active and 707 critical alerts |
| O3 | Titan login headline on screen ("See your first next move") differs from its DESIGN.md text ("Get a clear plan") |
| O4 | DataVision DESIGN.md lists the light-mode destructive color as `#111111` |
| O5 | Titan DESIGN.md bans serif-italic headings; DataVision's auth screen uses an italic serif accent word |

## U: Unverified AI-audit claims

| ID | Claim (project) | How to verify |
|---|---|---|
| U1 | Titan: `Math.random()` in frontend store metrics (health, growth, accuracy) | `python scripts/verify.py scan frontend` or `grep -rn "Math.random" frontend/src` |
| U2 | Titan: schema via `create_all`, no Alembic revisions | `ls database/migrations/versions`; scan rule missing-migrations |
| U3 | Titan: only three backend tests | `pytest --collect-only -q` |
| U4 | Titan: reports marked complete while generation is a TODO | open `backend/app/routers/reports.py`; scan rule placeholder-content |
| U5 | Titan: two forecasting pipelines (scikit-learn in API, XGBoost offline) | compare `backend/app/services/ml_service.py` and `ml/pipelines/forecasting.py` |
| U6 | Titan: offline encoders fitted before train/test split | scan rule ml-fit-before-split; read `ml/pipelines/` |
| U7 | Titan: inference adds a seasonal adjustment absent from validation | diff the training and prediction code paths |
| U8 | Titan: store posts email alerts to a fixed localhost URL | scan rule hardcoded-localhost |
| U9 | Titan and DataVision: TypeScript `strict` is off | scan rule ts-not-strict |
| U10 | Titan: no dataset provenance, license or units recorded | scan rule ml-no-provenance; check docs |
| U11 | DataVision: tuning cross-validates pre-transformed training data | scan rule ml-cv-on-processed; read `backend/app/tasks/training.py` |
| U12 | DataVision: UI says 100 MB, backend default 50 MB, dev compose 2048 MB | scan rule limit-drift |
| U13 | DataVision: Python dependencies not locked | scan rule unpinned-python |
| U14 | DataVision: production image Node 20, CI Node 22 | compare `frontend/Dockerfile.prod` and `.github/workflows/ci.yml` |
| U15 | DataVision: `training.py` over 1,200 lines | `wc -l backend/app/tasks/training.py`; scan rule file-size |
| U16 | DataVision: API client defaults responses to `any` | read `frontend/src/services/apiClient.ts` |
| U17 | DataVision: security scans allowed to fail in CI | read `.github/workflows/ci.yml` |
| U18 | DataVision: no duplicate-aware or grouped splitting | read training split code |
| U19 | DataVision: landing workflow visuals are mock-ups, not live screens | read `WorkflowSection.tsx` |
| U20 | DataVision: no provenance or license field on dataset versions | read `backend/app/models/dataset.py` |

Unverified strengths reported by the same audits (worth copying only after checking): DataVision saves preprocessing and model as one pipeline artifact, runs Alembic migrations with upgrade and downgrade checks in CI, and has API, security, migration, ML and Playwright tests. Titan has tenant-aware auth dependencies and a task-status plus WebSocket pattern.
