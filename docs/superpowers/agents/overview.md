# How the work was organised

This describes how Claude Code built the categories (Animals, Feelings, Things, Actions) from 25 December 2026 on.
State: 29 December 2026, all 446 items are in the app. The exact prompts are in [prompts.md](prompts.md).

## Levels

There are two levels below the owner. Agents never start other agents; the rules forbid it and the logs show none.

| Level | Who | Does |
| --- | --- | --- |
| Owner | You | Decides what is built, answers open questions, tries the app |
| Coordinator | The main Claude Code session, Claude Opus 5.6 | Plans, writes prompts and rules, chooses models, looks at every picture sheet, rules on doubts, keeps the ledger, reports to the owner |
| Agents | 143 agents, each started for one task | Draw, write code, review, or test on Android; hand back a short report |

The owner asked for this split on 25 December: delegate to competent agents, and only coordinate.
Exceptions: the coordinator made a few small fixes in texts and on the play screen itself (for example `bdd9d0e`, `551285a`, `c9fe20a`) and wrote the README and these pages.

## Roles

| Role | Task names | Works on | May change |
| --- | --- | --- | --- |
| Planner | pilot plan | Turns the approved design into tasks | The plan |
| App developer | Tasks 1-4, 5b, 14; A1 | Kotlin and Gradle | Its own code files |
| Writer | W1 | Names, sentences, noises, colours in English and Spanish | The word list |
| Artist | M (menu), N and FN (animals), F (feelings), C (actions), T and R1-R2 (things) | Drawing and animating in AniCraft | Its drawings, exports, and their catalog and text lines |
| Reviewer | R + the batch, for example RF2 | Finds faults in a fixed commit | Nothing |
| Android tester | Task 13b; RA1-RA7 | The app on its own virtual watch | Nothing |

One review, RT1, also included the Android run.

## Models

| Model | Agents | Used for |
| --- | --- | --- |
| Claude Opus 5.6 | 82 | Children (feelings, actions), the first of every new kind, app design work, reviews of the children; from 28 December also the things, because too many had to be drawn again |
| Claude Sonnet 5.6 | 61 | Animals and things once an Opus agent had written a working recipe, wording, their reviews, later Android runs |

No agent was given a special effort level or an isolated worktree through the Agent tool. Testers made their own temporary worktree where they needed one.

## What runs at the same time

- **Art: one agent at a time.** AniCraft has one open document, shared by everybody.
- **Reviews, wording, app code and Android runs** go on beside it.
- Reviewers use their own browser, because the artist holds AniCraft and the shared browser.

## The cycle for each batch

1. The coordinator sends an artist the findings of the last review and 3-11 new items.
2. The artist repairs, draws, exports, checks all 90 frames, runs the unit tests and commits item by item.
3. The coordinator looks at the picture sheet and passes on its doubts.
4. A fresh reviewer judges the exported files. It is told to treat the artist's report as unproven.
5. The coordinator decides which findings count, writes them to a findings file, and adds lasting lessons to the rules.
6. The next artist starts with that file. After several batches, a tester checks everything on Android.

After a usage limit, the same agent is resumed with a message, so it keeps its memory of the task.

## How a prompt is built

1. Task name and goal in one sentence.
2. What to read first: rules, recipe, last findings, word list, example pictures.
3. What it may use and who else is working.
4. Repairs first, then the new items, each with what it must not be confused with.
5. Limits: size, bytes, frames, loop.
6. What to commit, what to leave alone.
7. The form of the report, always including what was **not** checked.

## Skills, agents and tools

**Newly made: no skills and no agent types.** What was written instead are rule files, reports with drawing recipes, and prompts. The rule files are at the end of [prompts.md](prompts.md).

| Reused | Kind | Where |
| --- | --- | --- |
| `superpowers:brainstorming` | Skill | Coordinator, design of the categories |
| `superpowers:writing-plans` | Skill | Coordinator, pilot plan |
| `superpowers:subagent-driven-development` | Skill | Coordinator; source of the "one agent per task, then a fresh reviewer" cycle |
| `superpowers:using-superpowers`, `ponytail` | Loaded by plugins at session start | Coordinator |
| `general-purpose` | Built-in agent type | All 143 agents |
| AniCraft | MCP server | All drawing and animation |
| Playwright | MCP server (plugin) | Artists, to look at the exported files |

The agents themselves loaded no skills.

## Where things are kept

| What | Where | In git |
| --- | --- | --- |
| Design and plans | `docs/superpowers/specs/`, `docs/superpowers/plans/` | Yes |
| These two documents | `docs/superpowers/agents/` | Yes |
| Drawings that can be edited | `tools/anicraft/shared/` | Yes |
| Ledger, reports, findings, picture sheets | `.superpowers/sdd/` | No |

`prompts.md` ends with the last Android run, RA7, on 29 December.
