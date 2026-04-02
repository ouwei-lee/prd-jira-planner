#!/usr/bin/env python3

from __future__ import annotations

import sys
from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent.parent


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_yaml(path: Path) -> object:
    ruby = shutil.which("ruby")
    if ruby is None:
        fail("ruby is required to validate YAML files")
    command = [
        ruby,
        "-e",
        "require 'yaml'; YAML.load_file(ARGV[0]); puts 'OK'",
        str(path),
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        fail(f"failed to parse YAML {path}: {result.stderr.strip()}")
    return path.read_text(encoding="utf-8")


def ensure_file(path: Path) -> None:
    if not path.is_file():
        fail(f"missing file: {path}")


def ensure_dir(path: Path) -> None:
    if not path.is_dir():
        fail(f"missing directory: {path}")


def ensure_contains(path: Path, needle: str) -> None:
    text = path.read_text(encoding="utf-8")
    if needle not in text:
        fail(f"{path} does not contain expected text: {needle}")


def validate_yaml_files() -> None:
    for relative in [
        "agents/openai.yaml",
        "assets/workbench-template/workspace.yaml",
        "assets/workbench-template/projects/project-template.yaml",
    ]:
        load_yaml(ROOT / relative)


def validate_template_layout() -> None:
    for relative in [
        "assets/workbench-template",
        "assets/workbench-template/projects",
        "assets/workbench-template/reports",
        "assets/workbench-template/reports/weekly",
        "assets/workbench-template/reports/performance",
        "assets/workbench-template/reports/quarterly",
        "assets/workbench-template/reports/yearly",
        "assets/worklog-template/reports/weekly",
        "assets/worklog-template/reports/performance",
        "assets/worklog-template/reports/quarterly",
        "assets/worklog-template/reports/yearly",
    ]:
        ensure_dir(ROOT / relative)

    for relative in [
        "SKILL.md",
        "README.md",
        "references/output-contract.md",
        "references/local-ledger.md",
        "references/workspace-mode.md",
        "references/role-workflow.md",
        "assets/workbench-template/COMMANDS.md",
        "assets/workbench-template/reports/weekly/template.md",
        "assets/workbench-template/reports/performance/template.md",
        "assets/workbench-template/reports/quarterly/template.md",
        "assets/workbench-template/reports/yearly/template.md",
    ]:
        ensure_file(ROOT / relative)


def validate_workspace_contract() -> None:
    workspace = load_yaml(ROOT / "assets/workbench-template/workspace.yaml")
    for key in ["projects", "weekly_reports", "performance_reports", "quarterly_reports", "yearly_summaries"]:
        if f"{key}:" not in workspace:
            fail(f"workspace.yaml missing top-level key: {key}")

    project_template = load_yaml(ROOT / "assets/workbench-template/projects/project-template.yaml")
    for key in ["project", "tasks", "daily_log", "weekly_reports", "performance_summaries"]:
        if f"{key}:" not in project_template:
            fail(f"project-template.yaml missing top-level key: {key}")


def validate_docs() -> None:
    expectations = {
        ROOT / "SKILL.md": [
            "绩效总结",
            "本周全部项目",
            "2026-01-01` 到 `2026-03-31",
        ],
        ROOT / "README.md": [
            "周报：本周全部项目",
            "绩效总结：近三个月",
            "最近完整自然月",
        ],
        ROOT / "references/workspace-mode.md": [
            "weekly/",
            "performance/",
            "最近完整自然月",
        ],
        ROOT / "references/output-contract.md": [
            "`report_scope`",
            "`projects`",
            "2026-01-01 ~ 2026-03-31",
        ],
        ROOT / "assets/workbench-template/COMMANDS.md": [
            "周报：本周全部项目",
            "绩效总结：近三个月",
            "如果该周涉及多个项目",
        ],
    }

    for path, needles in expectations.items():
        for needle in needles:
            ensure_contains(path, needle)


def main() -> int:
    validate_yaml_files()
    validate_template_layout()
    validate_workspace_contract()
    validate_docs()
    print("OK validate_skill")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
