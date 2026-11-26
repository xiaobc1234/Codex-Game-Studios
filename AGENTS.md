# Codex Game Studios

The studio library lives in `.claude/`. Both Codex and Claude Code use its
workflows, roles, project configuration, scripts, and game artifacts.

## Working on a game

- Use `$start` for onboarding, `$prototype` for a playable prototype, and
  `$next-step` to resume an established project. For a request to make a game,
  load the `prototype` workflow before choosing an engine or writing code.
- Read [the Codex runtime guide](codex-studio/runtime.md) when running a studio
  skill or taking a studio role. Apply its mappings to the shared project
  guidance in `CLAUDE.md`. Run repo-relative commands from the current Git
  worktree root.
- Follow the shared [coordination rules](.claude/docs/coordination-rules.md),
  [coding standards](.claude/docs/coding-standards.md), and
  [collaboration protocol](docs/COLLABORATIVE-DESIGN-PRINCIPLE.md). Resolve
  `project.yaml` through the canonical helper before deciding where to write
  or which reviews and user approvals apply.
- Before changing a game artifact, read the applicable folder guidance in
  `design/CLAUDE.md`, `docs/CLAUDE.md`, `src/CLAUDE.md`, or
  `studio-tests/CLAUDE.md` and the matching path rules in `.claude/rules/`.
  The [rules reference](.claude/docs/rules-reference.md) lists the scoped rules.
- After resuming or compacting a studio task, read
  `production/session-state/active.md` if session-state tracking is enabled
  and the file exists. Check that the recorded branch still applies.

## Maintaining the studio

Edit upstream workflows and role definitions in `.claude/`. Edit the Codex
integration in `codex-studio/`. Regenerate the Codex registry with
`python3 codex-studio/sync_adapter.py` after changing upstream frontmatter
or adding or removing a workflow or role. See [Codex setup](docs/CODEX.md) for
verification and upstream merges.
