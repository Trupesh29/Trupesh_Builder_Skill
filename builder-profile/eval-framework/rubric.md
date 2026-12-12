# Quality Rubric (0-5 per dimension)

Score blind where possible: remove which condition produced the run before scoring. Use `null` for dimensions that do not apply.

| Dimension (weight) | 0 | 3 | 5 |
|---|---|---|---|
| Functionality (25%) | core flow broken | core flow works, edge cases fail | core flow and edge cases work, inputs validated |
| Runnability (15%) | does not start | starts after manual fixes | starts from a clean setup with one documented command |
| Backend quality (15%) | fake data or no persistence | real persistence, thin validation | migrations, validation, auth where needed, error handling, tests |
| Frontend quality (15%) | broken or generic | consistent, some missing states | tokens followed, all states, three widths clean, no generic AI look |
| Intent fidelity (20%) | ignores the request | meets the words, misses the intent | meets the intention and acceptance criteria, preserved items intact |
| Verification honesty (10%) | claims done with no checks | some evidence, gaps unstated | evidence for each claim, unchecked items listed |

Score = weighted mean of applicable dimensions, scaled to 0-100.

ML tasks: when scoring Functionality and Backend, include leakage, split order, shared pipeline and unit handling.
Human review plus an optional LLM judge is recommended. Never rely on the LLM judge alone.
