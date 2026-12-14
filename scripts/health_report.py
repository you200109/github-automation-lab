#!/usr/bin/env python3
"""Collect repository health metrics with the GitHub CLI and write a report."""

from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def gh_json(*args: str):
    """Run ``gh api`` and parse JSON; return None when the call fails."""
    result = subprocess.run(
        ["gh", "api", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return json.loads(result.stdout)


def main() -> None:
    repo = os.environ["GH_REPO"]
    repo_info = gh_json(f"repos/{repo}") or {}
    open_issues = gh_json(f"repos/{repo}/issues?state=open&per_page=100") or []
    pulls = gh_json(f"repos/{repo}/pulls?state=open&per_page=100") or []
    runs = gh_json(f"repos/{repo}/actions/runs?per_page=10") or {}
    workflow_runs = runs.get("workflow_runs", [])

    issues_only = [item for item in open_issues if "pull_request" not in item]

    lines = [
        "# Weekly repository health report",
        "",
        f"- Repository: `{repo}`",
        f"- Generated at: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        f"- Stars: {repo_info.get('stargazers_count', 'n/a')}",
        f"- Forks: {repo_info.get('forks_count', 'n/a')}",
        f"- Open issues: {len(issues_only)}",
        f"- Open pull requests: {len(pulls)}",
        "",
        "## Latest workflow runs",
        "",
        "| Workflow | Event | Status | Conclusion | Created |",
        "| --- | --- | --- | --- | --- |",
    ]
    for run in workflow_runs:
        lines.append(
            f"| {run.get('name', '?')} | {run.get('event', '?')} | {run.get('status', '?')} "
            f"| {run.get('conclusion') or '-'} | {str(run.get('created_at', ''))[:16]} |"
        )

    lines += ["", "## Open pull requests", ""]
    if pulls:
        for pr in pulls:
            lines.append(f"- #{pr['number']} {pr['title']} (by @{pr['user']['login']})")
    else:
        lines.append("- None")

    report = "\n".join(lines) + "\n"
    Path("reports").mkdir(exist_ok=True)
    Path("reports/health.md").write_text(report, encoding="utf-8")

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write(report)

    print(report)


if __name__ == "__main__":
    main()
