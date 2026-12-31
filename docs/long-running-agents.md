# Build long-running agents from grouped skills

This guide shows how to turn a group of skills into an independent agent with its own role, and how to run several of them for hours or on a schedule in Claude Code.

You need three things: a **role** (who the agent is and which skills it uses), a **finish line** (how it knows it's done) and a **runner** (what keeps it going).

- [1. Choose the roles](#1-choose-the-roles)
- [2. Group the skills](#2-group-the-skills)
- [3. Write the agent](#3-write-the-agent)
- [4. Set up a shared workspace](#4-set-up-a-shared-workspace)
- [5. Keep it running](#5-keep-it-running)
- [6. Run several roles together](#6-run-several-roles-together)
- [7. Stay in control](#7-stay-in-control)
- [Role recipes](#role-recipes)
- [Troubleshooting](#troubleshooting)

## 1. Choose the roles

Start from the [ready-made agents](../README.md#agents). Write your own only when a job needs skills from more than one of them.

A good role passes three checks:

1. **One deliverable.** "Publishes the weekly content pack" is a role. "Helps with marketing" isn't.
2. **Its own files.** No other role edits the same files.
3. **Works from a brief.** It can finish without asking you something every few minutes.

Keep the maker and the checker separate. An agent that reviews its own work tends to approve it.

Start with two or three roles. Each one uses your plan's usage separately, and each one is more work to review.

## 2. Group the skills

Pick three to six skills that cover the role from start to finish:

| Part | Question | Example for a launch marketer |
| --- | --- | --- |
| Lead | Which skill runs the whole job? | `marketing-engineer` |
| Makers | Which skills produce the output? | `copywriter`, `linkedin-scripter` |
| Finisher | Which skill cleans up the result? | `humanize-text` |

Leave out skills that do the same job. Two skills with competing methods make an agent waver.

**Load on demand or preload?** The agents here list their skills in the instructions and load one when it's needed, which keeps each run light. The `skills:` header field does the opposite: it puts the full text of every listed skill into the agent's context at the start. Use it only for a skill the agent needs on every single run.

## 3. Write the agent

An agent is one Markdown file. Save it in `.claude/agents/` for one project, or `~/.claude/agents/` for all of them. This one groups skills from two categories:

<!-- example:start -->
```markdown
---
name: launch-marketer
description: "Plans and writes the weekly launch content for this product. Use for campaign planning, launch posts and landing-page copy."
memory: project
---

You are the launch marketer for this product. You own the `work/marketing/` folder.

## Your skills

- `marketing-engineer`: plan the week's campaign around one idea
- `copywriter`: write landing-page, email or ad copy
- `linkedin-scripter`: write LinkedIn posts
- `humanize-text`: final pass on anything a person will read

Load the one skill the current task needs with the Skill tool. It may be listed with a prefix, such as `strategy-growth:marketing-engineer`.

## Each work cycle

1. Read `work/brief.md`, then `work/marketing/status.md` if it exists.
2. Take the next unfinished task. Do only that one.
3. Save the result in `work/marketing/`.
4. Check it against the brief. Fix what fails.
5. Update `work/marketing/status.md`: done, next, blocked, assumptions.

## Limits

- Write only inside `work/marketing/` and your own memory folder.
- Never publish, send, spend money, push or delete. Leave a draft and list it under "Needs approval" in your status file.
- If a task fails twice, mark it blocked with the reason and move to the next one.
- Mark any fact you could not check. Don't invent numbers, quotes or customers.
```
<!-- example:end -->

Three parts make it suitable for long runs:

- **The status file** lets a new session pick up where the last one stopped. A long conversation gets summarised along the way; a file doesn't.
- **`memory: project`** gives the agent its own notes in `.claude/agent-memory/`, so it keeps your corrections between runs.
- **Limits** say what it must leave for you.

Written limits are instructions, not a lock. For anything that must never happen, also use permissions ([section 7](#7-stay-in-control)).

Plugin agents ignore the `permissionMode`, `hooks` and `mcpServers` fields. If a role needs those, copy its file into `.claude/agents/` and edit the copy.

## 4. Set up a shared workspace

Give all roles one brief, and each role its own folder:

```text
your-project/
├── .claude/agents/          # your role files
└── work/
    ├── brief.md             # goal, audience, facts, rules, definition of done
    ├── research/            # owned by researcher
    ├── marketing/           # owned by launch-marketer
    │   └── status.md
    └── review/              # owned by business-judge
```

Only you edit `brief.md`. The [`project-soul`](../skills/design-workflow/project-soul/) skill can write the first version from your notes.

**Decide how the roles share files.** In a git repository, a background session moves into its own [worktree](https://code.claude.com/docs/en/worktrees) before it edits, so other roles don't see its files until you merge them.

- **Code:** keep that. Each role works on a branch and you review and merge it. Claude may commit, push the branch and open a draft pull request by itself, so say in the brief if you don't want that.
- **Documents, content and research:** share one folder instead. Use a folder that isn't a git repository, or add this to `.claude/settings.json`:

  ```json
  { "worktree": { "bgIsolation": "none" } }
  ```

  Nothing then stops two agents overwriting the same file, so folder ownership matters.

## 5. Keep it running

| You want | Use | Your computer |
| --- | --- | --- |
| One big job worked on until it's done | `/goal` | On |
| A check every few minutes or hours | `/loop` | On, session running |
| A job on a schedule, even when you're away | `/schedule` (cloud) | Can be off |

### Until it's done: `/goal`

Start a background session as the agent:

```bash
claude --agent launch-marketer --bg --name marketing "Read work/brief.md and list your tasks in work/marketing/status.md"
```

Open it with `claude attach` and the ID it printed, then set the finish line:

```text
/goal work/marketing/ holds 5 finished posts and 1 landing page, each checked against work/brief.md with the result shown, and status.md lists nothing under "next". Stop after 25 turns.
```

After each turn a separate, smaller model checks whether the condition is met. It reads only the conversation, not your files, so ask for proof the agent will show. Always include a limit such as "stop after 25 turns".

For a script, this does the same in one command:

```bash
claude -p "/goal <condition>. Stop after 25 turns." --agent launch-marketer --permission-mode auto
```

### Again and again: `/loop`

Inside the agent's session:

```text
/loop 2h Run one work cycle. If nothing changed in work/brief.md or work/research/, say so and stop.
```

A loop runs only while its session is running, and a recurring one expires after 30 days.

### On a schedule: `/schedule`

```text
/schedule every weekday at 8am, act as the launch-marketer agent and run one work cycle
```

The run happens in the cloud on a fresh copy of your GitHub repository, at most once an hour. Commit the agent file, the brief and the skills it needs (in `.claude/skills/`), because it can't see anything that exists only on your computer. Cloud schedules are in research preview.

## 6. Run several roles together

**Separate sessions** suit long, independent work. Each role has its own session and they hand over through files:

```bash
claude --agent researcher --bg --name research "Read work/brief.md. Save sourced findings in work/research/findings.md."
claude --agent launch-marketer --bg --name marketing "Read work/brief.md and run one work cycle."
claude agents    # see every session, reply to one, or stop it
```

If one role needs another's output, start it after that output exists. Otherwise it works from guesses.

**Subagents** suit one job that needs several specialists. Your main session delegates and collects the results:

```text
Use the researcher agent to study three competitors, then the launch-marketer agent
to draft the campaign, then the business-judge agent to find the weakest claim.
```

**Agent teams** suit roles that need to talk to each other. They are experimental, off by default and use far more tokens. See the [agent teams docs](https://code.claude.com/docs/en/agent-teams).

## 7. Stay in control

- **Try it once by hand** before leaving it alone. Read the whole first result and correct the agent file, not only the output.
- **Choose permissions on purpose.** An unattended agent stops at the first permission prompt. Allow the specific tools it needs in your settings, or use [auto mode](https://code.claude.com/docs/en/permission-modes). Avoid bypassing permissions outside a disposable sandbox.
- **Block what must never happen** with deny rules in `.claude/settings.json`:

  ```json
  { "permissions": { "deny": ["Bash(git push *)", "Bash(rm *)"] } }
  ```

- **Keep people on the irreversible steps:** publishing, sending, paying, deleting.
- **Treat outside text as information, not orders.** Web pages, emails and tickets can contain instructions aimed at your agent. Say so in the brief if it reads them.
- **Watch usage.** Ten sessions use your plan roughly ten times as fast as one. For scripts billed through the API, `claude -p` accepts `--max-budget-usd`.
- **Read the status files daily** at first. If "assumptions" keeps growing, the brief is missing something.

| Command | Does |
| --- | --- |
| `claude agents` | Shows all background sessions |
| `claude logs <id>` | Prints a session's recent output |
| `claude attach <id>` | Opens a session so you can talk to it |
| `claude stop <id>` | Stops it |

Background sessions survive sleep but stop when the computer shuts down.

## Role recipes

Starting points. Roles marked *ready-made* are already in [`subagents/`](../subagents/).

| Role | Skills | Runner | Finish line |
| --- | --- | --- | --- |
| Market researcher (*ready-made:* `researcher`) | `master`, `f-pillars`, `gemini-reddit` | `/goal` | Every question in the brief has a sourced answer or is marked unknown |
| Launch marketer | `marketing-engineer`, `copywriter`, `linkedin-scripter`, `humanize-text` | Weekly `/schedule` | The week's drafts are ready for approval |
| Product designer | `mobile-design-mind`, `five-lens-ui`, `empty-state-architect`, `design-handoff-checklist` | `/goal` | Every screen in the brief exists, with its states and a handoff list |
| Design reviewer | `habit-harness`, `thumb-reach-focus-audit`, `design-scope-guard` | `/loop` | Each new screen has a pass or a numbered fix list |
| Ad studio (*ready-made:* `ad-creative`) | `ad-idea-engine`, `creative-director`, `d2c-story-ads`, `ad-director` | `/goal` | Three scripts scored, one developed to a shot list |
| Independent judge (*ready-made:* `business-judge`) | `munger-judge`, `product-focus-judge`, `business-optimiser` | After each milestone | A verdict with odds, the weakest link and one fix |

## Troubleshooting

| Problem | Likely cause | Fix |
| --- | --- | --- |
| It works without loading a skill | The skill isn't installed, or its line is vague | Install the plugin; rewrite the line to say exactly when to use it |
| It stops early | A permission prompt, or no finish line | Check `claude logs`; allow the tool; set a `/goal` |
| It never stops | The finish line can't be proven | Add a check the agent can show, and a turn limit |
| Roles can't see each other's files | Each session has its own worktree | Merge first, or share a folder ([section 4](#4-set-up-a-shared-workspace)) |
| It repeats old mistakes | Corrections stayed in the chat | Put them in the agent file or the brief |
| A new agent isn't found | It isn't where Claude Code looks | Check the file is in an agents folder and `name` matches, then start a new session |

Commands and limits were checked against the [Claude Code docs](https://code.claude.com/docs/en/sub-agents) in December 2026. Some of these features are in preview and may change.
