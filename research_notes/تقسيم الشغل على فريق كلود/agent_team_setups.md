# Role-based "company of Claude Code agents": real examples, how they split work, and what suits a solo non-developer owner (state as of 3 Dec 2026)

Method note: star counts, licences and last-push dates below were read from the GitHub API/README pages on 3 Dec 2026 (GitHub's own data, so first-hand). Nothing was cloned, installed or run. README claims about performance are the projects' own and are flagged as self-reported.

## 1. Which open-source projects offer ready-made role-based agent teams, and how do they compare (verified stats)?

### Takeaway
Seven well-known projects were checked; all are MIT (one reports "NOASSERTION" in the API) and all but VoltAgent were pushed to within the last week. They fall into three types: agent catalogues (wshobson, VoltAgent, contains-studio), workflow methods with named roles (BMAD, spec-kit, gstack), and orchestration platforms (ruflo, SuperClaude). Only contains-studio has non-developer roles (design, marketing, content) in a ready-made form, but it has no stated licence, 10 commits and no visible recent-activity date, so use it as a template to read, not a dependency.

### Cited Findings
Comparison table (stars/licence/last push from GitHub API on 2026-12-03; roles and caveats from READMEs):

| Project | Stars | Licence | Last push | What it is | Weaknesses |
|---|---|---|---|---|---|
| wshobson/agents | ~43.2k | MIT | 2026-12-02 | Plugin marketplace: 93 plugins, 199 agents, 185 skills, 103 commands; supports 7 harnesses | Catalogue, not a workflow; README does not describe runtime coordination; its eval layers are "experimental"; verified-workflow scorecards are a paid product from the maintainer's company |
| VoltAgent/awesome-claude-code-subagents | ~26.9k | MIT | 2026-11-02 (about a month stale) | 100+/161+ subagents in 10 categories (core dev, QA/security, business/product, research, meta-orchestration) | Maintainers disclaim security/correctness; README gives two different agent counts; orchestration agents "work best when other categories are installed" |
| bmad-code-org/BMAD-METHOD | ~56.1k | README says MIT; GitHub API reports NOASSERTION (conflict, check LICENSE file before relying) | 2026-12-03 | Role-named agents with a fixed pipeline | Needs Node 22+, uv, Git; v6 to v7 migration needs backups; Windows not mentioned on the page |
| github/spec-kit | ~153.6k | MIT | 2026-12-02 | Spec-driven workflow of slash commands (constitution, specify, plan, tasks, implement) | Not role-based agents; 257 open issues; coding-oriented |
| garrytan/gstack | ~143.3k | MIT | 2026-12-03 | Sequence of role-skills (office-hours, plan reviews, review, qa, ship) with hooks | Created March 2026; self-reported evals with admitted bias; some stages show no measured gain |
| ruvnet/ruflo (formerly claude-flow) | ~82.8k | MIT | 2026-12-03 | Swarm platform: "98" or "100+" agents, queen-led hierarchy, memory, federation | 596 open issues; benchmark claims come from the project's own gist; README itself says some gains are conditional; plugins run with your account permissions |
| SuperClaude-Org/SuperClaude_Framework | ~24.0k | MIT | 2026-11-27 | 30 commands, 20 agents, 7 modes, 8 MCP integrations | Unsupported speed/token claims; plugin system deferred to v5.0 with no ETA; not affiliated with Anthropic |
| contains-studio/agents | ~12.4k | None stated | not shown | 37 agents in 8 departments incl. Design (brand-guardian, ui-designer, ux-researcher, visual-storyteller, whimsy-injector), Marketing (content-creator etc.), Testing | No licence; no formal handoff protocol; 500+ word prompts and a "6-day sprint" philosophy baked in; no benchmarks |

Sources: [wshobson/agents API](https://api.github.com/repos/wshobson/agents), [README](https://github.com/wshobson/agents); [VoltAgent API](https://api.github.com/repos/VoltAgent/awesome-claude-code-subagents), [README](https://github.com/VoltAgent/awesome-claude-code-subagents); [BMAD API](https://api.github.com/repos/bmad-code-org/BMAD-METHOD), [README](https://github.com/bmad-code-org/BMAD-METHOD); [spec-kit API](https://api.github.com/repos/github/spec-kit), [README](https://github.com/github/spec-kit); [gstack API](https://api.github.com/repos/garrytan/gstack), [README](https://github.com/garrytan/gstack); [ruflo API](https://api.github.com/repos/ruvnet/ruflo), [README](https://github.com/ruvnet/ruflo); [SuperClaude API](https://api.github.com/repos/SuperClaude-Org/SuperClaude_Framework), [README](https://github.com/SuperClaude-Org/SuperClaude_Framework); [contains-studio/agents](https://github.com/contains-studio/agents).

Per-project role structure and handoff:
- BMAD: a "Chief of Staff" agent for setup and next-step advice; Fast Lane sends small changes straight to a builder agent (Amelia); Full Depth goes Mary (clarify requirements) then John/Sally/Winston (plan and design) then Sofia (slice work) then Amelia (build and verify). Optional modules include a Creative Director (Clio), Test Architect (Murat) and Founder Advisor (Nadia). Handoff is via a ticket that acts as the spec, with decisions carried forward as context. README does not detail the mechanics. — [BMAD README](https://github.com/bmad-code-org/BMAD-METHOD)
- gstack: each stage feeds the next (office-hours writes a design doc, autoplan reviews it, review and qa check code, ship opens a PR). Hooks enforce steps (a Stop hook blocks a skill from ending without required outputs; a guard screens Bash/PowerShell commands). Two skills were removed after evals found no measurable gain. — [gstack README](https://github.com/garrytan/gstack)
- gstack's own caveats: most numbers are self-reported from November 2026 and not re-measured for December defaults; 41 of 42 /review test bugs came from the project's own past reviews; in a 27 Nov pilot the full /review sequence completed in 0 of 20 runs on Opus 5.5; plan reviews "have shown no measured gain yet". — [gstack README](https://github.com/garrytan/gstack)
- spec-kit: a linear command chain (constitution, specify, plan, tasks, implement, converge), extensions for bug-fixing and idea assessment; Windows listed as supported with Python 3.11+ and uv. — [spec-kit README](https://github.com/github/spec-kit)
- ruflo: orchestration layer (MCP server, router, hooks), queen-led swarm with consensus protocols, memory/vector search. README admits vector-search gains only appear above a crossover size and learning results depend on feedback quality. Windows: `npx ruflo@latest init` works in PowerShell/cmd; the curl|bash installer needs Git-Bash/WSL. — [ruflo README](https://github.com/ruvnet/ruflo)
- wshobson: agents are single-purpose specialists (e.g. python-development plugin = 3 agents, 16 skills); skills are reference material; commands are user-invoked workflows. Pensyve Cloud (an optional external entry) closed 1 Oct 2026. — [wshobson README](https://github.com/wshobson/agents)
- VoltAgent: install either as Claude Code plugin per category (`voltagent-*`) or by copying files into `.claude/agents/`; a one-shot `install-agents.sh` exists (a shell script, so on Windows use Git-Bash or copy files manually). — [VoltAgent README](https://github.com/VoltAgent/awesome-claude-code-subagents)
- Evidence of working: for the catalogues and platforms the only "evidence" found is star counts and self-reported benchmarks; no independent controlled evaluation of any of the seven was found.

### Inferences
- Star counts here are popularity, not proof of effectiveness; gstack (143k stars in under 9 months) and spec-kit are far more starred than their independently measured benefits justify. Treat them as sources of structure to copy.
- For a solo non-developer, the useful thing to copy is the pipeline shape (brief, build, review, check, deliver) and the contains-studio department split, not the volume of agents.
- BMAD's licence flag (README MIT vs API NOASSERTION) is a minor discrepancy worth checking if copying code; copying ideas is unaffected.

### Gaps
- Exact release versions and last-commit dates were not on the README pages; only API "pushed_at" was used (pushed_at can reflect branches, not just main).
- No evidence of independent third-party evaluation for BMAD, ruflo, SuperClaude, wshobson or VoltAgent.
- "Anything newer" beyond these: the searches surfaced only older catalogues; I did not find a distinct newer role-based team project with strong signals. Not exhaustively searched (search budget).

## 2. Has anyone published a setup that splits work between terminal, VS Code and desktop app specifically?

### Takeaway
No published setup was found that assigns specific roles to terminal vs VS Code vs desktop app. What exists is Anthropic's official guidance on what each surface is best at, and generic third-party "which one to use" articles.

### Cited Findings
- Anthropic's platform page says all surfaces run the same engine and can be mixed on the same project; configuration, project memory and MCP servers are shared across the local surfaces. CLI: terminal workflows, scripting, full feature set (scripting and the Agent SDK are CLI-only). Desktop: visual review, parallel sessions, managed setup, diff viewer, app preview. VS Code: working inside VS Code without a terminal, inline diffs. Web: long-running tasks that continue when you disconnect. Mobile: start and monitor tasks; Remote Control drives a local session from phone/browser. — [Claude Code docs: Platforms](https://code.claude.com/docs/en/platforms)
- The same page says Dispatch "is being retired and isn't available to new users", and Scheduled tasks can run from CLI, Desktop or cloud. — [Claude Code docs: Platforms](https://code.claude.com/docs/en/platforms)
- Third-party comparisons agree with the split (desktop for visual review and running several sessions; VS Code while editing; CLI for scripting/automation). One MindStudio article claims the desktop app lacks parallel execution, which conflicts with the official docs and is probably outdated. — search summary of [websitesetup.org](https://websitesetup.org/claude-code-app-vs-cli/), [MindStudio](https://www.mindstudio.ai/blog/claude-desktop-app-vs-terminal-agentic-work), contradicted by [official docs](https://code.claude.com/docs/en/platforms)
- Agent teams' split-pane display requires tmux or iTerm2, and the docs note tmux "traditionally works best on macOS"; the default in-process mode works in any terminal. — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)

### Inferences
- Because configuration, memory and MCP servers are shared, "which surface" is a convenience choice, not an agent-structure choice. Putting role-agents in the project's `.claude/agents/` and `CLAUDE.md` makes them available on every surface; a "terminal agent vs desktop agent" split is not needed.
- A sensible practical mapping for Windows 11: desktop app for daily multi-session work and visual review; CLI only for scripts/scheduled automations; VS Code only when a human wants to hand-edit code. This is my inference from the docs, not a published setup.

### Gaps
- No blog, repo or video found describing a role-per-surface setup. Arabic-language search returned only official docs; no Arabic practitioner write-ups on agent teams were found (search tool is US-only and limited).

## 3. How do experienced practitioners (including the Claude Code team) run parallel sessions and agents day to day?

### Takeaway
Claude Code's creator runs several parallel sessions himself (about 5 local plus 5-10 web), each isolated in its own checkout, starts in plan mode, keeps a shared CLAUDE.md of mistakes, and uses subagents only for small repeatable jobs (commit, PR, simplify, verify). The pattern is "few parallel sessions you supervise", not a standing company of many agents.

### Cited Findings
- Boris Cherny (Claude Code creator), as reported by InfoQ in Jan 2026: about five local terminal sessions plus 5-10 on the web; each local session uses its own git checkout (InfoQ says checkouts, not worktrees); about 10-20% of remote sessions are abandoned. — [InfoQ](https://www.infoq.com/news/2026/01/claude-code-creator-workflow); other write-ups say he uses worktrees ([GitHub mirror](https://github.com/onmyway133/blog/issues/1026)), so secondary sources conflict. This is dated (Jan 2026).
- Workflow: plan mode first and iterate until the plan is right, then auto-accept edits; a team CLAUDE.md in git (about 2.5k tokens at the time) recording mistakes to avoid; verification loop (tests or browser) said to improve results 2-3x; slash commands in `.claude/commands/` start subagents for commit, PR, simplify and verify. — [InfoQ](https://www.infoq.com/news/2026/01/claude-code-creator-workflow)
- Throughput figures vary across secondary sources (20-30 PRs/day vs 50-100 per week); treat as unreliable. — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny?open=false), [DEV](https://dev.to/lassiecoder/how-claude-codes-creator-ships-50-100-prs-per-week-4oeo)
- Anthropic's multi-agent research system (orchestrator-worker, lead spawns 3-5 subagents in parallel) beat a single Opus 4 agent by 90.2% on an internal research eval but used about 15x more tokens than chat, so it suits high-value tasks. Dated (June 2025) and for research, not content production. — [Anthropic engineering](https://www.anthropic.com/engineering/multi-agent-research-system) via search summary
- Official built-ins: Explore, Plan, general-purpose subagents need no setup; subagents are Markdown files in `.claude/agents/` (project) or `~/.claude/agents/` (user); delegation depends on the `description` field, so write it specific and action-oriented. — [Subagents docs](https://code.claude.com/docs/en/subagents) (via search summary)
- Agent teams (separate coordinating sessions with a shared task list and mailbox) are experimental and disabled by default (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`); known limits: no session resumption for in-process teammates, task status can lag, one team per session, no nested teams. Docs advise starting with research/review tasks and say a single session or subagents are better for sequential or same-file work. — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)

### Inferences
- The practitioner reality is "one human supervising 2-5 sessions", with specialisation done through reusable commands/skills and a good CLAUDE.md rather than a large permanent org chart.
- For a solo owner, git-based isolation (worktrees or separate folders) matters less than keeping each session on separate files/folders.

### Gaps
- Boris Cherny's original posts were not read directly; figures come from InfoQ and secondary summaries.
- No first-hand data on non-developer solo operators running parallel sessions was found.

## 4. How many agents do practitioners find useful? Evidence for and against large teams (10+) vs small ones (3 to 5)

### Takeaway
The best-sourced guidance favours small: Anthropic's docs say start with 3-5 teammates, Anthropic's Applied AI team found a single agent with skills often beat a subagent design, and practitioner pruning reports end at 3 to 12 agents from 100+. Large swarms are supported mainly by projects' own marketing.

### Cited Findings
- Anthropic agent-teams docs: "Start with 3-5 teammates for most workflows"; three focused teammates often outperform five scattered ones; token cost scales linearly; for sequential tasks, same-file edits or many dependencies, use one session or subagents. — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)
- Anthropic (22 Oct 2026): a single agent with skills "frequently outperformed" both a one-prompt design and a subagent design, often with lower cost and latency; one customer's single loop ran about 2x faster than its multi-agent harness. Symptoms of over-splitting: subagent sprawl, inconsistent brand voice, added latency, "architectures that mirror the org chart". Keep subagents for context-bloat, true parallelism, or conflicting instructions. Caveats: observations from enterprise deployments, not a controlled benchmark; written about Claude Platform agents, not Claude Code specifically; the 2x is one customer. — [Anthropic: when to fold subagents](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop); coverage: [The Decoder](https://the-decoder.com/anthropic-says-one-ai-agent-beats-many-subagents-now-that-models-can-handle-complexity-alone/)
- Same Anthropic article: tool choice degrades past roughly 30-50 tool definitions in a prompt. — [Anthropic](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
- Thoughtworks' Rahul Garg on Martin Fowler's site (16 Jul 2026): single-incident exploratory case; resulting rule of 2-4 agents per wave, with 5+ prompting a check whether tasks can be merged; problems included two agents needing the same orientation, a `git stash` clobbering others' work, and status polling pulling tens of thousands of tokens into the main thread. Tuned to Sonnet 5, untested elsewhere. — [The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)
- A practitioner who built 100 subagents kept 12 (cut about 80%), recommends starting with three (code-reviewer, test-runner, debugger); failures: agents defined by job title rather than context isolation sat unused, overlapping descriptions confused routing, over-broad tool access, long persona prompts wasting tokens, language specialists rarely triggered. Single-author anecdote. — [DEV: 100 subagents, 12 survive](https://dev.to/suraj_khaitan_f893c243958/i-built-100-claude-code-subagents-these-are-the-12-that-actually-earn-their-context-3b9b)
- Other anecdotes (not independently read in full): a Substack post cutting 11 agents to 3 ("bottleneck is coordination"), a post arguing "a zoo of 100 agents triggers less reliably than a sharp set of 10", a post recommending specialist instructions in CLAUDE.md instead. — search summary of [Red Monday](https://informationtechnologymatters.substack.com/p/red-monday), [DEV](https://dev.to/maximusft/you-probably-dont-need-multi-agents-83a), [Level Up](https://levelup.gitconnected.com/should-you-use-multiple-claude-code-agents-mostly-no-heres-why-656d9ff33c80)
- Evidence for larger teams: one engineer reports 10+ subagents working on larger projects with each kept under 300 lines (anecdote); Anthropic's research system used 3-5 parallel subagents per query and got a 90% gain on research tasks; ruflo and wshobson ship 98-199 agents, but their performance claims are self-published. — [search summary](https://dev.to/atul_joshi_f/how-not-to-use-sub-agents-1p38), [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system), [ruflo README](https://github.com/ruvnet/ruflo)
- Cost: parallel subagents/teams raise token spend quickly; agent teams "use significantly more tokens". — [Agent teams docs](https://code.claude.com/docs/en/agent-teams)

### Inferences
- No controlled study compares 3-5 vs 10+ agents for Claude Code; the case for small is consistent across Anthropic's docs, one Anthropic engineering post, and several practitioner reports, but it is still mostly anecdote plus vendor guidance.
- Org-chart-style splitting (one agent per job title) is the specific failure pattern named by both Anthropic and practitioners; splitting by context isolation (reviewer, test runner, researcher) or by genuinely independent parallel work is what survives.
- Model strength shifts the optimum toward fewer agents over time (Anthropic says its guidance will change as models improve), so any number is dated.

### Gaps
- No independent benchmark of 10+ agent setups for non-coding work (content, design).
- Several practitioner posts were seen only as search summaries (member-only or not fetched).

## 5. Which structure suits a solo owner who makes content, websites, automations and brand designs, and is not a professional developer?

### Takeaway
Copy the shape, not the size: one main session as "owner/producer", 3-5 reusable specialist roles defined as skills or subagents, a mandatory independent reviewer/checker at the end, and a shared brand file. No source covers this exact profile, so this is a synthesis (inference), anchored on Anthropic's 3-5 guidance and the surviving-agents evidence.

### Cited Findings
- Marketing-oriented guidance: start with 2-3 skills for common workflows, add subagents for parallel research, use commands for repeatable tasks such as content briefs; example parallel workers are a content auditor, SEO analyzer and readability checker. — search summary of [Claude Code subagents for marketers](https://yfx-m0vk8-commit-01b7ffd.kinsta.page/blog/claude-code-agentic-workflows-marketing-guide) (low-authority source)
- The closest ready-made non-developer template is contains-studio/agents (design: brand-guardian, ui-designer, ux-researcher, visual-storyteller; marketing: content-creator, growth-hacker; testing; studio operations; project management: studio-producer). It has no stated licence, 10 commits, no handoff protocol. — [contains-studio/agents](https://github.com/contains-studio/agents)
- BMAD has a "Creative Director" optional module and gstack has a design-review pack, but both are oriented around software delivery. — [BMAD](https://github.com/bmad-code-org/BMAD-METHOD), [gstack](https://github.com/garrytan/gstack)
- Official guidance: write single-responsibility agents with specific action-oriented descriptions; enforce read-only tools for reviewers; hooks matter more than tool allowlists for shell-enabled agents (a commenter's point that a "read-only" agent with Bash can still mutate). — [Subagents docs](https://code.claude.com/docs/en/subagents), [DEV comment thread](https://dev.to/suraj_khaitan_f893c243958/i-built-100-claude-code-subagents-these-are-the-12-that-actually-earn-their-context-3b9b)
- Windows 11 workability: Claude Code agents/skills are plain Markdown files, so they are Windows-safe; spec-kit lists Windows support; ruflo works via `npx` in PowerShell; gstack needs Node, Git and Bun and its guard covers PowerShell; agent-team split panes need tmux/iTerm2 (not native Windows), but the in-process mode works in any terminal. — [spec-kit](https://github.com/github/spec-kit), [ruflo](https://github.com/ruvnet/ruflo), [gstack](https://github.com/garrytan/gstack), [Agent teams docs](https://code.claude.com/docs/en/agent-teams)

### Inferences (proposed structure, my synthesis)
- Roles (keep to about 5): (1) Producer/Brief-writer (the main session, owns the request and the brand file); (2) Content writer; (3) Designer/brand guardian (checks every output against the brand file); (4) Builder (websites and automations); (5) Reviewer/QA (read-only, runs last, checks against the brief and a checklist). Optionally a Researcher as a sixth, used for parallel research only.
- Handoff: a written brief file in, a deliverable file out, at each step (the pattern shared by BMAD tickets and gstack's design-doc-feeds-next-stage), with the reviewer as the gate before anything is published. Run one or two sessions at a time; use separate folders per job to avoid file collisions (Fowler article's overlapping-file lesson).
- Prefer skills (procedures) over many persona agents; use subagents where context isolation helps (research, review). Do not enable experimental agent teams for this work; Anthropic's docs steer routine tasks to a single session.
- Do not install large catalogues wholesale; at most read contains-studio or VoltAgent role prompts and adapt a handful. Catalogue maintainers disclaim security/correctness, and plugin code runs with your permissions.

### Gaps
- No evidence found of a solo non-developer successfully running this kind of team with measured results; the proposed structure is untested.
- No licence information for contains-studio, so adapting its text carries legal uncertainty; write your own prompts inspired by the role list instead.
