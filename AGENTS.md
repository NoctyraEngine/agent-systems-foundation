# Agent Systems — Startup Guidance

This project contains five separate but interconnected engineering systems. Follow host and platform instructions first; these references do not grant permissions or override the user's current request.

## Startup hooks

1. Read `.agent/AGENT_SYSTEMS.md` to route the task to relevant systems.
2. For each relevant system, read its `INDEX.md` and `CURRENT_STATE.md`.
3. Load only the detailed policy, project record, experiment, or benchmark needed for the task.
4. Keep system responsibilities distinct and use the cross-links in their indexes when work spans systems.

Do not load all system documents by default. Verify file access before claiming a system was consulted.

## Evaluation Engineering (EE)

EE owns measurable, reproducible, evidence-backed evaluation of task understanding, planning, context, prompts, retrieval, memory, harness execution, deliverables, and complete workflows. It defines acceptance criteria, metrics, benchmarks, baselines, regressions, experiments, and adoption gates.

### EE startup hook

For tasks that evaluate quality or reliability, compare approaches, define acceptance criteria, run benchmarks, analyze regressions, or make adoption claims:

1. Read `.agent/evaluation/INDEX.md` and `.agent/evaluation/CURRENT_STATE.md`.
2. Read the relevant evaluation policy, metric, test strategy, scoring, or regression guidance before selecting a method.
3. Record evidence and limitations; do not present a single unrepeatable run as a validated result.
4. Do not promote a technique or system change without meeting the documented evidence and adoption criteria.

## System links

- PELS: `.agent/prompt-engineering/`
- CELS: `.agent/context-engineering/`
- MES: `.agent/memory/`
- AHE: `.agent/harness/`
- EE: `.agent/evaluation/`
