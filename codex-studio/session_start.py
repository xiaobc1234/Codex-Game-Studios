#!/usr/bin/env python3
"""Report the active worktree's studio settings to Codex."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
KEYS = "project.stage,rigor,workflow,automation,review_mode,team.size"


def bash_executable():
    if os.name == "nt":
        # Git for Windows may put git.exe on PATH without exposing Git Bash.
        # Find that Bash before PATH can resolve bash.exe to the WSL launcher.
        git = subprocess.run(
            ["git", "--exec-path"], capture_output=True, text=True, timeout=5, check=True
        )
        for parent in Path(git.stdout.strip()).parents:
            candidate = parent / "usr" / "bin" / "bash.exe"
            if candidate.is_file():
                return str(candidate)
    return shutil.which("bash")


def configuration():
    bash = bash_executable()
    if not bash:
        raise OSError("Bash is unavailable")
    env = os.environ.copy()
    # Prevent an inherited Claude session from supplying a different project.
    env.pop("CLAUDE_PROJECT_DIR", None)
    return subprocess.run(
        [bash, ".claude/hooks/yaml-helper.sh", "resolve_config", "--keys", KEYS],
        cwd=ROOT,
        env=env,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=12,
        check=True,
    ).stdout.strip()


def main():
    try:
        event = json.load(sys.stdin)
    except (ValueError, OSError):
        return
    if not isinstance(event, dict) or event.get("hook_event_name") != "SessionStart":
        return
    try:
        config = configuration()
        if not config:
            raise ValueError("empty resolver output")
    except (OSError, subprocess.SubprocessError, ValueError):
        print(json.dumps({
            "systemMessage": "Studio configuration summary unavailable. "
            "Check Bash and run .claude/hooks/yaml-helper.sh resolve_config from the worktree root."
        }))
        return
    context = (
        "Studio settings at session start. Resolve again when a workflow requests keys "
        "or settings change.\n" + config
    )
    if event.get("source") in ("resume", "compact", "clear", "fork"):
        context += (
            "\nIf session-state tracking is enabled, read "
            "production/session-state/active.md if it exists."
        )
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": context,
    }}))


if __name__ == "__main__":
    main()
