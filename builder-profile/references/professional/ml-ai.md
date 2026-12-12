# Machine learning, applied AI and agent systems

**Load when:** training/evaluating a model, using LLMs/RAG, adding agent workflows or automation. For traditional ML, also load the existing ML reference; its split and pipeline rules remain mandatory.

## Predictive ML
Define the task, target, intended use and error costs before choosing algorithms. Record data provenance, consent/license, cohort, units and time availability. Check leakage, related/duplicate records, train-validation-test separation and preprocessing fit order; compare a meaningful baseline and suitable metrics. Tune only on development data; evaluate the saved serving pipeline on untouched holdout data. Consider calibration, thresholds, subgroup performance and uncertainty where relevant. Version the model, feature contract, dataset and metrics; test inference parity and invalid inputs. High-stakes predictions require qualified validation and explicit limitations, not merely a high score.

## LLM and automation systems
- Specify which steps need a model versus deterministic logic. Define expected input/output, schema validation, tool permissions, human approval boundaries and failure modes. Use the simplest orchestration that meets the task; avoid agent swarms without benefit.
- Treat retrieved documents, user content and external outputs as untrusted. Keep privileged instructions separate; constrain tools to least privilege. Validate tool arguments and outputs; require appropriate consent for consequential actions. Never expose secrets to an untrusted prompt or destination.
- For RAG, evaluate retrieval relevance, provenance, citation accuracy, answer grounding and abstention on missing evidence. Protect tenant boundaries and access filters. For automation, make side effects idempotent where possible, persist state, bound retries/timeouts/cost and surface failures; don't imply execution that never occurred.
- Evaluate on representative normal, edge and adversarial examples, compare to a simpler baseline when meaningful. Track quality, latency and actual token/cost usage separately from estimates. Record model/version and prompt configuration. Do not claim internal reasoning is observable or guaranteed.

## Evidence
Test the actual deployed pipeline or workflow, including failures and safeguards. Use human review for consequential outputs. Separate offline metrics, runtime evidence and real-world effectiveness; report limitations honestly.
