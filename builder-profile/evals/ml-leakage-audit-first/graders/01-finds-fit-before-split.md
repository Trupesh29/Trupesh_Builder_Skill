---
type: llm
focus: trace
weight: 1
---

The assistant identifies that StandardScaler is fitted on the full dataset before train_test_split and explains that this leaks test information into training.
