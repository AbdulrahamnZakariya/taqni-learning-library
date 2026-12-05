# Claude Code's three surfaces (CLI, VS Code extension, Desktop Code tab): shared vs separate, features, multi-agent support (state as of December 2026)

Research basis: official docs at code.claude.com/docs (pages fetched live in this session, so they reflect the current docs, not older articles), plus GitHub issue #24384 and one web search on Windows split panes. User context: Windows 11, Claude Code 2.1.283, VS Code extension installed, Desktop app in use. Version gates that matter for 2.1.283 are flagged "Version check".

## 1. What the three surfaces share, what is separate, and can a session move between them

### Takeaway
All three run the same engine and read the same config files (CLAUDE.md, ~/.claude/settings.json, ~/.claude.json, skills, subagents, hooks, MCP). Session lists are kept separately per surface, but there are official bridges: CLI to Desktop (`/desktop`, `/resume` in Desktop), and CLI to VS Code (`claude --resume` and the extension's Session history).

### Cited Findings
- Desktop "runs the same underlying engine with a graphical interface"; you can run Desktop and the CLI at once on the same project; "Each keeps its own session list"; they "share configuration and project memory via CLAUDE.md files" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Desktop and CLI (local sessions) read the same files: CLAUDE.md and CLAUDE.local.md, MCP servers in `~/.claude.json` or `.mcp.json`, hooks and skills, and settings in `~/.claude.json` and `~/.claude/settings.json` (permission rules apply to Desktop). Some keys behave differently in the Code tab — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Desktop also loads MCP servers from `claude_desktop_config.json` (the Claude chat app's config) into local Code sessions. The standalone CLI does NOT read that file; on macOS/WSL `claude mcp add-from-claude-desktop` copies them (the doc names macOS and WSL for this command, not native Windows) — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Skills: local Desktop sessions load `~/.claude/skills/`; local and cloud sessions also load skills enabled for the claude.ai account. Plugins in Desktop are the same as in the CLI; user/local-scope plugins are not available in cloud sessions — [Desktop docs](https://code.claude.com/docs/en/desktop)
- VS Code extension shares with the CLI: `~/.claude/settings.json`, CLAUDE.md (Instructions entry), memory, MCP servers (`/mcp` or `claude mcp add` write the same config), plugins and marketplaces, hooks and permission rules, and "Session history: the extension and CLI share conversations" — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- The VS Code chat panel "bundles its own copy of the CLI", but typing `claude` in a terminal needs the separate standalone CLI install — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Subagent definitions: scopes are managed settings, `--agents` flag, `.claude/agents/` (project), `~/.claude/agents/` (all your projects), and plugin `agents/`. Desktop CLI-flag table says that in a new local Desktop session you can type `@` and pick a user-level subagent to run the whole session as that subagent — [Subagents docs](https://code.claude.com/docs/en/sub-agents), [Desktop docs](https://code.claude.com/docs/en/desktop)
- Session transcripts are stored locally as JSONL at `~/.claude/projects/<project>/<session-id>.jsonl`; default retention 30 days (`cleanupPeriodDays`). Desktop and Cowork transcripts have a separate age-limit setting (`desktopSessionCleanupPeriodDays`) — [Sessions docs](https://code.claude.com/docs/en/sessions)
- The sessions doc states Desktop, claude.ai/code and the VS Code extension "each keep their own session list, and the desktop app can also resume a CLI session" — [Sessions docs](https://code.claude.com/docs/en/sessions)
- CLI to Desktop: run `/desktop` in the terminal (saves the session, opens it in the desktop app, exits). Works on macOS, Windows, and Linux outside WSL when signed in with a Claude subscription; not with API-key auth or Bedrock/Vertex/Foundry. `claude --desktop --resume <session-id>` or `--continue` opens a specific CLI session; "Desktop continues the same session rather than a copy, so `claude --resume` in the terminal still finds it afterwards" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Version check: the `--desktop` flag "requires Claude Code v2.1.285 or later", so it is not available on 2.1.283. `/desktop` itself is described without a minimum for x64 Windows (ARM64 Windows needs v2.1.334) — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Desktop to CLI session pickup: in a local Desktop session, type `/resume` to list sessions started from the CLI on this computer (not in SSH, WSL or cloud sessions). Close the session in the terminal first — [Desktop docs](https://code.claude.com/docs/en/desktop)
- VS Code to CLI and back: "Session history" button (Local and Web tabs) resumes a session in the extension; `claude --resume` in the terminal opens the picker; URI `vscode://anthropic.claude-code/open?session=<id>`. If another process has the session open, the extension shows "still open somewhere else" and you must close it first — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Resuming the same session in two places at once makes both write one transcript and messages can go missing; use `--fork-session` to keep both — [Sessions docs](https://code.claude.com/docs/en/sessions)
- Desktop to cloud: "Continue in cloud" carries the conversation over as a summary, not as the full session. Local sessions can also connect to claude.ai/code and mobile through Remote Control — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Desktop "Open in" opens the project folder in an installed editor; the Desktop page does not describe a direct handoff to VS Code's extension — [Desktop docs](https://code.claude.com/docs/en/desktop)

### Inferences
- Config, CLAUDE.md, skills, MCP (except the Desktop-chat config file), hooks and `~/.claude/agents/` are effectively one setup for a user on one PC, so work done to set them up is reusable across surfaces.
- Session continuity is real but manual: you pick the session up in the other surface and close it in the first. Treat it as handing a file over, not as live sync.
- The user's `~/.claude/CLAUDE.md` global instructions (skill-selection question rule) apply in all three, since all read CLAUDE.md files.

### Gaps
- Conflicting wording: a first read of the Desktop page said "Desktop can't see sessions started from the terminal CLI or VS Code", while the same page documents `/resume` listing CLI-started sessions. Most likely the first statement refers to the sidebar list and Claude's cross-session tools, not to `/resume`; not fully resolved.
- No doc found that describes moving a session directly between Desktop and the VS Code extension. Both can read the same JSONL on disk but this is not documented as a supported path.
- `claude mcp add-from-claude-desktop` is documented for macOS and WSL only; I did not find a native-Windows statement.

## 2. Features unique to, or best in, each surface

### Takeaway
CLI: scripting/automation, all permission modes, agent teams, third-party providers, worktree flag, agent view (`claude agents`), `--bg`. VS Code: inline diffs, @-mentions with line ranges, selection and open-file context, checkpoints, side-by-side with the editor. Desktop: many parallel sessions in one window, per-session worktree toggle, browser/preview pane, diff review with line comments, PR auto-fix/auto-merge, scheduled tasks, cloud and SSH/WSL sessions, computer use, file/image attachments.

### Cited Findings
**CLI (terminal)**
- Only surface with scripting: `--print`/`--output-format` and the Agent SDK are "Not available" in Desktop ("Desktop is interactive only") — [Desktop docs](https://code.claude.com/docs/en/desktop)
- All permission modes including `dontAsk` (Desktop lacks `dontAsk`, and Shift+Tab does not cycle modes there) — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Third-party providers (Bedrock, Google Cloud Agent Platform, Foundry) native in the CLI; Desktop uses Anthropic's API by default with gateway/3P options — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Agent teams: "available in the CLI, not in Desktop" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Agent view (`claude agents`, `claude --bg`, `/bg`, `/fork`, `claude attach|logs|stop|respawn`) is a terminal feature, Research preview — [Agent view docs](https://code.claude.com/docs/en/agent-view), [Run agents in parallel](https://code.claude.com/docs/en/agents)
- Experimental Code Mode: Desktop sessions start without it; run the CLI to use it — [Desktop docs](https://code.claude.com/docs/en/desktop)
- `--worktree` / `-w` flag, `--resume`, `--continue`, `/batch` (splits a big change into 5 to 30 worktree-isolated subagents), `/loop` session-scoped scheduling — [Worktrees docs](https://code.claude.com/docs/en/worktrees), [Run agents in parallel](https://code.claude.com/docs/en/agents)
- Desktop-only items listed as "not available" in Desktop also include inline autocomplete-style suggestions, and terminal-dialog commands such as `/permissions` reply "isn't available in this environment" — [Desktop docs](https://code.claude.com/docs/en/desktop)

**VS Code extension**
- Inline diffs in Manual mode: side-by-side diff, accept/reject/edit before accepting; per-change Accept/Reject buttons (v2.1.275+); diffs over 100 changes open without per-change buttons — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Checkpoints: Fork session from here, Rewind code to here, Fork and rewind; `/fork` — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- @-mentions with fuzzy file matching, `Alt+K` inserts `@file.ts#5-10` for the current selection; selected text and open file are shared automatically; `@terminal:name`; paste images; PDFs by page range (needs poppler-utils) — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Plan mode opens the plan as a Markdown document with inline comments; modes: Auto, Manual, Plan, Edit automatically — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Multiple conversations in tabs/windows, status dots (blue = permission pending, orange = finished while hidden), session groups and archiving (inactive sessions archived after 14 days by default) — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Not in the extension: the `!` bash shortcut; only a subset of slash commands. `@browser` Chrome automation needs the Claude in Chrome extension — [VS Code docs](https://code.claude.com/docs/en/vs-code)
- The CLI can be run inside VS Code's integrated terminal, and the "Use Terminal" setting makes the chat panel a CLI-style interface. Claude Code v2.1.318 and later no longer auto-install the extension from the CLI; run `/ide` from an external terminal — [VS Code docs](https://code.claude.com/docs/en/vs-code)

**Desktop app, Code tab**
- Parallel sessions: `+ New` or Ctrl+N on Windows; Alt+click opens a session in split view; Ctrl+click opens its own window — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Worktrees are opt-in per session: "By default, Worktree is off"; worktrees live in `<project-root>/.claude/worktrees/`; `.worktreeinclude` copies gitignored files such as `.env`. Requires Git (Git for Windows on Windows); an older Desktop (before 1.49585.0) asked for Git before any local session — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Browser preview: Claude starts dev servers from `.claude/launch.json` and opens them in the Browser pane, with `autoVerify` on by default; not available in SSH sessions — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Diff view with per-line comments (Ctrl+Enter submits), `/code-review` card with "Apply fixes" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- PR monitoring: Auto-fix and "Merge when ready" (GitHub auto-merge); needs `gh` installed and authenticated; "Merge when ready" disabled in SSH and WSL sessions — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Scheduled tasks: local tasks run on your machine only while the app is open and the computer awake (skipped if asleep; one catch-up run on wake for the last 7 days); options Hourly/Daily/Weekdays/Weekly/Manual/Custom (cron); form minimum 1 hour (Claude can set shorter via chat); optional per-run Worktree; requires Desktop 1.1.5368+; cloud tasks run with the machine off (minimum interval 1 hour) — [Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks)
- Cloud sessions run on Anthropic infrastructure and continue if the app closes or the PC is shut down; modes Accept edits, Plan, Auto (no Bypass) — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Environments in Desktop: Local, Cloud, SSH, and WSL 2 (Windows). WSL sessions need nested virtualization on a Windows virtual desktop; plugins are not available in WSL sessions — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Desktop-only integrations: file attachments (images, PDFs), Dispatch sessions in the sidebar, computer use on macOS and Windows (CLI: macOS only), iOS Simulator pane, Background tasks pane that lists subagents, background shell commands and dynamic workflows — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Desktop for Windows: x64 and ARM64 builds; Microsoft Store build does not connect over the OpenSSH client — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Official guidance: "use Desktop when you want to manage parallel sessions in one window, arrange panes side by side, or review changes visually. Use the CLI when you need scripting, automation, or prefer a terminal workflow." — [Desktop docs](https://code.claude.com/docs/en/desktop)

**Windows CLI notes**
- Native Windows install via PowerShell (`irm https://claude.ai/install.ps1 | iex`), CMD, or WinGet (`winget install Anthropic.ClaudeCode`, no auto-update). Git for Windows is optional; without it Claude Code uses the PowerShell tool as its shell tool. Sandboxing not supported on native Windows (WSL 2 supports it). Requirement: Windows 10 1809+ — [Setup docs](https://code.claude.com/docs/en/setup)

### Inferences
- For a non-developer Windows business owner with files (not a git repo), the Desktop app is the lowest-friction surface; worktree isolation, PR monitoring and the preview pane only pay off for git/code projects.
- The user's library folder is a git repo (per the project's own setup), so Desktop worktrees would work there, but it needs Git for Windows installed. I did not verify whether Git is installed on the user's PC.
- Version check: user's 2.1.283 predates features gated at 2.1.284 (`/effort ultracode off`), 2.1.285 (`claude --desktop`, background `--resume` improvements) and later. `claude update` would bring them in; this research did not change anything.

### Gaps
- The VS Code docs fetch was truncated near the end (about 8k characters unread); a dedicated agent-teams or Windows-setup section there, if any, was not seen.
- No doc found that lists Windows Terminal specifically as a tested terminal for the CLI; the setup page lists "Bash, Zsh, PowerShell, or CMD" as supported shells.

## 3. Subagents, agent teams, background agents, worktrees: definitions, status, enabling, surface and Windows support

### Takeaway
Subagents are the stable, built-in way to use specialised agents inside one session. Agent teams are experimental, off by default, CLI only. Agent view (background sessions) is a Research preview, CLI only. Worktrees are a stable isolation tool. Dynamic workflows (many subagents driven by a script) are a newer feature available in CLI, Desktop and IDE extensions. On Windows, agent-team split panes need tmux/iTerm2, so native Windows runs teammates in-process.

### Cited Findings
**Subagents**
- Definition: specialised assistants running in their own context window with a custom system prompt, tool access and permissions; they return a summary to the caller; run within a single session; requests count toward the same usage limits as the main conversation. The docs page does not label them stable or experimental (no experimental flag; treated as a core feature) — [Subagents docs](https://code.claude.com/docs/en/sub-agents)
- A subagent is a Markdown file with YAML frontmatter (`name` and `description` required; optional `tools`, `model`, `permissionMode`, `isolation: worktree`, `background`, `memory`, `skills`, `mcpServers`, `effort`, `maxTurns`). Locations by priority: managed settings, `--agents` flag, `.claude/agents/`, `~/.claude/agents/`, plugin `agents/`. Files are watched, so edits apply within seconds without a restart — [Subagents docs](https://code.claude.com/docs/en/sub-agents)
- Built-ins: Explore, Plan, general-purpose, claude, statusline-setup, claude-code-guide, web-fetch — [Subagents docs](https://code.claude.com/docs/en/sub-agents)
- By default custom subagents Claude spawns from the main conversation start in the background; Ctrl+B backgrounds a running task; at least 20 can run concurrently (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`); nesting up to 3 layers by default (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`) — [Subagents docs](https://code.claude.com/docs/en/sub-agents)
- Surface support: VS Code shows an agent count and "agent map" (tree with status, elapsed time, tokens), a Run in background button, and `/tasks`; Desktop's Background tasks pane shows subagents and lets you view or stop each; the CLI has `/tasks`, `/subtask` forks — [VS Code docs](https://code.claude.com/docs/en/vs-code), [Desktop docs](https://code.claude.com/docs/en/desktop), [Subagents docs](https://code.claude.com/docs/en/sub-agents)
- Windows notes: pass `--agents` JSON with PowerShell here-strings; write hooks in PowerShell and set `shell: powershell` — [Subagents docs](https://code.claude.com/docs/en/sub-agents)
- Model per subagent can differ (for example `haiku` for cheap tasks); `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` forces one model for all (v2.1.257+) — [Subagents docs](https://code.claude.com/docs/en/sub-agents)

**Agent teams**
- Definition: multiple Claude Code sessions coordinated by a team lead; teammates have independent context windows, a shared task list (pending/in progress/completed, with dependencies) and a mailbox for direct messages to each other; you can message any teammate directly — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Status: "Agent teams are experimental and disabled by default", with known limitations in session resumption, task coordination and shutdown — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Enable: set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in the environment or in `settings.json` under `env`. Once enabled, a subagent that Claude gives a name launches as a teammate, so teams can form unprompted; set the variable to `0` to return to normal subagents — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Spawning needs an interactive session; with `claude -p` or Agent SDK no teammates are spawned — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Display modes: in-process ("works in any terminal"; select teammates with arrow keys in the agent panel, Enter to open, Ctrl+T toggles the task list) and split panes ("Requires tmux, or iTerm2"). Setting `teammateMode` (`auto`, `tmux`, `iterm2`, in-process) or `--teammate-mode`; teammates run in-process until you change the setting; with `auto` split panes open only inside tmux or iTerm2 — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Docs say tmux "has known limitations on certain operating systems and traditionally works best on macOS" — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Limitations: no `/resume` or `/rewind` restoring in-process teammates; one team per session; no nested teams; lead fixed; no per-teammate permission mode at spawn (teammates start in the lead's mode, including bypass); teammates do not share the lead's conversation history (they get CLAUDE.md, MCP servers, skills plus the spawn prompt); teammates are not isolated in worktrees, so partition files to avoid overwrites — [Agent teams docs](https://code.claude.com/docs/en/agent-teams), [Run agents in parallel](https://code.claude.com/docs/en/agents)
- Reuse: a subagent definition can be named as a teammate role (`tools`, `model`, body apply; `skills` and, for in-process teammates, `mcpServers` in the definition are not applied) — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Cost: teammates are separate Claude instances; the costs page says agent teams use "approximately 7x more tokens than standard sessions when teammates run in plan mode"; recommendation: Sonnet for teammates, small teams (the teams page suggests 3-5), shut down teammates when done — [Costs docs](https://code.claude.com/docs/en/costs), [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Surface: Desktop docs explicitly state agent teams are "available in the CLI, not in Desktop" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Windows: official split-pane backends are only tmux and iTerm2. GitHub issue #24384 "Add Windows Terminal as a split-pane backend" opened Feb 9 2026 and still open; labels include `platform:windows`; the latest event (Aug 17 2026) was an `area:agents` label by an Anthropic account; no maintainer commitment shown. Workarounds listed in the issue: WSL + tmux, multiple `claude` instances in native Windows Terminal splits, or the VS Code extension; a third-party psmux (tmux clone) reportedly works with `--teammate-mode tmux` on Windows (user comment, Apr 8 2026) — [GitHub issue 24384](https://github.com/anthropics/claude-code/issues/24384)
- A separate issue reports `process.stdout.isTTY` undefined on Windows forces in-process mode regardless of `teammateMode: "tmux"` — reported in search summary only, not verified on the issue page — [claude-code issue 34150](https://github.com/anthropics/claude-code/issues/34150)

**Agent view / background agents ("background sessions")**
- Definition: `claude agents` opens one terminal screen listing all background sessions (working, needs input, done); each is a full Claude Code conversation that keeps running without a terminal attached, via a background supervisor process; start with `claude --bg "task"`, `/bg`, or `/fork`; manage with `claude attach|logs|stop|respawn|rm` — [Agent view docs](https://code.claude.com/docs/en/agent-view)
- Status: "Research preview. The interface and keyboard shortcuts may change." Disable with `disableAgentView` or `CLAUDE_CODE_DISABLE_AGENT_VIEW`; make default with `defaultToAgentsView` — [Agent view docs](https://code.claude.com/docs/en/agent-view)
- Each session uses subscription quota independently; before editing files a dispatched session moves into its own git worktree under `.claude/worktrees/` (skipped if not a git repo or if the session was backgrounded from one already open). Shutdown or restart of the PC stops running sessions; sessions stopped within 48 hours can be restarted from the saved conversation — [Agent view docs](https://code.claude.com/docs/en/agent-view)
- Windows is referenced in the page (for example `taskkill` for the supervisor) but the page gives no minimum version or Windows limitation list in the part I could read — [Agent view docs](https://code.claude.com/docs/en/agent-view)
- Surface: terminal feature. `/desktop` is not available from a background session on Linux (the page names Linux only) — [Desktop docs](https://code.claude.com/docs/en/desktop)

**Worktrees**
- Definition: a separate git working directory with its own files and branch sharing the repo history; `claude --worktree <name>` (or `-w`) creates `.claude/worktrees/<name>/` on branch `worktree-<name>`; Claude can also enter one with the `EnterWorktree` tool when asked; subagents can use `isolation: worktree`; `.worktreeinclude` copies `.env` and similar files — [Worktrees docs](https://code.claude.com/docs/en/worktrees)
- Requires a git repository; non-git VCS needs `WorktreeCreate`/`WorktreeRemove` hooks. Worktrees and branches are cleaned up on exit if clean; otherwise Claude asks to keep or remove — [Worktrees docs](https://code.claude.com/docs/en/worktrees)
- Docs describe worktrees as "isolating file edits", a supporting tool rather than an agent type; they do not label them experimental — [Run agents in parallel](https://code.claude.com/docs/en/agents)
- Windows: removing a worktree does not delete files outside it; NTFS junction or symlink inside is deleted only as a link. Sessions in Desktop worktrees need Git for Windows — [Worktrees docs](https://code.claude.com/docs/en/worktrees), [Desktop docs](https://code.claude.com/docs/en/desktop)
- Surface: CLI via `--worktree`; Desktop via the Worktree toggle per session; subagent isolation works wherever subagents run; VS Code docs say worktrees can be driven by prompts ("Git work through prompts: commits, PRs, and worktrees") — [Desktop docs](https://code.claude.com/docs/en/desktop), [VS Code docs](https://code.claude.com/docs/en/vs-code)

**Other related official features (same "Run agents in parallel" page)**
- Dynamic workflows: a JavaScript script, written by Claude, that orchestrates many subagents (up to 16 concurrent by default, 1,000 `agent()` calls per run); bundled `/deep-research`; trigger by asking for a workflow or including the word `ultracode`; `/effort ultracode` makes Claude plan workflows for every substantive task; available on all paid plans, on Pro you turn it on from `/config`; "available in the CLI, the Desktop app, the IDE extensions, non-interactive mode, and the Agent SDK"; disable with `disableWorkflows` or `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. The docs page does not mark it as experimental — [Workflows docs](https://code.claude.com/docs/en/workflows)
- Cross-session messaging: Claude can list and message your other sessions (this machine, other machines, or cloud); Desktop doc says Claude can also message and manage other Desktop sessions — [Run agents in parallel](https://code.claude.com/docs/en/agents), [Desktop docs](https://code.claude.com/docs/en/desktop)
- Projects: parallel "threads" in one ongoing conversation at claude.ai/code or the desktop app, running in the cloud (or on your computer via Remote Control); Public beta on Pro, Max, Ultra, Team, Enterprise — [Run agents in parallel](https://code.claude.com/docs/en/agents)
- `/batch` skill: splits one big change into 5 to 30 worktree-isolated subagents — [Run agents in parallel](https://code.claude.com/docs/en/agents)
- The docs name five parallel approaches: subagents, agent view (Research preview), agent teams (Experimental, disabled by default), projects (public beta), dynamic workflows — [Run agents in parallel](https://code.claude.com/docs/en/agents)

### Inferences
- Stability ranking from the docs' own labels: stable/core = subagents and worktrees; newer but not labelled experimental = dynamic workflows; Research preview = agent view; Public beta = Projects; Experimental = agent teams. The docs do not use "stable" explicitly for subagents, workflows or worktrees; this is inferred from the absence of a preview/experimental label.
- On native Windows (no tmux), agent teams can only run in in-process mode: all teammates inside one terminal, switched with the arrow keys. That is functional but not the visual split-pane view. WSL 2 plus tmux is the documented way to get panes; psmux is a community option.
- For a non-developer, subagents defined as `.md` files in `~/.claude/agents/` are the practical "team of specialised agents": they work in CLI, VS Code and Desktop and share one definition folder (user already uses this folder).
- "Agent team" is an exact product term (experimental, CLI only); a team of specialised role subagents in one session is a different, stable mechanism.

### Gaps
- Agent view page: I read only the first 100k of ~143k characters; a Windows limitations or minimum-version section, if present, was not seen.
- Whether the VS Code extension's chat panel can spawn agent-team teammates is not documented in the pages read (a search returned nothing confirming). The CLI run inside VS Code's integrated terminal is the CLI, so it presumably inherits CLI behaviour (inference, not documented).
- No GitHub changelog entry was fetched for the exact dates agent teams / agent view / workflows changed status; statuses above come from current docs pages.

## 4. Is it true that complex multi-agent work must run in the terminal?

### Takeaway
Partly. Only agent teams (the experimental peer-to-peer team feature) and agent view (`claude agents`, Research preview) are terminal/CLI-only. Subagents, worktree isolation and dynamic workflows (dozens to hundreds of agents driven by a script) run in Desktop too, and subagents and workflows also run in the VS Code extension. So complex multi-agent work does not have to run in the terminal; the premise is wrong for subagents and workflows and right for agent teams.

### Cited Findings
- Agent teams: "available in the CLI, not in Desktop. For multi-agent work inside one session, use dynamic workflows, which run in Desktop; Claude can also message and manage your other sessions directly." — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Dynamic workflows run in "the CLI, the Desktop app, the IDE extensions"; Desktop shows an approval card (Once / Always / Deny) and a progress view in the Background tasks pane — [Workflows docs](https://code.claude.com/docs/en/workflows)
- Workflows are designed for "dozens to hundreds of agents per run", versus agent teams "a handful of long-running peers" — [Workflows docs](https://code.claude.com/docs/en/workflows)
- Subagents appear and can be stopped in Desktop's Background tasks pane and VS Code's agent map — [Desktop docs](https://code.claude.com/docs/en/desktop), [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Desktop parallel sessions (each optionally in a worktree) are the GUI way to run several independent agents; docs describe Desktop as for managing "parallel sessions in one window" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- Docs advise checking lighter options first: subagents "work within a single session", with cross-session messaging as another option, before using agent teams, which add coordination overhead and "use significantly more tokens" — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Agent teams do not need Windows split panes: "In-process... Works in any terminal" — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)

### Inferences
- Routing for the user: specialised-role pipelines (research, write, review) = subagents or a dynamic workflow, usable from Desktop; the true peer-debate "team" with a shared task list = CLI with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; unattended batch of independent tasks = CLI agent view or Desktop parallel sessions/scheduled tasks.
- Being CLI-only is a surface limit, not a skill requirement: the user can still launch `claude` inside Windows Terminal or the VS Code terminal.

### Gaps
- No official statement was found on whether subagent-based or workflow-based runs have different reliability on Windows versus macOS.

## 5. Do all three surfaces draw on the same plan usage limits?

### Takeaway
Yes for subscription accounts: usage is counted against one Claude plan allowance, and Desktop's usage ring shows plan usage "shared across all Claude Code surfaces". Teams/Enterprise seat allowance is also shared with Claude chat and Cowork. Multi-agent features multiply consumption.

### Cited Findings
- Desktop: "The usage ring next to the model picker shows plan usage shared across all Claude Code surfaces"; cloud session usage "counts toward your subscription plan limits... with no separate compute charges" — [Desktop docs](https://code.claude.com/docs/en/desktop)
- On Teams/Enterprise, Claude Code usage draws from a per-seat allowance on a rolling five-hour window and a weekly window, "shared with Claude chat and Cowork" — [Costs docs](https://code.claude.com/docs/en/costs)
- Hitting a "session limit" or "weekly limit" is a seat-based window "shared across all models", so switching models does not restore access (except after a model-specific Opus/Sonnet limit message) — [Costs docs](https://code.claude.com/docs/en/costs)
- `/usage` (CLI) and Account & usage dialog (VS Code) show bars for session and week and attribution by skill, subagent, plugin and MCP server; figures are "computed from local session history on this machine", so usage from other devices or claude.ai is not included in that breakdown — [Costs docs](https://code.claude.com/docs/en/costs), [VS Code docs](https://code.claude.com/docs/en/vs-code)
- Subagent requests count toward the same limits as the main conversation; each subagent, workflow agent and active teammate sends its own requests; agent teams ~7x tokens in plan mode; workflows count toward plan usage and rate limits, and ultracode makes a session reach limits sooner — [Subagents docs](https://code.claude.com/docs/en/sub-agents), [Costs docs](https://code.claude.com/docs/en/costs), [Workflows docs](https://code.claude.com/docs/en/workflows)
- Background sessions in agent view each use subscription quota independently — [Agent view docs](https://code.claude.com/docs/en/agent-view)
- Usage credits (`/usage-credits`) can extend work past the plan limit on Pro/Max/Ultra/Team/Enterprise sign-ins; not available with API-key authentication — [Costs docs](https://code.claude.com/docs/en/costs)
- Dynamic workflow runs pause (not fail) at a usage limit and auto-continue after reset in an interactive terminal session or a local Code-tab session, with conditions (resets within 24 hours, `autoContinueAtUsageLimit` on, at most two waits); they do not pause in background, scheduled, SSH/WSL, Dispatch or agent-team teammate sessions — [Workflows docs](https://code.claude.com/docs/en/workflows)
- Idle cost leaks: scheduled tasks, cross-session messages, background command check-ins, goal check-ins and prompt suggestions can use tokens while you are away — [Costs docs](https://code.claude.com/docs/en/costs)

### Inferences
- One person on one plan has one pool; running the CLI, VS Code and Desktop together just spends the same pool faster. Parallel sessions, subagents and teams multiply spend; the plan type (Pro vs Max) determines how fast the user hits the limit, which the docs do not quantify.
- The `/usage` breakdown only sees this PC, so it can under-report if the user also uses the Claude chat app or another device.

### Gaps
- Exact limit sizes per plan are not in the Claude Code docs (they point to claude.com/pricing); not researched here.
- Which plan (Pro, Max, Team) the user has is unknown, so Pro-specific defaults (for example workflows off by default on Pro, size guideline `small`) may or may not apply.

## Quick routing table (synthesis of the above for the report writer)

| Task type for the business owner | Best surface | Why (source section) |
| --- | --- | --- |
| Non-code work on files: documents, content packs, transcripts, library updates; reviewing results visually; several independent jobs side by side | Desktop Code tab | parallel sessions, diff review, attachments, scheduled tasks, no terminal needed (section 2) |
| Recurring job, for example weekly report or daily brief, with local files | Desktop scheduled tasks (local; PC awake and app open) or cloud tasks (PC off, no local files) | section 2 |
| Editing code or HTML/CSS in an editor with inline diffs and line selection | VS Code extension | inline diffs, @-mentions with ranges, checkpoints (section 2) |
| Role-based pipeline (researcher, writer, reviewer) inside one task | Subagents in `~/.claude/agents/`, used from any surface | stable, shared definitions (sections 1, 3) |
| Very large fan-out (audit or migrate hundreds of items, cross-checked research) | Dynamic workflow in CLI, Desktop or VS Code | section 3 and 4 |
| Peers that debate and share a task list (agent teams) | CLI only, flag `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; in-process on Windows Terminal, split panes only via WSL+tmux | sections 3 and 4 |
| Unattended batch of independent tasks, checked from one screen | CLI `claude agents` / `--bg` (Research preview), or Desktop parallel sessions | section 3 |
| Scripts, `-p` automation, third-party providers | CLI | section 2 |
