#!/usr/bin/env python3
"""Validate the portable Agent Systems Foundation package."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SYSTEMS = {
    "PELS": "prompt-engineering",
    "CELS": "context-engineering",
    "MES": "memory",
    "AHE": "harness",
    "EE": "evaluation",
}
EXPECTED_EE_FILES = 28
PELS_CONTENT_FILES = (
    "CORE_PRINCIPLES.md",
    "TECHNIQUES.md",
    "PATTERNS.md",
    "FAILURE_DATABASE.md",
    "domains/analysis.md",
    "domains/coding.md",
    "domains/debugging.md",
    "domains/multi-agent.md",
    "domains/research.md",
    "domains/tool-use.md",
    "domains/writing.md",
)
PERSONAL_DATA_PATTERNS = (
    re.compile(
        r"(?i)(?:[A-Z]:[\\/]+Users[\\/]+[^\\/\s]+|/(?:Users|home)/[^/\s]+|/"
        + r"root(?:/|$))"
    ),
    re.compile(r"(?i)[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}"),
)


def read_markdown(path: Path, errors: list[str]) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return ""


def contains_personal_data(text: str) -> bool:
    return any(pattern.search(text) for pattern in PERSONAL_DATA_PATTERNS)


def scan_personal_data(root: Path, errors: list[str]) -> None:
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors.append(f"cannot scan {path.relative_to(root)}: unreadable or non-UTF-8 file")
            continue
        if contains_personal_data(text):
            errors.append(f"possible machine-specific personal data in {path.relative_to(root)}")


def validate() -> list[str]:
    errors: list[str] = []
    router = ROOT / ".agent" / "AGENT_SYSTEMS.md"
    router_text = read_markdown(router, errors)
    agents_path = ROOT / "AGENTS.md"
    agents_text = read_markdown(agents_path, errors)

    for acronym, folder in SYSTEMS.items():
        system_root = ROOT / ".agent" / folder
        index_path = system_root / "INDEX.md"
        state_path = system_root / "CURRENT_STATE.md"
        index_text = read_markdown(index_path, errors)
        state_text = read_markdown(state_path, errors)

        if not index_text.strip():
            errors.append(f"{index_path.relative_to(ROOT)} is empty")
        if not state_text.strip():
            errors.append(f"{state_path.relative_to(ROOT)} is empty")

        if folder not in router_text:
            errors.append(f"router is missing the {acronym} path: {folder}")
        for other_acronym, other_folder in SYSTEMS.items():
            if other_acronym != acronym and other_acronym not in index_text:
                errors.append(f"{index_path.relative_to(ROOT)} is missing cross-link {other_acronym}")
            if other_acronym != acronym and f"../{other_folder}" not in index_text:
                errors.append(
                    f"{index_path.relative_to(ROOT)} is missing path to {other_acronym}: ../{other_folder}"
                )

    pels_root = ROOT / ".agent" / SYSTEMS["PELS"]
    for relative_path in PELS_CONTENT_FILES:
        path = pels_root / relative_path
        text = read_markdown(path, errors)
        if not any(line.strip() and not line.lstrip().startswith("#") for line in text.splitlines()):
            errors.append(f"{path.relative_to(ROOT)} has no substantive body")

    ee_root = ROOT / ".agent" / SYSTEMS["EE"]
    ee_files = [path for path in ee_root.rglob("*") if path.is_file()]
    if len(ee_files) != EXPECTED_EE_FILES:
        errors.append(f"EE file count is {len(ee_files)}; expected {EXPECTED_EE_FILES}")

    if "Evaluation Engineering (EE)" not in agents_text:
        errors.append("AGENTS.md is missing the EE block")
    if "EE startup hook" not in agents_text or ".agent/evaluation/INDEX.md" not in agents_text:
        errors.append("AGENTS.md is missing the EE startup hook")
    if ".agent/AGENT_SYSTEMS.md" not in agents_text:
        errors.append("AGENTS.md is missing the shared startup hook")

    scan_personal_data(ROOT, errors)

    return errors


if __name__ == "__main__":
    issues = validate()
    if issues:
        for issue in issues:
            print(f"error: {issue}", file=sys.stderr)
        raise SystemExit(1)
    print("Agent Systems package is readable, cross-linked, and portable.")
