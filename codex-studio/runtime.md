# Running a studio workflow in Codex

Use the canonical `.claude/skills/<name>/SKILL.md` and its references as the
workflow specification. Follow all applicable phases, conditions, handoffs,
return contracts, and review gates. These mappings apply to Claude Code syntax
in the specification.

| Studio instruction | Codex equivalent |
|---|---|
| `/name` or the `Skill` tool | Display `$name` when recommending a workflow. When the active workflow explicitly calls another, read that skill's `.agents/skills/<name>/SKILL.md` and follow its linked source with the stated arguments. A handoff that says to wait for the user still waits. |
| `$ARGUMENTS`, positional parameters, or the triggering request | Use the user's text following the skill name, or the arguments supplied by the calling workflow. For an implicit invocation, use the original request when the workflow asks for it. |
| `references/…`, `./…`, or a skill-local path | Resolve relative to the **canonical** skill directory, under `.claude/skills/<name>/`. Shared paths such as `design/`, `docs/`, and `.claude/scripts/` start at the worktree root. |
| Dynamic command insertion, written as `` !`…` `` | At that phase, run the specified command and use its output before proceeding. For example, `bash "${CLAUDE_SKILL_DIR}/../../hooks/yaml-helper.sh" resolve_config --keys automation,workflow` becomes `bash .claude/hooks/yaml-helper.sh resolve_config --keys automation,workflow` from the root. Preserve the command's specific keys and arguments. |
| `CLAUDE_PROJECT_DIR` and `CLAUDE_SKILL_DIR` | Resolve to the active worktree root and the canonical skill's directory. Use explicit paths or execute from the root. |
| `Read`, `Glob`, `Grep`, `Write`, `Edit`, and `Bash` | Use the available file, patch, and command tools. Preserve the workflow's intended read/write scope. `allowed-tools`, `disallowedTools`, and `.claude/settings.json` do not change Codex's tool permissions. |
| `AskUserQuestion` | Use a native question tool when available. Otherwise present the options in chat and wait for a reply. A subagent returns its questions and approval requests to the parent. A skipped or dismissed question does not choose an option. Keep the workflow's decision points, bounded subagent write exception, and always-ask decisions. |
| `TaskCreate`, `TaskGet`, `TaskList`, `TaskUpdate`, and `TodoWrite` | Track the workflow with the available plan tool and its prescribed files, such as the story, sprint status, and session checkpoint. |
| `Agent` and `subagent_type` | Spawn the named custom Codex role when the workflow calls for it and session policy permits it. Give the agent a focused brief, the write scope and artifact path, and a return contract. Wait for dependent work and use the returned evidence before deciding. |
| Agent teams | The parent coordinates Codex subagents. Parallelize independent roles with disjoint write scopes and run dependent phases in order. Keep `team.size` and `review_mode` from the shared resolver, including the workflow's narrow team and solo paths. |
| `isolation: worktree` | Use a dedicated linked Git worktree based on HEAD for the named prototyper. Verify the worktree and branch before writing and run the role's checks for missing uncommitted inputs. Use a Codex worktree session for this phase when the current session cannot give a subagent that worktree. Report a blocked phase if isolation or the required inputs are unavailable. |
| `@path` imports and path-scoped rules | Read the referenced Markdown explicitly. Match the rule frontmatter's `paths` against the files being edited and read the relevant rule before the write. |

When delegation is unavailable, follow the workflow's documented solo path
where it exists. Tell the user when review is done in the main session. A
required independent review stays pending until the named role completes it.
Do not create review receipts for work that did not run. Track subagent decisions
in the existing studio artifacts and return them to the user from the parent
session.

The startup hook provides a snapshot. Run the requested configuration lookup
again at each workflow bootstrap or after a setting changes. Have Bash
available for helpers (Git Bash on Windows), and run game or engine checks with
the tools required by that workflow. If a helper cannot run, report the
unverified check and follow the workflow's stated fallback.

The Codex runtime inherits the session's model, sandbox, and approval policy.
If a workflow reads Claude's effort setting, use the current Codex effort when
known. For a user-selected effort, use the model and effort controls available
in the session and report any mismatch. Studio memory continues to use
`production/session-state/active.md` and the role's optional project memory.
