# Agent Systems Foundation

A portable, task-routed foundation for prompt engineering, context engineering, memory engineering, agent harness engineering, and evaluation engineering. The systems are distinct, cross-linked, and designed to work together without loading every reference into every task.

## Systems

| System | Owns | Entry point |
|---|---|---|
| PELS | Prompt construction, reusable patterns, and prompt experiments | [Index](.agent/prompt-engineering/INDEX.md) |
| CELS | Context discovery, retrieval, provenance, and packaging | [Index](.agent/context-engineering/INDEX.md) |
| MES | Durable memory lifecycle and retrieval | [Index](.agent/memory/INDEX.md) |
| AHE | Planning, tools, execution, permissions, validation, and recovery | [Index](.agent/harness/INDEX.md) |
| EE | Acceptance criteria, metrics, benchmarks, regressions, and adoption | [Index](.agent/evaluation/INDEX.md) |

## Startup

The root [AGENTS.md](AGENTS.md) provides project-level startup hooks, including an EE-specific hook. Start with [.agent/AGENT_SYSTEMS.md](.agent/AGENT_SYSTEMS.md), then read the index and current state only for systems relevant to the task. Load deeper references selectively.

## Global use

To use this collection as a local shared library, place the `.agent` directory in the agent's accessible home area and configure a short host-level instruction to read `AGENT_SYSTEMS.md`. Host behavior differs; see the host's official documentation before changing global configuration. Remote or sandboxed agents need an accessible copy of the files.

## Verification

Run the dependency-free validator:

```powershell
py -3 scripts/validate_systems.py
```

The validator checks that all five systems have readable indexes and current states, EE has 28 files, the startup hooks and cross-links exist, and machine-specific personal paths are absent.

## Package note

This is a portable project package, not a copy of any user's complete personal global instructions. Machine-specific paths were converted to repository-relative references. Practice results are retained with their original evidence/status labels; single-run results are not validated general findings.
