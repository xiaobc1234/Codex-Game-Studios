# Codex Game Studios

The Codex app and CLI discover project skills in `.agents/skills/` and custom
roles in `.codex/agents/`. Both runtimes use the upstream workflows, templates,
and scripts in `.claude/`, the references in `docs/engine-reference/`, and the
same `project.yaml`.

## Start a session

1. Install Git, Codex, Bash, and Python 3.11 or newer. On Windows, use Bash
   from Git for Windows and ensure `bash` resolves to Git Bash for the workflow
   commands. The startup hook uses the Python launcher `py -3` on Windows and
   `python3` on macOS and Linux.
2. Open this checkout in the Codex app or run `codex` from the repository root.
   Trust the project to load its custom agents and project configuration.
3. Enter `$start` to choose a workflow, `$next-step` to resume, or
   `$prototype a one-button game about landing a paper plane` to make a first
   playable sketch. Use `$setup-engine web` to configure a Web project directly.
   Check the shared [setup requirements](../.claude/docs/setup-requirements.md)
   for tools used by individual engines and browser playtests.

Codex reads the checked-in registry as soon as you open the project. Eight
explicit-only skills in the 1.3.0 baseline use Codex's
`allow_implicit_invocation: false` policy. Historical aliases still have
`$help`, `$settings`, and `$changelog` entries. The current entry points are
`$next-step`, `$project-settings`, and `$write-changelog`.
See [Codex skills](https://developers.openai.com/codex/skills) and
[custom agents](https://developers.openai.com/codex/subagents).

The optional `SessionStart` hook displays the effective stage, rigor, workflow,
automation mode, review mode, and team size from the shared resolver. Review
and trust **Reading studio settings** in Codex's Hooks UI or the CLI's
`/hooks` to enable it. If skipped, the skill can still run the same configuration
lookup on demand. See [Codex hooks](https://developers.openai.com/codex/hooks).

## Runtime behavior

- A team skill delegates to Codex custom roles according to `team.size` and the
  review policy. For example, use `$team-ui design the settings menu` in a
  configured project. A required isolated prototyper task uses a dedicated
  linked worktree. Where Codex cannot assign that worktree to the child,
  continue the phase in a dedicated worktree session.
- Codex applies its session's model, sandbox, and tool approvals. The upstream
  Claude model tiers and tool allowlists remain metadata for Claude Code.
  Claude's experimental teams are mapped to parent-coordinated Codex subagents.
- The bundled Codex hook is the configuration snapshot. The Claude Code
  pre-tool, session logging, statusline, and agent artifact hooks run in
  Claude Code. In Codex, follow the shared collaboration rules and invoke
  the workflow's script checks for writes, reviews, tests, and release steps.
  See the [runtime mapping](../codex-studio/runtime.md) for tool and
  worktree equivalents.

## Merge updates from upstream

Keep `origin` pointing to your fork. If the `upstream` remote is missing,
add it once.

```bash
git remote add upstream https://github.com/Donchitos/Claude-Code-Game-Studios.git
```

From the fork branch you want to update, with a clean working tree:

```bash
git fetch upstream
git merge upstream/main
python3 codex-studio/sync_adapter.py
python3 codex-studio/sync_adapter.py --check
python3 -B -m unittest discover -s codex-studio
```

Use `py -3` in place of `python3` in PowerShell if needed. You can merge a
specific upstream release tag in place of `upstream/main`.

Review the regenerated files and commit them on the fork. The generator adds
new entries, updates metadata, and removes stale entries bearing its marker.
It stops on a filename collision with an independently authored entry.
Body-only edits to a role, workflow, or reference are visible immediately
through the existing registration. Edit the upstream definitions in `.claude/`
and the Codex mappings in `codex-studio/`. The drift check also runs in CI.
