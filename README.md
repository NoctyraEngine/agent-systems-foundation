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

Place the `.agent` directory at a stable, agent-accessible location such as
`~/.agent`. Merge it deliberately if that directory already exists; do not
replace existing host configuration. These examples add a pointer to the
shared router and do not install or overwrite host files automatically.

### Copilot CLI

Add a short instruction to `~/.copilot/copilot-instructions.md` (or the
equivalent under `COPILOT_HOME`) telling Copilot CLI to read
`~/.agent/AGENT_SYSTEMS.md` for relevant tasks. Use an absolute path if the
host cannot resolve `~`. Copilot CLI also discovers repository `AGENTS.md`
files; the root `AGENTS.md` in this repository is project-level guidance.
These instructions describe Copilot CLI, not a global setup for the VS Code
extension. See the [Copilot CLI custom-instructions documentation](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions).

### OpenCode

Add the router to the `instructions` array in the global
`~/.config/opencode/opencode.json` or `.jsonc`:

```jsonc
{
  "instructions": ["~/.agent/AGENT_SYSTEMS.md"]
}
```

Merge the entry with existing settings rather than replacing the file. See
OpenCode's [instructions documentation](https://opencode.ai/docs/instructions/).

### Hermes Agent

Run `hermes config path` to locate the active profile, then add a short pointer
to the shared router in that profile's `SOUL.md`. Preserve existing instructions
and use the resolved path to `.agent/AGENT_SYSTEMS.md` if the host does not
expand `~`.

These are manual configuration examples, not runtime smoke-test claims. Remote
or sandboxed agents also need the referenced files to be accessible.

## Verification

The dependency-free validator requires Python 3.9 or newer. Run it with the
Python 3 launcher on Windows:

```powershell
py -3 scripts/validate_systems.py
py -3 -m unittest discover -s tests -t .
```

On macOS or Linux, use:

```sh
python3 scripts/validate_systems.py
python3 -m unittest discover -s tests -t .
```

The validator checks that the PELS reference files have substantive content, all
five systems have readable indexes and current states, EE has 28 files, the
startup hooks and cross-links exist, and common Windows, macOS, or Linux
personal paths and email addresses are absent. It fails if a file cannot be
scanned.

## Package note

This is a portable project package, not a copy of any user's complete personal
global instructions. Machine-specific paths were converted to repository-
relative references. Initial practice notes are explicitly unvalidated; no
numeric scores are presented without retained category measurements and
evidence.
