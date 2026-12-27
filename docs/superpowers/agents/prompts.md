# Agent prompts, word for word

Taken from the session logs. Only the local folder names were replaced, by `<repo>` and `<home>`.
Every agent is of the built-in type `general-purpose`. How the work was organised is in [overview.md](overview.md).

Times are UTC. Follow-up messages went to an agent that had already run and kept its memory of the task.

## Index

**Session 1: the pilot (25-26 December 2026)**

| No. | Task | Model | Follow-ups |
| --- | --- | --- | --- |
| 1 | Builder check of design | Opus (inherited) |  |
| 2 | Write pilot implementation plan | Opus |  |
| 3 | Implement Task 1: silent noise | Sonnet |  |
| 4 | Review Task 1 (spec + quality) | Sonnet |  |
| 5 | Implement Task 2: catalog categories | Sonnet |  |
| 6 | Review Task 2 (spec + quality) | Sonnet |  |
| 7 | Implement Task 3: count per category | Sonnet |  |
| 8 | Review Task 3 (spec + quality) | Sonnet |  |
| 9 | Implement Task 4: category menu | Sonnet |  |
| 10 | Review Task 4 (spec + quality) | Sonnet |  |
| 11 | Implement Task 5: girl and happy | Opus | 1 |
| 12 | Review Task 5 (art + spec) | Opus | 1 |
| 13 | Measure playback by file size | Opus |  |
| 14 | Implement Task 5b: playback fixes | Opus | 1 |
| 15 | Review Task 5b (spec + quality) | Sonnet |  |
| 16 | Implement Task 6: boy and sad | Opus | 1 |
| 17 | Review Task 6 (art + spec) | Opus | 1 |
| 18 | Implement Task 7: angry | Opus | 1 |
| 19 | Review Task 7 (art + spec) | Opus |  |
| 20 | Implement Task 8: scared | Opus |  |
| 21 | Review Task 8 (art + spec) | Opus |  |
| 22 | Implement Task 9: surprised | Opus |  |
| 23 | Review Task 9 (art + spec) | Opus |  |
| 24 | Implement Task 10: shy | Opus | 1 |
| 25 | Review Task 10 (art + spec) | Opus | 1 |
| 26 | Implement Task 11: cry | Opus |  |
| 27 | Review Task 11 (art + spec) | Opus |  |
| 28 | Implement Task 12: smile | Opus | 1 |
| 29 | Review Task 12 (art + spec) | Opus |  |
| 30 | Polish pass over the pilot scenes | Opus | 1 |
| 31 | Review the polish pass | Opus | 1 |
| 32 | Task 13a: README and small fixes | Sonnet | 1 |
| 33 | Review Task 13a (code + README) | Sonnet | 1 |
| 34 | Task 13b: check on virtual watch | Opus |  |
| 35 | Task 14: fix stuck poses on Android | Opus | 3 |
| 36 | Review Task 14 (playback fix) | Opus |  |
| 37 | Review Task 15 (smile portrait) | Opus |  |
| 38 | Final review of the whole branch | Opus | 2 |
| 39 | Fix wave after the final review | Opus |  |

**Session 2: the full build (from 26 December 2026)**

| No. | Task | Model | Follow-ups |
| --- | --- | --- | --- |
| 40 | A1 menu and app changes | Opus | 3 |
| 41 | W1 wording for 318 items | Sonnet |  |
| 42 | M1 menu icon animations | Opus |  |
| 43 | N1 first five new animals | Opus |  |
| 44 | Review A1 and check on own AVD | Opus |  |
| 45 | Review of N1 animals | Sonnet |  |
| 46 | T1 first ten things | Opus |  |
| 47 | N2 five more animals | Sonnet |  |
| 48 | Review T1, run new art on Android | Sonnet |  |
| 49 | N3 five more animals | Sonnet |  |
| 50 | N4 five more animals | Sonnet |  |
| 51 | Review of N2 and N3 animals | Sonnet |  |
| 52 | Fix round for the new animals | Sonnet |  |
| 53 | Review of N4 animals | Sonnet |  |
| 54 | N5 five more animals | Sonnet |  |
| 55 | N6 repairs and last five animals | Sonnet |  |
| 56 | F1 five feelings | Opus |  |
| 57 | Review of N5 and N6 animals | Sonnet |  |
| 58 | FN2 last animal repairs | Sonnet |  |
| 59 | Review of F1 feelings | Opus |  |
| 60 | F2 repairs and five feelings | Opus | 1 |
| 61 | Android run of new animals and feelings | Sonnet | 1 |
| 62 | T2 food things and touch-ups | Sonnet |  |
| 63 | Review of F2 feelings | Opus |  |
| 64 | F3 repairs and five feelings | Opus |  |
| 65 | T3 household things | Sonnet |  |
| 66 | Review of F3 feelings | Opus |  |
| 67 | Feelings repairs and first actions | Opus |  |
| 68 | Review of T2 and T3 things | Sonnet |  |
| 69 | T4 things repairs and vehicles | Sonnet |  |
| 70 | Review of C1 actions and repairs | Opus |  |
| 71 | C2 side-view fixes and five actions | Opus | 1 |
| 72 | Review of T4 vehicles and repairs | Sonnet | 1 |
| 73 | T5 repairs and clothes | Sonnet |  |
| 74 | Review of C2 actions | Opus |  |
| 75 | Android run of feelings, actions, things | Sonnet |  |
| 76 | F4 pigtail and five feelings | Opus |  |
| 77 | T6 toys | Sonnet |  |
| 78 | Review of F4 feelings | Opus |  |
| 79 | C3 feelings fixes and five actions | Opus |  |
| 80 | Review of T5 and T6 things | Sonnet |  |
| 81 | T7 repairs and kitchen things | Sonnet | 1 |
| 82 | Review of C3 actions | Opus |  |

## Session 1: the pilot (25-26 December 2026)

### 1. Builder check of design

Opus (inherited), started 2026-12-25 21:17

```text
You are a talented software engineer who also does 2D character animation. You've been handed a design document and asked to put together a plan to build what it describes. You will not be able to talk to the person who wrote it.

Read <repo>\docs\superpowers\specs\2026-12-25-categories-design.md. You may read the repository at <repo> to answer your own questions. This is read-only: do not change any files and do not run AniCraft commands that write.

Report only the questions you'd still need answered before you could plan this well: places where you'd have to guess and a wrong guess would matter. For each, give the question and why the answer changes the plan. Rank them by importance. Also report any statement in the document that the repository contradicts.

Skip anything the document explicitly leaves to the builder, and anything you could reasonably decide yourself. Skip nitpicks about wording.

If nothing important is left, say "nothing important left".
```

### 2. Write pilot implementation plan

Opus, started 2026-12-25 21:24

```text
Write the implementation plan for the PILOT of an approved design. You write one file, the plan. Do not implement anything, do not commit, and do not start other agents.

Repository: <repo> (branch Alternate, Windows, Git Bash and PowerShell). It is a Kotlin/Compose Wear OS toy, "Tap a Critter", for young children.

Read first:
- The approved spec, which is the authority: docs\superpowers\specs\2026-12-25-categories-design.md
- How to write the plan: <home>\.claude\plugins\cache\claude-plugins-official\superpowers\7.0.2\skills\writing-plans\SKILL.md. Follow its format (header, Global Constraints, Review Focus, tasks with Files / Interfaces / steps) and its self-review. Skip its "Execution Handoff": the coordinator handles that with the user.

Scope: "Order of work" step 1 only: the app changes, the girl and boy master parts, six feelings (happy, sad, angry, scared, surprised, shy) and the actions cry and smile. The other feelings, the other actions and all Things are out of scope, since the owner must approve the faces on a watch first. The code must still support Things (A-Z sorting with accents ignored in the chosen language, own item count, hidden from the menu while empty), and that must be testable with an empty Things catalog.

Write it to: docs\superpowers\plans\2026-12-25-categories-pilot.md

Who executes it: fresh agents, one task at a time, each seeing only its own task plus Global Constraints. So put exact paths, names, signatures, test names and assertions in each task.

Code facts already found (check line numbers yourself), under app\src\main\java\com\example\crittertap:
- data\CritterCatalog.kt has 120 animals built by critter(id, accent, soundRes) with asset path "animations/$id.json". CritterTexts looks wording up by id, per language. The spec has new ids carry the category, such as "feelings/happy", so asset paths and text lookup work unchanged.
- settings\SettingsRepository.kt stores one catalog_size preference, clamped with coerceIn(MIN_CATALOG_SIZE = 10, size). coerceIn throws when a category has fewer than 10 items, which the pilot will hit. The saved catalog_size value must carry over to Animals.
- audio\CritterVoice.kt: say() and replay() both queue a silence and text.noise when soundRes is null. With an empty noise, neither may be queued.
- ui\PlayViewModel.kt takes CritterCatalog.all.take(catalogSize). It is made in ui\CritterApp.kt, which also holds the routes. ui\MenuScreen.kt has the Play button; ui\SettingsScreen.kt has CatalogSizeRow.
- Other users of the catalog, texts or size: the unit tests in app\src\test, app\src\androidTest\...\PlayScreenTest.kt, and tools\wire_sounds.py, which edits CritterCatalog.kt by pattern, so animal entries must keep their form.
- Test and build: .\gradlew.bat :app:testDebugUnitTest and :app:assembleDebug.

AniCraft facts (version 0.3.0, reached through MCP tools named mcp__anicraft__anicraft_commands, _document, _run, _run_script, _render; load them with ToolSearch):
- New art is made with MCP commands only. No Python or other drawing scripts, and no hand edits to exported JSON.
- The server holds ONE open document, shared by every agent in this session. Art tasks therefore run strictly one at a time, and nothing else may use AniCraft while one runs. State this in Global Constraints.
- It can read and write only inside this repository. Document frames are 0-based.
- Tested: scenes in one document share library symbols; file.export_lottie with from/to in movie frames (scenes laid end to end) exports one scene alone.
- Tested: motion inside a moving symbol is baked per frame and makes files huge (existing animals export at 534-637 kB, against 49-63 kB in the app). One plain motion tween exported at 1.5 kB with no baking. Parented layers bake transforms only (5.9 kB for 3 layers x 25 frames), so roughly 21 moving layers fit in the spec's 150 kB limit. Not tested: bones, and a full child.
- Commands that look useful: draw.*, modify.convert_to_symbol, library.*, element.swap_symbol, layer.set_parent, bone.*, motion.set_key (needs property and value, one property per call), motion.set_ease, scene.new, scene.duplicate, file.save_as, file.export_lottie. Commands that replace a file need "confirm": true; allow that only for files this plan creates.
- You may call anicraft_commands and anicraft_document (read-only) to confirm names and params. Report in your reply whether those tools work for you, because the art tasks depend on subagents having them. Do not run anything that changes the open document or writes a file.

Shape the art work like this:
- The first art task rigs, animates, exports and measures ONE child in one scene, comparing parented layers with bones, before anything else is drawn. Its result is a recorded rig decision, with the measured size, that later art tasks follow. Define what happens if it goes over 150 kB.
- Say how each scene is checked: rendered at several frames on black, looked at against the spec's description of that feeling, and looked at again from the exported file. Sad and cry, and happy and smile, are compared side by side.
- A scene's catalog entry and wording are added only when its exported file exists. Decide how code tasks stay green before the art exists, and say so in the plan.
- Children alternate girl, boy down the spec's full lists. Work out who gets each pilot item from its position in the full list, and make the Spanish adjectives agree.
- Write the exact English and Spanish label, description and noise (possibly empty) for the eight items in the plan, in the style of the existing CritterTexts entries.

Working tree: the owner has uncommitted work in README.md, gradle\libs.versions.toml, several files under tools\, plus untracked taskfile.yaml, tools\anicraft\ and tools\anicraft_*.py. Tasks must not revert, reformat or stage any of it, except that README.md gets an added section. The owner has not yet agreed to commits, so in place of commit steps, end each task with "Record changed files", listing the exact paths it touched. A final task covers the README section, the full test run and the debug build. Checking on a real watch belongs to the owner: list what they should look at.

Reply with: the plan's path, the task list in one line each, whether the AniCraft tools worked for you, any place where the spec and the code conflict and how the plan resolves it, and anything you could not verify.
```

### 3. Implement Task 1: silent noise

Sonnet, started 2026-12-25 22:00

```text
You are implementing Task 1: An empty noise is silence.

Read first, they are your requirements with the exact values to use verbatim:
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-1-brief.md
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md (scope, working-tree and test rules; the Art part does not concern you)

Context: a Kotlin Wear OS toy for children gains new categories. Some new items have no sound, so their noise is an empty string and the watch must say the words, then nothing. This is the first task; nothing depends on earlier work.

Work from <repo>, on branch categories-pilot. The owner has uncommitted work in this checkout: leave it alone. If something in the brief is unclear or wrong, stop and report NEEDS_CONTEXT rather than guess.

Your job: follow the brief's steps in order (failing tests first), run the full unit tests once at the end, read your own diff, then commit only the files in the brief's last step, staged by name. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks your diff afterwards, and you may be resumed with findings.

Write a full report to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-1-report.md: what you did, the failing run (command, key output, why it failed), the passing run (command, key output), files changed, self-review findings, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, a one-line test summary, concerns, and the report path.
```

### 4. Review Task 1 (spec + quality)

Sonnet, started 2026-12-25 22:02

```text
You are reviewing one task's implementation: first whether it matches its requirements, then whether it is well built. This is a task-scoped gate; a whole-branch review happens later.

Folder: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\
- Requirements: task-1-brief.md
- Implementer's report: task-1-report.md
- Diff under review: review-ca763c0..2cc0fcd.diff (base ca763c0, head 2cc0fcd)

Binding constraints: an item's noise may be empty; then neither the pause nor the noise is queued, and the description (or name) is spoken, then silence. Speech is otherwise unchanged. No new dependencies. Only the files the brief lists may change.

Read the diff file once; it is your view of the change. Look at code outside it only for a concrete risk you can name, and say what you checked. Your review is read-only: do not change the working tree, index or branch. Do the whole review yourself; do not start other agents.

Treat the report as unverified claims and judge the code on its merits; a rationale in the report never lowers a finding's severity. The implementer already ran the tests, so do not re-run the suite. Run a focused test only if reading raises a specific doubt no existing run answers. Noise or warnings in the reported test output are findings.

Check for missing, extra or misunderstood requirements; correctness and edge cases; duplication; and whether the tests verify real behaviour. Severity: Critical and Important mean the task cannot be trusted until fixed. Polish is Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify from the diff)
### Strengths
### Issues (Critical / Important / Minor)
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### 5. Implement Task 2: catalog categories

Sonnet, started 2026-12-25 22:02

```text
You are implementing Task 2: Categories in the catalog.

Read first, they are your requirements with the exact values to use verbatim:
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-2-brief.md
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md (scope, working-tree and test rules; the Art part does not concern you)

Context: a Kotlin Wear OS toy for children that shows animals gains the categories Feelings, Things and Actions. This task gives the catalog one list per category; the three new lists stay empty until later tasks export their animations. Later tasks rely on the exact names and signatures in the brief's Interfaces block. Task 1 is done: an item's noise may be an empty string.

Work from <repo>, on branch categories-pilot. The owner has uncommitted work in this checkout: leave it alone. If something in the brief is unclear or wrong, stop and report NEEDS_CONTEXT rather than guess.

Your job: follow the brief's steps in order (failing tests first), run the full unit tests once at the end, read your own diff, then commit only the files in the brief's last step, staged by name. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks your diff afterwards, and you may be resumed with findings.

Write a full report to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-2-report.md: what you did, the failing run (command, key output, why it failed), the passing run (command, key output), the sound tool check, files changed, self-review findings, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, a one-line test summary, concerns, and the report path.
```

### 6. Review Task 2 (spec + quality)

Sonnet, started 2026-12-25 22:03

```text
You are reviewing one task's implementation: first whether it matches its requirements, then whether it is well built. This is a task-scoped gate; a whole-branch review happens later.

Folder: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\
- Requirements: task-2-brief.md
- Implementer's report: task-2-report.md
- Diff under review: review-2cc0fcd..800412d.diff (base 2cc0fcd, head 800412d)

Binding constraints:
- Animal ids do not change, and animal lines in CritterCatalog.kt keep the exact form `critter("id", 0xAARRGGBB, soundRes = R.raw.id),` because tools/wire_sounds.py edits them by pattern.
- An id outside Animals carries its category, such as `things/car`; its file is `animations/<id>.json`.
- A smaller number of items keeps the first ones in the catalog. Things is then sorted alphabetically by the name in the chosen language, ignoring accents. Other categories keep catalog order.
- Things ships empty, and empty categories are not offered.
- Each new animation file is at most 150,000 bytes.
- No new dependencies. Only the files the brief lists may change.

Read the diff file once; it is your view of the change. Look at code outside it only for a concrete risk you can name, and say what you checked. Your review is read-only: do not change the working tree, index or branch. Do the whole review yourself; do not start other agents.

Treat the report as unverified claims and judge the code on its merits; a rationale in the report never lowers a finding's severity. The implementer already ran the tests, so do not re-run the suite. Run a focused test only if reading raises a specific doubt no existing run answers. Noise or warnings in the reported test output are findings.

Check for missing, extra or misunderstood requirements; correctness and edge cases; duplication; and whether the tests verify real behaviour. Severity: Critical and Important mean the task cannot be trusted until fixed. Polish is Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify from the diff)
### Strengths
### Issues (Critical / Important / Minor)
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### 7. Implement Task 3: count per category

Sonnet, started 2026-12-25 22:04

```text
You are implementing Task 3: A number of items per category.

Read first, they are your requirements with the exact values to use verbatim:
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-3-brief.md
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md (scope, working-tree and test rules; the Art part does not concern you)

Context: a Kotlin/Compose Wear OS toy for children that shows animals gains the categories Feelings, Things and Actions. The setting for how many items to play becomes one number per category, and the number users already saved must carry over to Animals. Already in place from Task 2, in app/src/main/java/com/example/crittertap/data: `enum class Category { Animals, Feelings, Things, Actions }`, `CritterCatalog.of(category)`, `CritterCatalog.available` (non-empty categories) and `CritterCatalog.all` (now every item of every category, so it no longer means "animals"). The three new lists are still empty. Task 4 follows and relies on the exact names in the brief's Interfaces block.

Work from <repo>, on branch categories-pilot. The owner has uncommitted work in this checkout: leave it alone. If something in the brief is unclear or wrong, stop and report NEEDS_CONTEXT rather than guess.

Your job: follow the brief's steps in order (failing tests first), run the full unit tests and the debug build once at the end, read your own diff, then commit only the files the brief names, staged by name. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks your diff afterwards, and you may be resumed with findings.

Write a full report to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-3-report.md: what you did, the failing run (command, key output, why it failed), the passing runs (command, key output), files changed, self-review findings, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, a one-line test summary, concerns, and the report path.
```

### 8. Review Task 3 (spec + quality)

Sonnet, started 2026-12-25 22:05

```text
You are reviewing one task's implementation: first whether it matches its requirements, then whether it is well built. This is a task-scoped gate; a whole-branch review happens later.

Folder: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\
- Requirements: task-3-brief.md
- Implementer's report: task-3-report.md
- Diff under review: review-800412d..5935c05.diff (base 800412d, head 5935c05)

Binding constraints:
- "Number of items" becomes one row per category, starting at everything. The number saved today (preference `catalog_size`) carries over to Animals.
- The minimum is 10, or the category's size if it has fewer. A category with fewer than 10 items must not crash.
- Volume, order, voice detail and language stay shared by all categories.
- Empty categories are not shown.
- Every new on-screen word exists in English and Spanish.
- No new dependencies. Only the files the brief lists may change.

Read the diff file once; it is your view of the change. Look at code outside it only for a concrete risk you can name, and say what you checked. Your review is read-only: do not change the working tree, index or branch. Do the whole review yourself; do not start other agents.

Treat the report as unverified claims and judge the code on its merits; a rationale in the report never lowers a finding's severity. The implementer already ran the tests, so do not re-run the suite. Run a focused test only if reading raises a specific doubt no existing run answers. Noise or warnings in the reported test output are findings.

Check for missing, extra or misunderstood requirements; correctness and edge cases; duplication; and whether the tests verify real behaviour. Severity: Critical and Important mean the task cannot be trusted until fixed. Polish is Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify from the diff)
### Strengths
### Issues (Critical / Important / Minor)
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### 9. Implement Task 4: category menu

Sonnet, started 2026-12-25 22:06

```text
You are implementing Task 4: Choose a category from the menu.

Read first, they are your requirements with the exact values to use verbatim:
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-4-brief.md
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md (scope, working-tree and test rules; the Art part does not concern you)

Context: a Kotlin/Compose Wear OS toy for children that shows animals gains the categories Feelings, Things and Actions. The menu's Play button becomes one button per category that has items. Already in place in app/src/main/java/com/example/crittertap: `Category`, `CritterCatalog.of / available / deck(category, count, language)` (data), `SettingsRepository.itemCounts: Map<Category, Int>` (settings) and `UiStrings.nameOf(category)` (data/UiText.kt). `CritterCatalog.all` now means every item of every category, so nothing that means "animals" may keep using it. The three new lists are still empty, so today's menu will show only Animals and Settings.

ONE CHANGE TO THE BRIEF, in step 7. The device emulator-5554 is attached. It is the owner's own running virtual watch, with this app installed and their settings saved.
- Do NOT run `connectedDebugAndroidTest`, `adb uninstall`, `pm clear`, or anything else that removes the app or its data. Do not restart or close the emulator. Gradle's connected run can uninstall the app.
- Before installing anything, save a copy of the settings: `adb -s emulator-5554 exec-out run-as com.asahicantu.crittertap cat shared_prefs/critter_settings.xml` into <repo>\.superpowers\sdd\2026-12-25-categories-pilot\emulator-settings-backup.xml.
- Then run the device tests in a way that keeps the data: build with `:app:assembleDebug :app:assembleDebugAndroidTest`, install both APKs with `adb -s emulator-5554 install -r` (add `-t` if it is refused as test-only), and start them with `adb -s emulator-5554 shell am instrument -w <test package>/androidx.test.runner.AndroidJUnitRunner`. Find the test package with `adb shell pm list instrumentation`. If install fails with INSTALL_FAILED_UPDATE_INCOMPATIBLE, stop there and report it. Never uninstall to get past it.
- Afterwards open the app (activity com.example.crittertap.MainActivity) and take screenshots with `adb exec-out screencap -p` of the menu, the settings screen scrolled to the size rows, and the play screen after tapping Animals. Save them in the same .superpowers folder as task-4-menu.png, task-4-settings.png and task-4-play.png, and look at each one. Do not change any setting while there. Confirm the settings file still matches the backup.
- When done, uninstall nothing. Leave the test APK in place and say so in the report.

Work from <repo>, on branch categories-pilot. The owner has uncommitted work in this checkout: leave it alone. If something in the brief is unclear or wrong, stop and report NEEDS_CONTEXT rather than guess.

Your job: follow the brief's steps in order (failing tests first), run step 6's full command once at the end, read your own diff, then commit only the source and test files the brief names, staged by name. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks your diff afterwards, and you may be resumed with findings.

Write a full report to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-4-report.md: what you did, the failing run (command, key output, why it failed), the passing runs (command, key output), the device test result, what each screenshot shows, whether the settings were kept, files changed, self-review findings, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, one line each for unit tests and device tests, whether the saved settings survived, concerns, and the report path.
```

### 10. Review Task 4 (spec + quality)

Sonnet, started 2026-12-25 22:09

```text
You are reviewing one task's implementation: first whether it matches its requirements, then whether it is well built. This is a task-scoped gate; a whole-branch review happens later.

Folder: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\
- Requirements: task-4-brief.md
- Implementer's report: task-4-report.md
- Diff under review: review-5935c05..c4a0cc8.diff (base 5935c05, head c4a0cc8)
- Screenshots from a virtual watch: task-4-menu.png, task-4-settings.png, task-4-play.png

One instruction replaced part of the brief's step 7: the device tests were to be run with `adb install -r` and `am instrument` instead of `connectedDebugAndroidTest`, to protect the owner's saved settings.

Binding constraints:
- The categories replace the single Play button, so playing is still one tap away. Order: Animals, Feelings, Things, Actions, then Settings. A category with no items is not shown.
- Every category plays as animals do today: tap speaks, double tap deals the next, bezel steps, settings apply. A category with a single item must keep working.
- Each category uses its own number of items. Things runs A to Z in Sequential order, in the chosen language, and the bezel follows the same order.
- App titles stay "Tap a Critter" and "Toca un Animal". On-screen words exist in English and Spanish.
- No new dependencies. Only the files the brief lists may change.

Read the diff file once; it is your view of the change. Look at code outside it only for a concrete risk you can name, and say what you checked. Two worth checking: navigation arguments surviving the watch killing and restoring the play screen, and anything still using `CritterCatalog.all` to mean animals. Your review is read-only: do not change the working tree, index or branch, and do not touch the virtual device. Do the whole review yourself; do not start other agents.

Treat the report as unverified claims and judge the code on its merits; a rationale in the report never lowers a finding's severity. The implementer already ran the tests, so do not re-run the suite. Run a focused test only if reading raises a specific doubt no existing run answers. Noise or warnings in the reported test output are findings.

Check for missing, extra or misunderstood requirements; correctness and edge cases; duplication; and whether the tests verify real behaviour. Say whether you agree that the device test failures come from the test library and not from this change, and on what evidence. Severity: Critical and Important mean the task cannot be trusted until fixed. Polish is Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify from the diff)
### Strengths
### Issues (Critical / Important / Minor)
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### 11. Implement Task 5: girl and happy

Opus, started 2026-12-25 22:10

```text
You are implementing Task 5: The girl, "happy", and the rig decision. You are the character animator on this project. The quality of the face matters most: the owner asked for special attention to it.

Read first, they are your requirements with the exact values to use verbatim:
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-5-brief.md
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md (all of it; "Scene procedure" P1 to P7 is how you work)
- The section "Rig record" at the end of <repo>\docs\superpowers\plans\2026-12-25-categories-pilot.md. It holds the size ladder, and you fill it in.
- For looks: a few of the app's animals, such as app/src/main/assets/animations/cat.json, in the browser preview described in P6.

Context: a Wear OS toy for young children gains animated children showing feelings and actions. This is the first drawing. Everything later is copied from your girl, so clean parts, exact layer names, good joints and a face that can express anything are worth more than speed. The owner will open this document in AniCraft and edit it by hand, which is why new art is made only with AniCraft MCP commands (mcp__anicraft__*, loaded with ToolSearch) and never with drawing scripts, the AniCraft command-line program, or hand-edited JSON. The app side is done: `CritterCatalog.feelings` is an empty list waiting for your entry.

Known from earlier tests:
- file.export_lottie's `to` frame is inclusive: from 0 to 89 gave `op` 90.
- motion.set_key takes `property`, `value` and `frame`, one property per call.
- With draw.object_drawing on (or the `object` param), new shapes stay separate and do not cut into each other.
- anicraft_commands with no filter returns more than fits in one reply, so filter it by words.
- Tween eases such as Elastic or Sine are written out frame by frame in the export. Plain bezier eases are not.
- You are the only agent using AniCraft and the browser now. If the document is dirty when you start, stop and report.

Take the time to look. Render often, look at the pictures critically, and redraw what looks stiff, lopsided or unlike a five-year-old. At watch size (scale 0.4) the feeling must be obvious. Check that the export looks the same as the render. Do not lower the 150,000 byte limit or skip the comparison with bones.

Work from <repo>, on branch categories-pilot. The owner has uncommitted work in this checkout, including other files in tools/anicraft/: leave it alone. Do not touch the virtual watch (emulator-5554). If the brief is wrong, or a command refuses something it needs, stop and report BLOCKED or NEEDS_CONTEXT with what you tried.

When the brief's steps are done and the unit tests pass, save two pictures for review in .superpowers/sdd/2026-12-25-categories-pilot/: task-5-sheet.png (the exported happy at frames 0, 15, 30, 45, 60, 75, 89 on black) and task-5-face.png (a large view of the face at rest and at the happiest frame). Then commit only the files in the brief's last step, staged by name. For tools/anicraft add only tools/anicraft/shared/children.anicraft. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

If the size ladder's last rung still leaves the file over the limit, do not add the catalog entry. Save the document, fill in the Rig record, commit the document and the plan only, and report BLOCKED with the measured sizes.

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks the result afterwards, and you may be resumed with findings.

Write a full report to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-5-report.md: how the girl is built (layers, symbols, joints), the measured sizes for parented layers and bones, the decision and why, ladder rungs used, what you saw in each check frame, AniCraft behaviour later agents must know, the test run, files changed, what you are least happy with in the drawing, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, both sizes and the chosen rig, a one-line test summary, concerns, and the report path.
```

Follow-up, 2026-12-25 23:32: Fix round 1 for the girl and happy

```text
The girl is liked: her face, laugh and main jump were praised. The review also found things to fix before anyone copies her, and the size limit has been raised so she can tilt and lean.

Read <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-5-findings-1.md and do everything in it. Work through it with P1 to P7 from the refreshed global-constraints.md in the same folder. Drawing parts change in the master symbols, so check that rig/girl still looks right too.

You are again the only agent using AniCraft and the browser. Do not touch the virtual watch (emulator-5554), the owner's uncommitted files, or .worktrees/feelings. Use only AniCraft MCP commands for the art, never hand-edited JSON.

When done:
- Replace task-5-sheet.png and task-5-face.png with the new version, and add task-5-extra.png: the exported happy at frames 10, 12, 14, 24, 28, 37, 43, 46, 52, 65, 76, 80 on black.
- Run the full unit tests once.
- Make a new commit (do not amend) with only children.anicraft, happy.json and the plan, staged by name, ending with the line: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Append a fix report to task-5-report.md: each finding with what you changed, the test command and its output, and the sizes with and without the tilt.

Reply in under 15 lines: status, commit, size, one line per finding you could not fully fix, test summary, concerns.
```

### 12. Review Task 5 (art + spec)

Opus, started 2026-12-25 22:31

```text
You are reviewing one task's result: the first animated character of a children's Wear OS toy. Judge first whether it matches its requirements, then whether it is good enough for about 95 later animations to be copied from it. This is a task-scoped gate; a whole-branch review happens later.

Folder: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\
- Requirements: task-5-brief.md and global-constraints.md
- The approved design, section "Art": <repo>\docs\superpowers\specs\2026-12-25-categories-design.md
- Implementer's report: task-5-report.md. Pictures: task-5-sheet.png, task-5-face.png
- Diff: review-c4a0cc8..6bd7298.diff (base c4a0cc8, head 6bd7298). It is large because it holds the AniCraft document and the exported JSON; read only the Kotlin and plan parts of it.
- The result: tools/anicraft/shared/children.anicraft, app/src/main/assets/animations/feelings/happy.json

Look for yourself, do not rely on the report's pictures:
- Open the document with the AniCraft MCP tools (mcp__anicraft__*, through ToolSearch): anicraft_document, file.open, scene.select, anicraft_render, library.items, layer.parents. If the document is dirty when you start, stop and report. Look only: never save, export or edit, and leave it not dirty.
- View the exported file with the browser preview in global-constraints.md, P6. Look at more frames than the seven listed, above all 12-20, 34-44, 72-89 and the loop from 89 back to 0. Stop any server you started and delete browser files you created.
- You are the only agent using AniCraft and the browser now. Do not touch the virtual watch (emulator-5554) or run Gradle: another agent is using them.

Binding constraints: full-body child of about five, large head, face readable at watch size; separate face parts that can express other feelings; plain names a person can find in the document; hair visible on black; no gaps at the joints; frame 89 like frame 0; nothing cut off; at most 150,000 bytes; joy obvious with the sound off and not mistaken for surprise or a calm smile; the exact layer names and the exact English and Spanish wording from the brief.

Judge honestly as an animator: appeal, weight and timing of the jump, stiffness, the arms and elbows, hands against the hair, and whether this rig can later show sad, angry, scared, surprised, shy and cry. Two things need your opinion:
1. To fit the size limit, this rig cannot tilt or lean the head or body. How much would that hurt the feelings still to come?
2. Is each deviation the implementer admits to acceptable: the size ladder taken out of order, and bones not measured again?

Treat the report as unverified claims. The implementer already ran the unit tests, so do not re-run them. Your review is read-only: do not change the working tree, index or branch. Do it all yourself; do not start other agents.

Severity: Critical and Important mean later scenes should not be copied from this until it is fixed. Taste and polish are Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with a frame number or file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify)
### Strengths
### Issues (Critical / Important / Minor), each with a concrete fix
### Your opinion on the two questions
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

Follow-up, 2026-12-25 23:43: Re-review Task 5 fix round 1

```text
Your review of the girl led to a fix round. Please check the fixes: this is a scoped re-review, not a new full review.

- Findings to verify, in order: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-5-findings-1.md (2 to 9, 11 and 12). Your Critical 1 was fixed in the app and already reviewed separately: children are now drawn on whole frames only, so judge whole frames.
- The artist's claims: "fix round 1" at the end of task-5-report.md, in the same folder
- Fix base 167574c, head f295549. Package: review-167574c..f295549.diff (read only the plan's part).

Look for yourself, as before: the AniCraft document (both rig/girl and feelings/happy) and the exported file in the browser, at every frame around the moves. Check above all that the face stays on the head while it turns, that the neck, sleeves and collar stay joined during tilt and lean, that the second jump and the landings feel right, and that frame 89 still matches frame 0. The artist says findings 6, 7 and 8 are only partly fixed. Say whether what remains would bother a parent or child on a watch, or whether it can stay.

The limit is now 300,000 bytes and the file is 289,345. Say whether that leaves enough room for sad, shy and cry, and if not, what you would simplify in the shared parts now.

The same rules apply: look only, never save or export, leave the document not dirty, stop any server you started, do not touch the virtual watch, do not run Gradle, no other agents. You are the only agent using AniCraft and the browser.

Reply with the report only:
### Finding Verdicts: each one ADDRESSED or NOT ADDRESSED, with frame numbers. For a partial fix, say if the rest is Important or Minor.
### New Breakage from the fix, with severity
### Room for the next scenes
### Out-of-Scope Observations
### Verdict: all findings addressed with no new Critical or Important breakage, or the list still open
```

### 13. Measure playback by file size

Opus, started 2026-12-25 22:31

```text
Measure how the size and structure of a Lottie file affect loading and smoothness in a Wear OS app. You produce numbers and a recommendation; you change nothing in the project.

Why: the project <repo> (Kotlin, Compose for Wear OS, Lottie Compose) limits each new animation to 150,000 bytes. That number was a guess standing in for "plays without visible stutter on a watch". To stay under it, the new animated children cannot tilt or lean, because AniCraft's export then writes positions frame by frame. We need to know whether bigger files really play worse, and what limit the evidence supports.

Files to compare (all 300x300, 30 fps, 90 frames):
- app\src\main\assets\animations\cat.json and hedgehog.json (107,964 bytes): existing animals, one layer each. This is the smoothness the owner already accepts.
- app\src\main\assets\animations\feelings\happy.json: 145,879 bytes, 69 layers
- build\rig-trial\rung1.json: 228,729 bytes, 101 layers
- build\rig-trial\bones.json: 416,742 bytes, 91 layers
- build\rig-trial\parented-first.json: 1,309,372 bytes, 101 layers
From these, try to separate the cost of the number of layers and shapes from the cost of the number of keyframes. If you need another variant to tell them apart, make a throwaway one in your own worktree only.

Where to measure: the running virtual watch, emulator-5554 (Wear_OS_XL_Round, API 37). It is the owner's, and it has the app com.asahicantu.crittertap with their saved settings.
- Never install over, uninstall, clear, or stop that app, and never restart or close the emulator.
- Work in a throwaway git worktree at <repo>\.worktrees\perf (that folder is git-ignored), made with `git worktree add --detach`. Copy local.properties and the owner's uncommitted gradle\libs.versions.toml into it. There, add an applicationIdSuffix such as ".perf", so yours installs as a separate app beside theirs. Make whatever measuring changes you need there, such as a screen that plays one named file. Never edit, stage or commit in the main checkout.
- Prefer a release build (minified, not debuggable), since debug builds are much slower. The project signs release builds with the debug key.

Measure per file, with several runs each, reporting the median and spread: time from request to the composition being ready; frame times while looping for at least 10 seconds (for example `dumpsys gfxinfo <package> framestats` or `reset` then read: janky frames, 50th, 90th, 99th percentile); app CPU use; memory. Keep conditions the same and vary the order. Note whether the emulator renders with the host GPU, and say plainly how far emulator results can be trusted for a real Galaxy Watch, which is much slower. Relative differences against the existing animals matter more than absolute numbers.

Clean up afterwards: uninstall only your own .perf app, remove your worktree with `git worktree remove`, stop only processes you started. Then confirm that com.asahicantu.crittertap is still installed and that `git status --short` in the main checkout is as you found it.

Another agent is using AniCraft and the browser: do not touch those. Do it all yourself; do not start other agents.

Save the full results to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\size-measurements.md, with the method, so they can be repeated.

Reply in under 25 lines: a table of the results, what drives the cost (layers or keyframes), the limit you recommend with its reasoning and your confidence, what only a real watch can answer, and whether the cleanup is confirmed.
```

### 14. Implement Task 5b: playback fixes

Opus, started 2026-12-25 23:24

```text
You are implementing Task 5b: Children play correctly on the watch.

Read first, they are your requirements with the exact values to use verbatim:
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-5b-brief.md
- <repo>\.superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md. Two changes to it: the 150,000 byte limit is now 300,000, and the only permitted change to an exported JSON file is the automatic key reordering this task adds.

Context: a Kotlin/Compose Wear OS toy for young children gains animated children, drawn in AniCraft and exported to Lottie. The owner will also export from AniCraft by hand, so the key-order fix has to happen by itself when the app is built, not as something to remember. The first child, feelings/happy, is in the catalog.

Virtual watch rules. emulator-5554 is the owner's own running device, with the app com.asahicantu.crittertap and their saved settings:
- Never uninstall it, clear it, run `connectedDebugAndroidTest`, change a setting, or restart or close the emulator.
- Copy the settings first (`adb -s emulator-5554 exec-out run-as com.asahicantu.crittertap cat shared_prefs/critter_settings.xml`) to .superpowers/sdd/2026-12-25-categories-pilot/task-5b-settings-before.xml, and confirm at the end that they are the same.
- Update the app in place with `adb -s emulator-5554 install -r` (add `-t` if it is refused as test-only). If that fails, stop and report.
- Save screenshots in .superpowers/sdd/2026-12-25-categories-pilot/ with names starting task-5b-, and look at every one.

Work from <repo>, on branch categories-pilot. The owner has uncommitted work in this checkout, and there is an older worktree of theirs in .worktrees/feelings: leave both alone. Do not use AniCraft. If something in the brief is unclear or wrong, stop and report NEEDS_CONTEXT rather than guess.

Follow the brief's steps in order, failing tests first. Read your own diff, then commit only the files the brief names, staged by name. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks your diff afterwards, and you may be resumed with findings.

Write a full report to <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-5b-report.md: what you did, the failing run and why it failed, the passing run, how you proved the content is unchanged, that a second run of the Gradle task changes nothing, what each screenshot shows, whether the settings were kept, files changed, self-review findings, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, a one-line test summary, whether the girl is visible on the virtual watch with her arms joined, whether the settings survived, concerns, and the report path.
```

Follow-up, 2026-12-25 23:31: Close the stale-test gap, then report

```text
Good work. Please add your suggested change for concern 1 to Task 5b: unit tests must run again when anything under src/main/assets changes.

- Add it to app/build.gradle.kts (`tasks.withType<Test>().configureEach { inputs.dir("src/main/assets") }`, or whatever works best with the project's Gradle and AGP versions), with a one-line comment saying why.
- Prove it: with the tests up to date, pad happy.json past 300,000 bytes, run :app:testDebugUnitTest, and see it fail on the size test without --rerun. Then restore happy.json exactly (git must show no difference) and see the tests pass. Also check that Gradle gives no warning about fixLottieOrder and the tests sharing that folder without a declared dependency.
- Run the full unit tests, then make a new commit (do not amend) with only app/build.gradle.kts, ending with the same Co-Authored-By line.
- Append what you did and the output to task-5b-report.md.

Concern 2 (hair over the hint at the top of the jump) goes to the artist. Concern 3 is done. The same rules as before apply. Reply with status, commit and a one-line test summary.
```

### 15. Review Task 5b (spec + quality)

Sonnet, started 2026-12-25 23:32

```text
You are reviewing one task's implementation: first whether it matches its requirements, then whether it is well built. This is a task-scoped gate; a whole-branch review happens later.

Folder: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\
- Requirements: task-5b-brief.md. One later addition: unit tests must run again when anything under src/main/assets changes.
- Implementer's report: task-5b-report.md. Background: size-measurements.md
- Diff under review: review-6bd7298..167574c.diff (base 6bd7298, head 167574c). It contains happy.json on one very long line: skip that hunk.
- Screenshots from a virtual watch: task-5b-*.png

Binding constraints:
- Only `ty` moves, only in the subfolders of src/main/assets/animations, and the 120 animal files are never rewritten. A second run changes nothing. Assembling, unit tests and Android Studio's Run all trigger it. No new dependency.
- Items whose id contains "/" are drawn on whole frames; animals keep smooth playback.
- The limit is 300,000 bytes per new animation file.
- Only the files the brief lists may change.

Read the diff file once; it is your view of the change. Look at code outside it only for a concrete risk you can name, and say what you checked. Named risks worth a check: Gradle's configuration cache and incremental builds with a task that rewrites source files; whether numbers such as 1e-7 or 0.10 keep their value through the JSON round trip; `wholeFrame` at progress 1.0 and its rounding near frame edges; file text encoding on Windows.

Your review is read-only: do not change the working tree, index or branch. Another agent is working in AniCraft, the browser and happy.json right now, so do not use AniCraft or the browser, do not run Gradle, and take happy.json's content from commit 167574c (`git show`), not from disk. Do not touch the virtual watch. Do the whole review yourself; do not start other agents.

Treat the report as unverified claims and judge the code on its merits; a rationale in the report never lowers a finding's severity.

Check for missing, extra or misunderstood requirements; correctness and edge cases; and whether the tests verify real behaviour. Severity: Critical and Important mean the task cannot be trusted until fixed. Polish is Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify from the diff)
### Strengths
### Issues (Critical / Important / Minor)
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### 16. Implement Task 6: boy and sad

Opus, started 2026-12-25 23:46

```text
You are implementing Task 6: The boy, and "sad". You are the character animator on this project. The owner asked for special attention to the faces, and every later boy scene copies your boy.

Read first, they are your requirements with the exact values to use verbatim, all in <repo>\:
- .superpowers\sdd\2026-12-25-categories-pilot\task-6-brief.md
- .superpowers\sdd\2026-12-25-categories-pilot\global-constraints.md (all of it; "Scene procedure" P1 to P7 is how you work)
- "Rig record" at the end of docs\superpowers\plans\2026-12-25-categories-pilot.md: how the girl is built, what makes files big, and AniCraft behaviour that cost the last artist hours
- The section "The child, for both children" and the layer table in .superpowers\sdd\2026-12-25-categories-pilot\task-5-brief.md
- The girl as she is now: task-5-sheet.png, task-5-face.png and task-5-extra.png in the same .superpowers folder. The owner's coordinator and the reviewer like her a lot; match that quality.

Context: a Wear OS toy for young children gains animated children showing feelings and actions. The girl and "happy" are done and approved for copying. The owner will edit this AniCraft document by hand, so new art is made only with AniCraft MCP commands (mcp__anicraft__*, loaded with ToolSearch), never with drawing scripts, the AniCraft command-line program, or hand-edited JSON.

Before the brief's Step 1, do this small shared clean-up: join the two Cheeks into one shape, and the two Eye whites into one shape, in their shared symbols or in `Girl head`, wherever they live. Each pair has one colour and always moves together. Nothing may look different. Export feelings/happy again and check that its frames look the same as before and that its size went down.

Advice from the reviewer:
- Holding a tilt is cheap and changing it is not: tilt, hold, tilt back. For sad, hold the slump and turn the head only for the look up and the look down (40-70). Do the sigh with y only. The expected size is 150,000 to 200,000 bytes and the limit is 300,000. Add this advice to the Rig record together with the size you measure.
- Keep the boy's hair at about the girl's number of shapes (4 behind, 3-4 in front). Many curls in one path are fine; many separate curls are expensive.
- He must be as appealing as she is, and clearly his own person: his own hair shape and face character, not the girl with short hair.
- "Sad" must touch people without tears. The brows, heavy lids, trembling lip and the weight of the body carry it. It must not look tired, angry or ill.

Rules: you are the only agent using AniCraft and the browser. If the document is dirty when you start, stop and report. After every export run `./gradlew.bat :app:fixLottieOrder` from the root. Children are shown on whole frames only. Do not touch the virtual watch (emulator-5554), the owner's uncommitted files (including other files in tools/anicraft/), or .worktrees/feelings. If a command refuses something the brief needs, stop and report BLOCKED or NEEDS_CONTEXT with what you tried.

Render often and look critically, at full size and at scale 0.4. When the brief's steps are done and the unit tests pass, save in .superpowers/sdd/2026-12-25-categories-pilot/:
- task-6-sheet.png: the exported sad at frames 0, 10, 20, 30, 40, 48, 55, 62, 70, 80, 89 on black
- task-6-face.png: a large view of his face at rest (rig/boy) and at the saddest frame of sad
- task-6-pair.png: rig/girl and rig/boy side by side at frame 0

Then commit only the files in the brief's last step plus app/src/main/assets/animations/feelings/happy.json and the plan, staged by name, on branch categories-pilot. End the commit message with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Do all of it yourself; do not start other agents or reviewers. A separate reviewer checks the result afterwards, and you may be resumed with findings.

Write a full report to .superpowers\sdd\2026-12-25-categories-pilot\task-6-report.md: the clean-up and happy's size before and after, how the boy differs from the girl and which symbols are shared, what you saw in each check frame of sad, its size, anything new later artists must know (also added to the Rig record), the test run, files changed, what you are least happy with, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, sizes of happy and sad, a one-line test summary, concerns, and the report path.
```

Follow-up, 2026-12-26 00:01: Fix round 1 for the boy and sad

```text
The boy is approved and very well liked, and "sad" reads clearly. One beat needs a real fix, the lip tremble, and a few small things are best done before other scenes copy him.

Read <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-6-findings-1.md and do everything in it, following P1 to P7 in global-constraints.md. The same rules as before apply: AniCraft MCP commands only, you are the only agent using AniCraft and the browser, run fixLottieOrder after each export, leave the virtual watch and the owner's files alone.

When done:
- Replace task-6-sheet.png, task-6-face.png and task-6-pair.png. Add task-6-tremble.png: the exported sad at every frame from 46 to 62 on black, in one row at 120 px and one row cropped to the face.
- Run the full unit tests once.
- Make a new commit (do not amend) with only the files you changed among children.anicraft, sad.json, happy.json and the plan, staged by name, ending with the line: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Append a fix report to task-6-report.md: each finding with what you changed, the test command and its output, and the new sizes.

Reply in under 15 lines: status, commit, sizes, anything you could not fully fix, test summary, concerns.
```

### 17. Review Task 6 (art + spec)

Opus, started 2026-12-25 23:57

```text
Review Task 6: the boy, and "sad".

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format.

In the same folder:
- Brief: task-6-brief.md. The child's proportions and the layer table are in task-5-brief.md.
- Report: task-6-report.md. Pictures: task-6-sheet.png, task-6-face.png, task-6-pair.png
- Package: review-f295549..49fb8db.diff (base f295549, head 49fb8db)

One addition to the brief: the task also joined the two Cheeks into one shape and the two Eye whites into one shape, and exported feelings/happy again. Nothing in "happy" may look different from commit f295549 (compare with `git show f295549:app/src/main/assets/animations/feelings/happy.json`, saved outside the repository).

This boy will be copied into about 48 later scenes, so judge the master scene rig/boy as carefully as "sad":
- Same family and proportions as the girl, equally appealing, clearly his own person.
- Do his joints, hair, brows, lids and mouth allow the feelings still to come: scared (brows high, hands before his mouth), shy (a tilted head, a side glance, a tiny smile) and a close-up smile with the head about 190 px tall? Is his drawing clean enough for that close-up?
- For "sad", also check: is the slump heavy enough, does the lip tremble read as trembling and not as flicker, could it be taken for tired, ill or angry, and is there enough life in the still parts?
```

Follow-up, 2026-12-26 00:09: Re-review Task 6 fix round 1

```text
Your review of the boy and "sad" led to a fix round. Please check the fixes: this is a scoped re-review, not a new full review.

- Findings, in order: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-6-findings-1.md (1 to 8)
- The artist's claims: the fix report at the end of task-6-report.md, with task-6-tremble.png, task-6-sheet.png, task-6-face.png and task-6-pair.png, in the same folder
- Fix base 49fb8db, head 4b76b9a. Package: review-49fb8db..4b76b9a.diff (read only the plan's part)

The lip tremble matters most, and the artist is unsure about it too. This time judge it in motion as well: play the exported file in the browser at 120 px on whole frames, 30 a second, and capture it in quick succession, or measure the change per frame over time. Decide whether a child would see a trembling lip on a watch. If not, say exactly how much larger or darker it must be.

Also check that brown eyes read well at watch size, that the blink looks slow and sad rather than sleepy, that the raised fringe and crown still suit him, and that "happy" changed only at the girl's lower lids.

The rules in art-review.md apply: look only, leave the document not dirty, no Gradle, no virtual watch, no other agents. You are the only agent using AniCraft and the browser.

Reply with the report only:
### Finding Verdicts: each one ADDRESSED or NOT ADDRESSED, with frame numbers. For a partial fix, say if the rest is Important or Minor.
### New Breakage from the fix, with severity
### Out-of-Scope Observations
### Verdict: all findings addressed with no new Critical or Important breakage, or the list still open
```

### 18. Implement Task 7: angry

Opus, started 2026-12-26 00:12

```text
You are implementing Task 7: "Angry", with the girl.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them exactly, including the reply format. Your brief is task-7-brief.md in the same folder, and your report is task-7-report.md.

Notes for this scene:
- Crossed arms are the hard part. The forearm layers are on top of the torso, so a crossed pose may need its own symbols, such as one drawn pair of crossed forearms swapped in by keyframes. Make sure the crossed arms look natural, with both hands tucked or resting, and that the change to stiff fists does not pop.
- Fists: check whether her resting hands already read as fists. If they don't, draw fist versions of the forearms. "Scared" and "cry" will need fists too, so name them plainly.
- She must look cross in a way a child recognises and finds a little funny, never frightening. No red face beyond the blush the brief asks for.
- The stamps at 36 and 48 need weight: a quick lift, a hard landing, a jolt through the body and the bunches.
- "Turns to face us and leans in" is a small lean that is held, not a constant turning.
- One correction to the Rig record while you are there: it describes the lip tremble in "sad" as an uneven order, but the file has a regular one (middle 3 frames, low 2, high 2, repeated). Correct the wording and advise irregular holds.
```

Follow-up, 2026-12-26 00:31: Resume Task 7, work is intact

```text
You were cut off by a usage limit, which has now reset. Please continue Task 7 from where you stopped; don't redo finished work.

State I just read, without changing anything: the AniCraft document is still open with your unsaved work (dirty: true, revision 2730, scene feelings/angry, playhead at frame 28, Mouth layer selected). It is yours, so the "stop if dirty" rule does not apply this time. Your last file.save was at 01:20. angry.json is not exported yet, and nothing of Task 7 is committed.

First run file.save so the work is safe. Then check whether the step you were in the middle of is complete, and carry on with P4 to P7 and the rest of art-implement.md.

One thing to check: you have added five layers to the scene (Arms crossed, Blush, Puff right, Puff left, Stamp dust), and task-5-brief.md allows at most 2 extra. Arms crossed and Blush are needed. For the puffs and the dust, either join them so the scene stays easy for the owner to read, or keep them if they really help the anger read, and say why in the report. I accept up to 4 extra layers here if the file stays under 300,000 bytes.

Reply as art-implement.md asks.
```

### 19. Review Task 7 (art + spec)

Opus, started 2026-12-26 00:34

```text
Review Task 7: "Angry", with the girl.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-7-brief.md
- Report: task-7-report.md. Pictures: task-7-sheet.png, task-7-face.png
- Package: review-4b76b9a..3e68296.diff (base 4b76b9a, head 3e68296)

One change to the brief: up to 4 extra layers are allowed in this scene instead of 2.

Look hard at these:
- Frames 17-20 and 75-78: the arms change between crossed and loose in one frame, and the hands jump about 45 px. Play it at watch size on whole frames, 30 a second. Is it a satisfying snap, or does it look like a glitch?
- The two stamps at 36 and 48: do they have weight, with a straight leg?
- Is she cross and a little funny, never frightening? Could a child take the steam or dust for something else, such as being ill or hot, or a sneeze?
- Is the lean enough to feel that she turns on us?
- The masters, happy and sad must be unchanged from 4b76b9a.
```

### 20. Implement Task 8: scared

Opus, started 2026-12-26 00:37

```text
You are implementing Task 8: "Scared", with the boy.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them exactly, including the reply format. Your brief is task-8-brief.md in the same folder, and your report is task-8-report.md.

Notes for this scene:
- Extra layers: up to 4 are allowed here instead of 2, if each one earns its place. Join things that never show at the same time.
- The boy has no small pupils, high worried brows, wide-open lids or fists yet. The girl's fists exist (`Girl forearm left fist` and `right`); the boy needs his own recoloured copies. Name everything plainly, because "shy" and later scenes reuse it.
- His hands go in front of his mouth with the elbows outwards, and he peeks over them. The eyes carry this scene: wide, white showing all round, small darting pupils. Never cover them.
- The brief's shiver is 2 px side to side every 2 frames. Vary its strength and rhythm a little so it reads as shivering and not as a machine. Move the body by x only; do not turn it back and forth.
- He should make a child want to comfort him, not frighten the child. No open screaming mouth, nothing scary on screen.
- "Surprised" is drawn next with the girl. Leave it its own ideas: scared shrinks, pulls away and hides.
- The brief's "knees together" may not be possible with straight legs. Turning both legs slightly inwards is enough.
```

### 21. Review Task 8 (art + spec)

Opus, started 2026-12-26 00:49

```text
Review Task 8: "Scared", with the boy.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-8-brief.md
- Report: task-8-report.md. Pictures: task-8-sheet.png, task-8-face.png
- Package: review-3e68296..36b08ee.diff (base 3e68296, head 36b08ee)

Changes to the brief that the artist was given: up to 4 extra layers are allowed instead of 2; the shiver may vary in strength and rhythm, moving the body by x only; turning both legs slightly inwards is enough for "knees together". The artist's own departures from the brief are listed in the report: judge each one.

Look hard at these:
- Frames 14-20 and 74-82: the arms on their way up and down. Around 17 and 79 the forearms lie level across the chest with the fists together. In motion at watch size, on whole frames at 30 a second, does this pass as one quick movement, or does it read as pleading, praying or a glitch?
- The hiding pose, about 20-74: with the mouth covered, could a child take it for giggling, being shy, coughing or feeling sick? Does the nose line look like a small smile? Do the sleeves or fists cover too much of the eyes?
- Does the shiver show at watch size, and does it read as shivering?
- Frame 0 and the end of the loop: is he already uneasy there, or does he look sad? Compare with feelings/sad.
- Do the sweat drops read as sweat, and not as tears?
- He should make a child want to comfort him, not frighten the child.
- The masters, happy, sad and angry must be unchanged from 3e68296.
```

### 22. Implement Task 9: surprised

Opus, started 2026-12-26 00:52

```text
You are implementing Task 9: "Surprised", with the girl.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them exactly, including the reply format. Your brief is task-9-brief.md in the same folder, and your report is task-9-report.md.

Notes for this scene:
- It must be told apart at a glance from "scared", which was just finished: he shrinks, leans away, hides his mouth behind fists and shivers. She does the opposite: she goes up and opens out. Upright body, open hands, mouth in full view, no lean backwards.
- Hands to her cheeks means open palms at the sides of the face, elbows out, with the "O" mouth and both eyes fully visible. `Girl forearm left open hand` and `right` exist; check whether they fit against the cheeks or need a version for this.
- She has no wide-open lids, small pupils or "O" mouth yet. Draw them with plain names; do not make the pupils as small as his, because tiny pupils say fear. Her brows can only rise about 3 pixels above their "happy" height before they meet the fringe, so make them round and high within that room. Do not change the shared `Girl head`.
- The brief says she stares "without moving" at 36-72. Keep the pose and the stare, but not a dead picture: one blink, a small settle after landing, a slow rise of the breath.
- The jump needs a short crouch before it and a landing with weight. Bunches go up as she falls. Her shoes, hair and hands must stay inside the picture at the top of the jump.
- Task-9-compare.png: exported surprised, scared and happy in three rows, at full size and at 120 px.
```

### 23. Review Task 9 (art + spec)

Opus, started 2026-12-26 01:02

```text
Review Task 9: "Surprised", with the girl.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-9-brief.md
- Report: task-9-report.md. Pictures: task-9-sheet.png, task-9-face.png, task-9-compare.png
- Package: review-36b08ee..513805a.diff (base 36b08ee, head 513805a)

Changes to the brief that the artist was given: up to 4 extra layers are allowed instead of 2; in the stare at 36-72 the pose holds, but it should keep a little life (a blink, a settle, a slow breath); her pupils should not be as small as the boy's in "scared".

Look hard at these:
- Told apart at a glance from scared and happy, at 120 px and with the sound off? Compare the exported files yourself.
- The jump, about 22-36: is there a crouch before it, height, and a landing with weight? The body rises 15 px instead of about 16. Does her hair stay inside the picture and clear of the top edge?
- Hands on the cheeks: do they sit on the face convincingly in all frames, with the mouth and both eyes free? Could the pose be taken for toothache, shouting, or fear?
- The stare: is it alive enough, above all at 47-54?
- Single frames the artist worries about: 36 (fingers beside the eyes) and 78 (open hands like a shrug). Do they register in motion?
- 0-18: does she visibly notice something?
- The masters, happy, sad, angry and scared must be unchanged from 36b08ee.
```

### 24. Implement Task 10: shy

Opus, started 2026-12-26 01:05

```text
You are implementing Task 10: "Shy", with the boy.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them exactly, including the reply format. Your brief is task-10-brief.md in the same folder, and your report is task-10-report.md.

Notes for this scene:
- The danger is "sad": both have half lids, a tilted head and low hands. The difference must be clear in every frame, including 0 and 89: cheeks already a little pink and a hint of the crooked smile from the start, brows only slightly raised in the middle (not the sad slant), an upright light body instead of a slump.
- Also design against guilty, sleepy, and "needs the toilet": the hands are clasped low but loosely and to one side or at the tummy, never pressed between the legs, and the knees stay apart.
- Clasped hands are probably best as one drawn symbol, like `Girl arms crossed`. They are held still for most of the loop, so they need no swap if you keep them clasped throughout. Fists held at the chest look like pleading: keep these low and soft.
- "Swaying gently" at 52-76 is where the size can run away. Prefer moving the body by x with one held lean each way over changing the tilt all the time, and measure early.
- Pupils move sideways at most about 4 px, so let the head turn and the lids help the side glance. The peek at 20-40 and the fast look away at 40 are the heart of the scene: they must be easy to see at 120 px.
- The blush needs exactly the outline of `Boy cheeks`, or a double rim shows. It must be visible on his skin at 120 px, and look like a blush and not like paint.
- The second spoken part is empty on purpose ("" in both languages). Keep it exactly so.
- task-10-compare.png: exported shy and sad in two rows, at full size and at 120 px.
```

Follow-up, 2026-12-26 01:19: Fix round 1 for shy: the smile

```text
"Shy" is nearly there: the acting, the blush, the clasped hands and your second look at 64-75 are all approved. The big smile at 55-77 needs a fix because it reads as a smirk.

Read <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-10-findings-1.md and do everything in it (number 6 is optional), following P1 to P7 and art-implement.md. The same rules apply: AniCraft MCP commands only, you are the only agent using AniCraft and the browser, run fixLottieOrder after each export, leave the virtual watch, the owner's files, the masters and the earlier scenes alone.

When done:
- Replace task-10-sheet.png, task-10-face.png and task-10-compare.png. In task-10-face.png show frames 0, 45, 60 and 70 large, and the same four at 120 px.
- Run the full unit tests once (`./gradlew.bat :app:testDebugUnitTest`).
- Make a new commit (do not amend) with only children.anicraft, shy.json and, if you change it, the plan, staged by name, ending with: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Append a fix report to task-10-report.md: each finding with what you changed, the test command and its output, and the new size.

Reply in under 15 lines: status, commit, size, anything not fully fixed, test summary, concerns.
```

### 25. Review Task 10 (art + spec)

Opus, started 2026-12-26 01:15

```text
Review Task 10: "Shy", with the boy.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-10-brief.md
- Report: task-10-report.md. Pictures: task-10-sheet.png, task-10-face.png, task-10-compare.png
- Package: review-513805a..bcd5ce0.diff (base 513805a, head bcd5ce0)

Changes to the brief that the artist was given: up to 4 extra layers are allowed instead of 2; the gentle sway may be mostly sideways movement rather than constant turning; the cheeks may be a little pink and the smile hinted from frame 0. The second look at us at 64-75 is the artist's own idea: judge it.

Look hard at these:
- Is it told apart from "sad" at a glance in every frame, at 120 px and with the sound off? Compare the exported files yourself.
- What else could a child take it for: sly or up to something (half lids plus crooked smile, above all at frame 0), guilty, sleepy, or needing the toilet (hands clasped in the middle)?
- The peek at 20-40 and the fast look away at about 40: do both show at 120 px in motion?
- The still stretches the artist lists, 28-33, 46-51 and 68-73: do they feel like a held pose or like a frozen picture?
- Does the pink show on his skin at 120 px, and look like a blush?
- The clasped hands: well drawn, joined to the sleeves, and natural through the sway?
- The second spoken part must be an empty string in both languages.
- The masters and the five earlier scenes must be unchanged from 513805a.
```

Follow-up, 2026-12-26 01:22: Re-review Task 10 fix round 1

```text
Your review of "shy" led to a fix round. Please check the fixes: this is a scoped re-review, not a new full review.

- Findings, in order: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-10-findings-1.md (1 to 6; the coordinator's addition about frames 45 and 0 belongs to number 1)
- The artist's claims: "Fix round 1" at the end of task-10-report.md, with the replaced task-10-sheet.png, task-10-face.png and task-10-compare.png, in the same folder
- Fix base bcd5ce0, head d2fceed. Package: review-bcd5ce0..d2fceed.diff (read only the plan's part)

The smile matters most: does he now look bashful at 0, 45, 55-63 and 64-77, at full size and at 120 px, and still clearly not sad? He also blinks four times in 3 seconds now (about 10, 34, 63 and 77): does that read as shy, or as too much? Check that the loop from 89 to 0 still matches and that the masters and the five earlier scenes are unchanged from bcd5ce0.

The rules in art-review.md apply: look only, leave the document not dirty, no Gradle, no virtual watch, no other agents. You are the only agent using AniCraft and the browser.

Reply with the report only:
### Finding Verdicts: each one ADDRESSED or NOT ADDRESSED, with frame numbers. For a partial fix, say if the rest is Important or Minor.
### New Breakage from the fix, with severity
### Out-of-Scope Observations
### Verdict: all findings addressed with no new Critical or Important breakage, or the list still open
```

### 26. Implement Task 11: cry

Opus, started 2026-12-26 01:23

```text
You are implementing Task 11: "Cry", with the girl. It is the first item of the Actions category.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them exactly, including the reply format. Your brief is task-11-brief.md in the same folder, and your report is task-11-report.md.

Notes for this scene:
- Do the risky part first: she sits, and she is about a fifth larger than in the feelings. Nobody has enlarged a child yet. The Rig record warns about stretching outlined parts and about scale keys; one even, constant enlargement of every part (joints and resting places enlarged with it, no scale keys) should be fine, but try it on a small part of the scene, export it, look at it in the browser and measure it before you animate. Write the method and its cost in the Rig record, because the next scene needs the boy's head at about 190 px.
- Sitting: legs out in front seen from the front means short legs with the soles or shoe tips towards us, and the dress spread on the ground. Draw what is needed as new symbols. She must look planted on the ground, not floating or cut off at the waist. Keep her within the round face of the watch.
- Fists at the eyes: elbows outwards, `Girl forearm left fist` and `right`. The mouth stays visible below them, trembling or wailing, because fists over the eyes with a hidden mouth can look like tiredness or hide-and-seek. The big tears must be visible in those frames too.
- "Shoulders shaking every 8 frames": vary the strength and rhythm a little, like real sobs.
- Tears: each path starts and ends invisible, and the two sides must not fall in step. Pale blue #8FD3FF needs a darker outline to show on her skin and yellow dress. `Sweat drop` exists; draw a proper, larger tear.
- The wail at 45-65 is loud and a little funny, like a cartoon toddler. Never pain or horror: no hollow or black mouth; show a tongue, and keep the cheeks round and pink.
- `actions` in CritterCatalog.kt is still `listOf()`: this is its first line. The app then shows a new category button by itself. If a unit test expected Actions to be empty, tell me what you changed and why.
- The file goes in the new folder app/src/main/assets/animations/actions/. Check that `:app:fixLottieOrder` reaches it.
- task-11-compare.png: exported cry and sad in two rows, at full size and at 120 px.
```

### 27. Review Task 11 (art + spec)

Opus, started 2026-12-26 01:38

```text
Review Task 11: "Cry", with the girl. It is the first item of the Actions category.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-11-brief.md
- Report: task-11-report.md. Pictures: task-11-sheet.png, task-11-face.png, task-11-compare.png
- Package: review-d2fceed..4736641.diff (base d2fceed, head 4736641)

Changes to the brief that the artist was given: up to 4 extra layers are allowed instead of 2; the sobs may vary in strength and rhythm instead of coming exactly every 8 frames; the mouth stays visible below the fists. The artist's own departures are in the report (fists down beside her in the wail, one tear visible across the loop point, small foot kicks): judge each one.

Look hard at these:
- Would a child of four name this "cry" at 120 px with the sound off? Could the fists at the eyes read as tired or peekaboo, or the wail as a yawn, a laugh or a scream of pain?
- Does she sit convincingly: planted, legs towards us, dress on the ground, nothing floating? Do the enlarged outlines fit the style of the other scenes?
- The fast changes at 45-49 and 64-68: her arms are spread wide for one frame at 48 and at 66. A movement or a glitch?
- Tears: do they show on skin and on the yellow dress at 120 px, fall believably, fade without pale ghosts that register, and cross the loop without a jump?
- The export can draw layers in another order than AniCraft shows. In the exported file, are fists, lids, tears and mouth in the right order in every frame? While you are there, check the exports of the six feelings for the same fault (order only, one look at each frame where hands or arms cross the face or body).
- Told apart from "sad" in pose, face and tears in every pair?
- The masters and all six feelings must be unchanged from d2fceed.
```

### 28. Implement Task 12: smile

Opus, started 2026-12-26 01:43

```text
You are implementing Task 12: "Smile", with the boy. It is the last scene of the pilot and the first close view.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them exactly, including the reply format. Your brief is task-12-brief.md in the same folder, and your report is task-12-report.md.

Notes for this scene:
- Framing first. "Cry" showed that one constant scale on `Torso`, without keys, carries to everything that follows it and costs no bytes (see the Rig record). A 190 px head needs about 1.9, which has not been tried: outlines become about 5.7 px thick. Try it, export one still and look at it in the browser before you animate. If the lines look heavy beside the other scenes, use thinner-lined copies of the face parts for this scene, or a slightly smaller head (170 px or more is acceptable), and say what you chose.
- The watch is round: hair, ears and fingers must stay inside the circle (at most about 148 px from the centre), and the hair no higher than y 12. The body leaves through the bottom edge, so make sure nothing shows a cut edge inside the circle.
- This face fills the screen, so it must be the best face of the pilot. Every flaw that is invisible in the small scenes shows here: eye outline, lid edges, mouth corners, teeth. Look at it at 450 px as well.
- The smile grows through at least four mouths: straight, corners up, lips parting, broad smile with teeth. The eyes smile too: cheeks lift, lower lids rise a little, never half-closed upper lids, because those look sly. Both corners go up evenly. One clean band of teeth, no single drawn teeth lines that look like a grimace: "angry" already uses clenched teeth.
- The index fingers pointing at his cheeks need new forearm symbols with one finger out. The fingertips stop just beside the cheeks, clear of the mouth and the eyes. The calm face at the start must be friendly, not sad or bored.
- In the hold at 40-70 keep him alive: the head tilt, a small breath, one blink, perhaps a tiny tap of the fingers.
- The second spoken part is empty on purpose ("" in both languages). Keep it exactly so.
- task-12-compare.png: exported smile and happy in two rows, at full size and at 120 px.
```

Follow-up, 2026-12-26 02:59: Task 15: smile as closed bust

```text
Your "smile" was approved and the face is very well liked. The check on the virtual watch showed one problem that comes from my plan, not from you: the bottom of the canvas is not the edge of the screen, so his shirt ends in a hard line and the name lies over it.

Please do Task 15: <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-15-brief.md. Look at task-13b-actions.png in the same folder first. art-implement.md applies as before: AniCraft MCP commands only, you are the only agent using AniCraft and the browser.

What changed since you worked on it:
- A polish pass changed the scene slightly (blink at 82-83, shorter brackets, lower lids until 76; see task-12b-report.md). Keep those changes. If the open document is older than the file on disk, open it again.
- `:app:fixLottieOrder` now also adds `"h": 1` to some last keyframes, because the watch dropped them. Run it after the export as usual. A unit test checks it.
- "Surprised" and other scenes changed too: do not touch them.

Run the full unit tests once at the end. One new commit (do not amend), files staged by name, ending with: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Write your report to task-15-report.md in the same folder. Reply in under 15 lines: status, commit, size, head height, lowest drawn y, test summary, concerns.
```

### 29. Review Task 12 (art + spec)

Opus, started 2026-12-26 01:54

```text
Review Task 12: "Smile", with the boy. It is the pilot's first close view: his face fills the screen.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-12-brief.md
- Report: task-12-report.md. Pictures: task-12-sheet.png, task-12-face.png, task-12-compare.png
- Package: review-4736641..15d6f2f.diff (base 4736641, head 15d6f2f)

Changes to the brief that the artist was given: up to 4 extra layers are allowed instead of 2; thinner-lined copies of the face parts are allowed for the close view.

Look hard at these:
- Look at the face at 450 px as well as 300 and 120: eye outline, lid edges, mouth corners, teeth, cheeks, ears, hairline. The owner asked for special attention to faces, and this one fills the watch.
- Is he still the same boy as in sad, scared and shy? Do the thinner lines fit the family?
- Does the smile grow without a jump, evenly on both sides, and end warm? Could it be taken for a grimace, a sly look, or a toothache (fingers at the cheeks)?
- Is the calm face at 0-16 and 80-89 friendly, or sad or bored?
- The pointing hands: well drawn, clear of eyes and mouth, joined to the arms? They are partly cut by the round edge at 37-39 and 73-76. Draw a circle of 150 px radius over the frames: does that look natural or wrong?
- In the hold at 40-70, is he alive enough?
- Told apart from "happy" in framing, movement and mouth?
- The second spoken part must be an empty string in both languages.
- The masters and the seven earlier scenes must be unchanged from 4736641.
```

### 30. Polish pass over the pilot scenes

Opus, started 2026-12-26 01:57

```text
You are implementing Task 12b: one polish pass over the finished scenes of the pilot.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-implement.md. Follow them, including the reply format; where the brief says otherwise (pictures, files to commit), the brief wins. Its rule not to change earlier scenes does not apply to the six scenes the brief names, but it does apply to `rig/girl`, `rig/boy`, `feelings/happy` and `feelings/shy`. Your brief is task-12b-brief.md in the same folder, and your report is task-12b-report.md.

- All these scenes are approved and liked. Make the smallest change that cures each point, and look at the frames around it afterwards. If a cure makes a scene worse, take it back and say so.
- Each scene's own section in the Rig record tells how it was built. The earlier artists' reports (task-6-report.md to task-12-report.md) hold the key values.
- Before you change a shared symbol, find every scene that uses it. For example, a symbol used in both scared and shy must not change for scared alone: make a copy with a plain name instead.
- Save after each scene, and export and check one scene before you open the next.
- At the end, compare the document with commit 15d6f2f by content: only what the brief names may differ.

In your reply, list each of the 13 items as done, partly done or skipped, in a few words each. You may use up to 25 lines.
```

Follow-up, 2026-12-26 02:15: Fix round 1: surprised hands jump

```text
Your polish pass was well received: twelve of the thirteen items are better than before and approved. One needs a fix: in "surprised" the hands now jump 76 px between frames 77 and 78.

Read <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-12b-findings-1.md and do exactly that. The same rules apply (art-implement.md): AniCraft MCP commands only, you are the only agent using AniCraft and the browser, run fixLottieOrder after the export, touch nothing else. Another agent is looking at the app on the virtual watch right now and may be running Gradle: if a build is busy, wait for it.

When done:
- Replace task-12b-surprised.png: frames 74-84 in three rows, from commit 15d6f2f, from 5f91705 and new.
- Run `./gradlew.bat :app:testDebugUnitTest` once.
- One new commit (do not amend), only children.anicraft, surprised.json and the plan if its Rig record changes: "Let the surprised hands fall smoothly", ending with: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Append to task-12b-report.md: what you changed, the travel per frame of both hands from 74 to 84, the test command and its output, the size.

Reply in under 12 lines: status, commit, size, largest step in px, test summary, concerns.
```

### 31. Review the polish pass

Opus, started 2026-12-26 02:07

```text
Review Task 12b: one polish pass over six finished scenes. Its 13 items are in task-12b-brief.md. This is a before-and-after check, not a new full review of the scenes.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow its rules for looking, severity and what to leave alone. What the artist was told is in art-implement.md, in the same folder.

- Brief: task-12b-brief.md
- Report: task-12b-report.md. Pictures: task-12b-scared.png, -cry.png, -angry.png, -sad.png, -surprised.png, -smile.png
- Package: review-15d6f2f..5f91705.diff (base 15d6f2f, head 5f91705)

For each item compare the exported file from 15d6f2f (use `git show`, saved outside the repository) with the new one, frame by frame around the change, at full size and at 120 px. Say if it is better, the same or worse. "Worse" is Important.

Look hard at these:
- scared 75-82: is the "please" gone, and does the new way down look natural? The artist mentions elbows near shoulder height at 77-81.
- surprised 77-78: the artist says the hands jump far. A movement or a glitch?
- angry 25-70: Head is lower and the clenched mouth sits higher on the face. Is the face still as good as before, also during the stamps?
- cry 46-68: do the thinner tear pools still read as tears?
- smile: blinks at 82-83 and 7-8, half a second apart across the loop. Too much?
- Also check that `happy.json`, `shy.json`, both masters and the scenes feelings/happy and feelings/shy are unchanged, that nothing outside the brief changed, that 89 matches 0 in all six, and that all six files obey the export rules.

Reply with the report only:
### Items: 1 to 13, each ADDRESSED or NOT ADDRESSED, and better / same / worse, with frame numbers
### New Breakage, with severity
### Out-of-Scope Observations
### Verdict: Approved, or the list still open
```

Follow-up, 2026-12-26 02:18: Re-review: surprised hands fixed

```text
Your finding about the jumping hands in "surprised" led to a fix. Please check it: this is a scoped re-review of that one item, not a new full review.

In <repo>\.superpowers\sdd\2026-12-25-categories-pilot\ :
- Finding: task-12b-findings-1.md
- Claims: the fix report at the end of task-12b-report.md, with the replaced task-12b-surprised.png (three rows: 15d6f2f, 5f91705, new)
- Package: review-68ea236..96de6af.diff (base 68ea236, head 96de6af; read only the plan's part)

Measure the travel of both hands per frame from 74 to 84 as you did before. The artist says two stills, 77 and 78, still look a little like a shrug: judge whether that registers at speed at 120 px, and whether the way down is now better than in both earlier versions. Check that 89 matches 0, the export rules hold, and nothing but the four arm layers of feelings/surprised changed in the document.

The rules in art-review.md apply: look only, no Gradle, no virtual watch (another agent uses it), no other agents.

Reply with the report only:
### Finding Verdict: ADDRESSED or NOT ADDRESSED, with frame numbers. For a partial fix, say if the rest is Important or Minor.
### New Breakage, with severity
### Verdict: Approved, or still open
```

### 32. Task 13a: README and small fixes

Sonnet, started 2026-12-26 02:08

```text
You are implementing Task 13a in the Wear OS app at <repo>: a README section and a handful of small code fixes.

Read first, in .superpowers\sdd\2026-12-25-categories-pilot\ : task-13a-brief.md (your requirements), global-constraints.md, and step 1 of task-13-brief.md. App code is under app/src/main/java/com/example/crittertap/, unit tests under app/src/test/.

Rules
- Another agent is reviewing the drawings right now. Do not use AniCraft or the browser, and do not change, export or reformat anything in app/src/main/assets, tools/ or docs/. Delete the broken test file from item B5 at once.
- Do not touch the virtual watch (emulator-5554), .worktrees/feelings, or the owner's uncommitted files: gradle/libs.versions.toml, everything uncommitted in tools/, taskfile.yaml, and their edits in README.md.
- Branch categories-pilot. Stage by name (README.md only as the brief describes). Never use `git add -A`, `git add .`, `commit -a`, push, stash, reset, amend or switch branches.
- Two commits: "Describe the categories and the children in the README" and "Tidy the leftovers of the categories work". End each message with:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Match the style of the code around you. No new dependency, no extra features.
- Start no other agents or reviewers. If something in the brief turns out wrong or risky, stop and report it.

Write a full report to .superpowers\sdd\2026-12-25-categories-pilot\task-13a-report.md: each item with what you changed, the proofs for B4 and B5 with their output, the README staging check, the Gradle command and its result, files changed.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commits, test summary, anything you left out, concerns, report path.
```

Follow-up, 2026-12-26 02:12: Fix round 1 for README and tests

```text
Your work on Task 13a is sound; the review found one false sentence in the README, which came from my brief, and three small points.

Read <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-13a-findings-1.md and do all four. The same rules apply as before: no AniCraft, browser or virtual watch, nothing changed in assets, tools or docs, and the owner's README edits stay in the working tree and out of the commit (patch against HEAD:README.md, `git apply --cached`, compare the diff before and after).

Then run `./gradlew.bat :app:testDebugUnitTest --tests "*SettingsRepositoryTest" --tests "*CritterCatalogTest"`. Make one new commit (do not amend): "Correct how to change a child in the README", ending with: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Append a fix report to task-13a-report.md: each finding with what you changed, the test command and its output, and the README staging check. Reply in under 10 lines: status, commit, test summary, concerns.
```

### 33. Review Task 13a (code + README)

Sonnet, started 2026-12-26 02:11

```text
Review Task 13a in the Wear OS app at <repo>: a README section and small code fixes. First: does it match its requirements, nothing missing and nothing extra? Then: is it well made?

In .superpowers\sdd\2026-12-25-categories-pilot\ :
- Requirements: task-13a-brief.md, step 1 of task-13-brief.md, global-constraints.md
- Report (unverified claims): task-13a-report.md
- Package: review-5f91705..676522f.diff (base 5f91705, head 676522f)

Check in particular:
- The README section against the real code and the "Rig record" in docs\superpowers\plans\2026-12-25-categories-pilot.md: is every statement true, and could a person who has never opened AniCraft follow it? Compute the export range of one scene by its rule and compare it with the scene order in the plan.
- The README commit holds only the new section. The owner's own edits are still in the working tree, uncommitted.
- Item B2: nothing in the app used `shuffler()` (grep every caller), and the test still tests what it did before.
- Item B3: the artist of this change says a read-back alone cannot detect a wrong key and asserts the stored key name instead. Is that sound, and does the test protect real behaviour? Is the count for a small category clamped in a way that would lose a choice later, when the category has more items?
- Item B5: does the build still work for a normal file, and is the failure message clear? Does the task stay up to date when nothing changed?

Rules: read-only on the working tree, index and branch. No AniCraft and no browser (another reviewer uses them), no virtual watch. The implementer ran the tests on this code; run a single focused test only if reading leaves a specific doubt. Start no other agents.

Severity: Critical and Important mean it cannot be trusted until fixed; polish is Minor.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for what you cannot verify)
### Strengths
### Issues (Critical / Important / Minor), each with a concrete fix
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

Follow-up, 2026-12-26 02:13: Re-review Task 13a fix round 1

```text
Your review of Task 13a led to a fix round. Please check the four fixes: this is a scoped re-review, not a new full review.

In <repo>\.superpowers\sdd\2026-12-25-categories-pilot\ :
- Findings: task-13a-findings-1.md (1 to 4)
- Claims: the fix report at the end of task-13a-report.md
- Package: review-676522f..68ea236.diff (base 676522f, head 68ea236)

The implementer changed the suggested README sentence because the symbol names differ from it. Check the new wording against the symbols in tools/anicraft/shared/children.anicraft (as text) and say if a newcomer would now change a child correctly. Check that the owner's README edits are still uncommitted. The same rules apply: read-only, no AniCraft, browser, virtual watch or other agents.

Reply with the report only:
### Finding Verdicts: each ADDRESSED or NOT ADDRESSED, with file:line
### New Breakage from the fix, with severity
### Verdict: all addressed with no new Critical or Important breakage, or the list still open
```

### 34. Task 13b: check on virtual watch

Opus, started 2026-12-26 02:14

```text
You are doing Task 13b for the Wear OS toy app at <repo>: look at the finished pilot (six feelings and two actions, drawn as animated children) on the virtual watch, and report what you see.

Read first, in .superpowers\sdd\2026-12-25-categories-pilot\ : task-13b-brief.md (your requirements and the safety rules for the owner's virtual watch), global-constraints.md, and task-5b-report.md (how an earlier agent installed, navigated and took screenshots without changing anything). task-6-sheet.png to task-12-sheet.png show what the scenes should look like, and task-12b-*.png the latest changes to six of them.

Notes
- Use only emulator-5554, always with `adb -s emulator-5554`. `adb devices` also lists emulator-5562 as offline: it is not ours, leave it alone.
- Another agent is reviewing the drawings right now with AniCraft and the browser. Use neither.
- Change nothing in the repository. The only files you create there are your report and pictures in the .superpowers folder above, which git ignores, plus the normal build output. No commits. Leave .worktrees/feelings and the owner's uncommitted files alone.
- Look at your screenshots yourself, with the Read tool, before you judge. You are the first to see seven of these eight scenes in the real app, so look critically: an honest list of faults is worth more than a clean report.
- Do it all yourself; start no other agents.

Reply in under 25 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED), build and test result, the eight sizes, what the menu and settings show, one line per scene, every fault you found (with severity and picture), whether the settings file is byte-identical before and after, what you could not check, and the report path.
```

### 35. Task 14: fix stuck poses on Android

Opus, started 2026-12-26 02:38

```text
You are implementing Task 14 in the Wear OS toy app at <repo>: animated children look right in the browser but show stuck body parts on the watch.

Read first, in .superpowers\sdd\2026-12-25-categories-pilot\ : task-14-brief.md (your requirements), task-13b-report.md (the evidence), global-constraints.md, and task-5b-report.md (an earlier fault of the same kind, and how to install and take screenshots safely).

Rules
- Find and confirm the cause before you change anything. If the evidence contradicts the reported cause, stop and report.
- The virtual watch (emulator-5554, always `adb -s emulator-5554`) and the app data on it belong to the owner: install only with `adb install -r` (`-t` if needed). Never uninstall, clear data, run connectedDebugAndroidTest, change a setting, clear the log, or restart the emulator. Save the app's settings file before and after (task-14-settings-before.xml, -after.xml): they must be byte-identical. Leave the app at its menu. Leave emulator-5562 alone.
- Do not use AniCraft, and do not change children.anicraft or anything drawn. The JSON files change only through the build step.
- No new dependency.
- Leave alone the owner's uncommitted files (gradle/libs.versions.toml, everything uncommitted in tools/, taskfile.yaml, their README edits) and .worktrees/feelings.
- Branch categories-pilot. Stage by name. Never `git add -A`, `git add .`, `commit -a`, push, stash, reset, amend or switch branches. End each commit message with:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Start no other agents or reviewers.

At the end run `./gradlew.bat :app:testDebugUnitTest :app:compileDebugAndroidTestKotlin :app:assembleDebug`.

Write a full report to task-14-report.md in the same folder: the confirmed cause with file and property names, the other constructs you checked, the test failing and then passing (command and output), the before-and-after JSON comparison, what you saw on the virtual watch per scene, files changed.

Reply in under 20 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commits, cause confirmed or not, which of the reported faults are gone and which remain, test summary, settings file identical or not, concerns, report path.
```

Follow-up, 2026-12-26 03:05: Task 16: check smile on the watch

```text
Your fix was approved: the reviewer confirmed the cause and found the watch and the browser rules now agree in every frame. One more check, please, with the tools you already have. Look and report only: change no code, drawing or setting, and make no commit.

"Smile" was redrawn as a closed portrait above its name (commit ce05b6e, task-15-brief.md and task-15-report.md in the same folder). The boy's shirt now ends in a curve, and his hands come up from behind it.

1. Build at the current HEAD and install in place on emulator-5554, with the same safety rules as before. Save the settings file as task-16-settings-before.xml and -after.xml; they must be byte-identical.
2. Smile: is the name free and readable, is nothing cut off anywhere, does the hair stay clear of the hint text, do the hands come and go cleanly at 36-41 and 72-77? Match the recorded stills against the browser player with your script, as you did in Task 14. The browser may be in use by a reviewer: if so, use a headless browser outside the shared one, or wait.
3. The same match for "Surprised" frame 65 and its new way down at 74-84.
4. A quick look at one animal, because you did not look at them after the build change.
5. Leave the app at its menu and delete your recordings.

Pictures: task-16-smile.png (a labelled contact sheet of the real app, at least 12 moments, with the name visible). Report: task-16-report.md.
Reply in under 12 lines: status, what you saw for each point, worst match score, faults with severity, settings file identical or not, what you could not check.
```

Follow-up, 2026-12-26 03:18: Task 17: release build on virtual watch

```text
Good work on the last two checks. One more, the last before the owner tries it: the release build on the virtual watch.

Please do <repo>\.superpowers\sdd\2026-12-25-categories-pilot\task-17-brief.md. The uncommitted test changes you noticed were another agent's work and are committed now (HEAD is 8672776).

The point that matters most is number 3: since this build every scene must start at its first frame after a double tap or the bezel.

Reply in under 15 lines: status, one line per point, faults with severity and picture, settings file identical or not, which build is on the watch now, what you could not check.
```

Follow-up, 2026-12-26 05:31: Resume Task 17 from the start

```text
You were cut off by a usage limit, which has now reset. Please carry on with Task 17 (task-17-brief.md).

State I just read: the virtual watch still runs the debug build you installed at 04:06, so the release APK is not installed yet, and there is no task-17-settings-before.xml in the workspace folder. HEAD is still 8672776. So begin at step 1, unless you already have something from before the interruption that you can use. If a screen recording was left on the watch, delete it.

Reply as asked before: under 15 lines, one line per point, faults with severity and picture, settings file identical or not, which build is on the watch now, what you could not check.
```

### 36. Review Task 14 (playback fix)

Opus, started 2026-12-26 02:58

```text
Review Task 14 in the Wear OS toy app at <repo>: a build step and a test that make the watch's Lottie player keep the last keyframe after a hold, and a small change in Settings. First: does it match its requirements, nothing missing and nothing extra? Then: is it well made?

In .superpowers\sdd\2026-12-25-categories-pilot\ :
- Requirements: task-14-brief.md, global-constraints.md. Evidence: task-13b-report.md
- Report (unverified claims): task-14-report.md. Pictures: task-14-fixed.png, task-14-settings.png
- Package: review-96de6af..2b35213.diff (base 96de6af, head 2b35213). The JSON files are single long lines: do not read them in the diff. Compare them with a script: parse both versions and list the differences.

Check in particular:
- The cause, in the lottie-android 6.7.1 source in the Gradle cache: does `setEndFrames` do what the report says, and does `"h": 1` on the last keyframe really keep it, for every kind of property that occurs in our files (position with spatial path, scale, rotation, opacity, shape paths, colours, trim)? Can the added key change what the player shows before that keyframe, or what the browser or AniCraft shows?
- The rule in the build step: does it cover every place the parser drops a keyframe wrongly, and no other? Think of split layers, precomps, masks, and a list with one keyframe.
- Is the build step still safe for a file with other content, idempotent, and does its comment tell the truth? Does the unit test fail for the right reason, and can it miss a case the build step covers, or the reverse?
- The Settings change: small, readable, enough contrast on a watch?

Rules: read-only on the working tree, index and branch; scratch files outside the repository. No AniCraft and no browser (an artist uses them now, and may change smile.json and children.anicraft while you work: compare commits, not the working tree). No virtual watch. The implementer ran the tests on this code; do not run Gradle. Start no other agents.

Severity: Critical and Important mean it cannot be trusted until fixed; polish is Minor.

Reply with the report only, with file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for what you cannot verify)
### Strengths
### Issues (Critical / Important / Minor), each with a concrete fix
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### 37. Review Task 15 (smile portrait)

Opus, started 2026-12-26 03:05

```text
Review Task 15: "Smile" redrawn as a closed portrait bust above its name.

Your instructions are in <repo>\.superpowers\sdd\2026-12-25-categories-pilot\art-review.md. Follow them exactly, including the reply format.

- Brief: task-15-brief.md (it overrides the framing in task-12-brief.md)
- Report: task-15-report.md. Pictures: task-15-sheet.png, task-15-compare.png. How it looked on the watch before: task-13b-actions.png
- Package: review-2b35213..ce05b6e.diff (base 2b35213, head ce05b6e)

Look hard at these:
- Does the bust look intended and pleasant, like a portrait sticker, or like a head on a plate or a cut-off boy? At rest he has no arms below the sleeves: does that disturb, and does it when the hands appear?
- Hands coming in and going out, 36-41 and 72-77: they come up from behind the bust. At 36-37 and 75-77 only fingertips show between jaw and shoulder; at 39-40 and 73 a bit of elbow shows under a sleeve. At speed at 120 px: a movement, or a glitch?
- When he points (44-70): fingertips at the cheeks, clear of mouth and eyes, arms complete, nothing cut at any canvas edge.
- Is everything above y 278 in all 90 frames, and the hair top at y 16 or lower down?
- Is the face as good as before, and the shoulders alive?
- The export rules, plus one more: a last keyframe right after a hold (`"h": 1`) must itself carry `"h": 1`.
- The other nine scenes and both masters must be unchanged from 2b35213.
```

### 38. Final review of the whole branch

Opus, started 2026-12-26 03:05

```text
Do the final review of the whole branch `categories-pilot` in the Wear OS toy app at <repo>.

Your instructions are in .superpowers\sdd\2026-12-25-categories-pilot\final-review.md; follow them exactly. The review package is review-36b4fbe..ce05b6e.diff in the same folder (base 36b4fbe, head ce05b6e). It is very large because of the animation files: search it or use `git diff 36b4fbe ce05b6e -- <path>` for the Kotlin, Gradle, test and Markdown files instead of reading it whole.

Two other agents work at the same time: one looks at the drawings with AniCraft and the browser, one runs the app on the virtual watch. Use none of the three.

Be specific and honest: a real fault found now is worth more than praise. Give file:line and a concrete way it fails for every issue. Mark what you concluded from reading and what you proved.
```

Follow-up, 2026-12-26 03:18: Re-review of the final fix wave

```text
Your final review led to one fix wave. Please check it: a scoped re-review of the fixes, not a new full review.

In <repo>\.superpowers\sdd\2026-12-25-categories-pilot\ :
- What was asked: final-fixes.md (1 to 6 and the release build)
- Claims: final-fixes-report.md
- Package: review-ce05b6e..8672776.diff (base ce05b6e, head 8672776)

Look hard at item 2: the implementer also removes the saved number on reading, because the published version saved "all" animals as 120. Can that ever lose a number a person chose, race with a write, or change what is played for an existing user? And item 1: can `key(critter.id)` flash an empty picture or load a file again where it did not before, and is a single tap really unaffected? Item 3: is random order untouched, also after the bezel?

The same rules: read-only, no virtual watch (another agent uses it), AniCraft or browser, no other agents. You may run the unit tests once.

Reply with the report only:
### Finding Verdicts: each ADDRESSED or NOT ADDRESSED, with file:line
### New Breakage from the fixes, with severity
### Out-of-Scope Observations
### Verdict: ready to hand to the owner for the real-watch check? Yes, or the list still open
```

Follow-up, 2026-12-26 05:31: Resume re-review of the fix wave

```text
You were cut off by a usage limit, which has now reset. Please carry on with the scoped re-review of the fix wave (ce05b6e..8672776, final-fixes.md, final-fixes-report.md) from where you stopped. Nothing has changed since: HEAD is still 8672776. The same questions, rules and reply format as in my last message apply.
```

### 39. Fix wave after the final review

Opus, started 2026-12-26 03:11

```text
You are doing the fix wave after the final review of branch categories-pilot in the Wear OS toy app at <repo>.

Read first, in .superpowers\sdd\2026-12-25-categories-pilot\ : final-fixes.md (your requirements, six items and a release build), global-constraints.md, and task-13a-report.md (how to commit part of README.md without the owner's own edits). App code is under app/src/main/java/com/example/crittertap/, unit tests under app/src/test/.

Rules
- Read the code around each item, and every caller of what you change, before you edit. If a suggested fix is wrong, say so and do the right one.
- Match the style of the code around you. No new dependency, no extra features.
- Another agent is using the virtual watch, and AniCraft holds the drawings: use neither, nor the browser. Do not change assets, tools/ or docs/.
- Leave alone the owner's uncommitted files (gradle/libs.versions.toml, everything uncommitted in tools/, taskfile.yaml, their README edits), .worktrees/feelings, and everything in app/release/.
- Stage by name. Never `git add -A`, `git add .`, `git add README.md`, `commit -a`, push, stash, reset, amend or switch branches. End each commit message with:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
- Start no other agents or reviewers.

Write a full report to final-fixes-report.md in the same folder: each item with what you changed and why, tests failing and then passing (command and output), the README staging check, the release APK's path, size and list of child files, files changed.

Reply in under 20 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commits, one line per item, test summary, release APK path and size, concerns, report path.
```

## Session 2: the full build (from 26 December 2026)

### 40. A1 menu and app changes

Opus, started 2026-12-26 09:55

```text
Task A1 of a Wear OS toddler toy app (Kotlin, Compose for Wear, Lottie). Read first: <repo>\.superpowers\sdd\2026-12-26-categories-full\rules.md (binding) and the plan it names. You own all Kotlin except CritterCatalog.kt and CritterText.kt, plus the Gradle build script. Do not touch AniCraft.

Goal, in the owner's words: "For the menu, add a small icon or lottie animation per button that represents or visually describes the category. Improve the menu design. Remove the hint text and better leave it for the whole animation and the text on the bottom."

1. Menu (ui/MenuScreen.kt). Redesign for a small child who cannot read, on a round watch: each category button shows its icon animation large and clear beside its name, with its own colour, so categories are told apart without reading. Settings stays visually secondary, with its icon. Decide what the cat mascot and title are still worth in the space; keep the first category reachable without scrolling and ideally several visible. Touch targets at least 48 dp, sufficient text contrast, both languages must fit ("Sentimientos" etc.), 192 dp and 227 dp round screens. Up to five looping animations at once on a watch: keep it cheap, e.g. do not animate what is off screen. Icons come from assets `animations/menu/{animals,feelings,things,actions,settings}.json`, which another agent is drawing now (task M1). Build so that a missing file simply shows the button without a picture, and do not create those files yourself. Icons are decorative for accessibility: the label carries the meaning. Things stays hidden while its catalog is empty.
2. Play screen (ui/PlayScreen.kt): remove the hint entirely, with its strings in UiText, its tests and anything left unused (keep the Hint colour if other places use it). Use the freed space for the animation: make it as large as possible without its canvas content (y 12 to 278 of 300, within 175 px of the centre) being cut by the round screen or meeting the name at the bottom. The "no voice" notice at the top must still be readable and tappable when it applies. Update device-test sources to match so they compile (`:app:compileDebugAndroidTestKotlin`), but do not run them.
3. Settings button needs the same guard against a double press as the category buttons (CritterApp.kt).
4. Older fault: turning the bezel sometimes moves one item, then two. Find the root cause in the rotary handling before fixing; add a unit test if the logic can be tested without a device.
5. The Gradle step `fixLottieOrder` repairs AniCraft exports for the Android player. Until now those files live only in subfolders; 30 new animals will be exported by AniCraft straight into assets/animations/<id>.json, and the menu icons into assets/animations/menu/. Make sure all of these are repaired, and that the existing 120 animals and the 8 finished scenes stay byte for byte unchanged. Also check any test that walks the assets copes with animations/menu/, whose files are not catalog items.

Run the full unit tests and a release build. For seeing the screens: do not use a running emulator; if a second Wear AVD exists (`emulator -list-avds`) that is not running, you may start it yourself, note its serial, use `adb -s` for every command, and stop it afterwards. Otherwise say the screens were not seen. Save screenshots in the task folder as A1-*.png and look at them critically in both languages. If the menu icons have landed by then, include them; otherwise say so and I will send you back for a second look.

Commit in sensible steps. The README has uncommitted owner edits: do not edit it, but list in your report what in it is now out of date.
```

Follow-up, 2026-12-26 10:02: Menu icons landed, include them in A1

```text
The five menu icons are committed (efd2be4) in assets/animations/menu/. Include them in task A1 and in your screenshots. Frame 0 is each icon's clearest pose, so a still first frame works for icons that should not animate. The five have pale contours and were checked on black, #2E7D32, #1565C0 and #3a3a3a; check other button colours yourself. Not yet seen in the Android player: please look at that if you can start an AVD of your own.
```

Follow-up, 2026-12-26 10:19: Settings migration and growth-proof tests

```text
Follow-up to A1: the catalog now has 125 animals and 3 tests in SettingsRepositoryTest fail because 120 is written into them. There is a real fault behind it: older versions saved "everything" as the number 120, which now reads as a choice of 120, so those users miss the new animals.

1. SettingsRepository: give Animals its own key, `catalog_size_animals`, like the other categories. On start, if the old `catalog_size` exists, carry its number over once and remove the old key; if it was 120 or more (everything at that time), save nothing, so everything plays. A new, deliberate choice of 120 out of 150 must survive a restart. Check the order of initialisation: itemCounts is read in a property initialiser.
2. Make all tests independent of how many items a category has: over the next days Things grows from 0 to 200, Feelings to 36, Actions to 60, Animals to 150, in batches. The test that relies on the new categories having fewer than 10 items will break at the next batch. Look for the same assumption in the other test classes and in main code.
3. Add tests for the carry-over: 40, 120, a restart afterwards, and a new choice of 120.

A reviewer (RA1) is reading your earlier commits and running the app meanwhile, so touch nothing else. An artist is adding catalog lines at the same time; if a build fails there, wait and rerun. Run the full unit tests, commit, and report briefly.
```

Follow-up, 2026-12-26 10:31: Fix round 1 from review RA1

```text
Fix round 1 for A1. The reviewer ran your commits on an own virtual watch: menu, icons, bezel and guards work. Screenshots are RA1-*.png in the task folder. Please fix in PlayScreen.kt:
1. Important: the no-voice notice is a grey slab 48 dp high over the animal's head, because heightIn(min = 60.dp) on AnimatedVisibility reaches the Text and its background fills it (RA1-384-novoice-es.png). Keep the 60 dp touch area, but shrink the pill to its text, for example with a Box aligned to the top centre inside. Also give it role Button.
2. Important: the shoes of "Cry" touch the name (RA1-zoom-shoes-name.png, RA1-zoom-shoes-name-largefont-454.png); that drawing ends near y 281, not 278. Use DRAWING_BOTTOM = 131f and keep about 2 dp free above the name.
3. Test: in PlayScreenMathTest use the real constants instead of copies of 138/128/175, and add 213 dp and a 40 dp name line.
4. Rounded corners of the first and third menu button are slightly clipped by the round edge (RA1-454-menu-en.png): fix only if it is a one-line change without making the pictures smaller; otherwise leave it.
Leave the smooth-crown jitter and the untested guard as they are.
You may see the result on Android: create a temporary AVD named critter_check from an installed Wear image on port 5570, use adb -s for everything, and stop and delete it afterwards. Never touch emulator-5554 or emulator-5562. Look at the notice and at "Cry" in Spanish at 384 px and 454 px, with font scale 1.0 and 1.24, and at the menu with four categories if Things has items by then. Save as A1-fix-*.png. Run the unit tests, commit, report briefly.
```

### 41. W1 wording for 318 items

Sonnet, started 2026-12-26 09:56

```text
Task W1: write the wording for all new items of a toddler toy watch app that names and describes an animation aloud in English and Spanish. Read first: <repo>\.superpowers\sdd\2026-12-26-categories-full\rules.md (binding), the plan it names (the 30 animals), and the "App" and "Words" sections of the spec. Then read app/src/main/java/com/example/crittertap/data/CritterText.kt and CritterCatalog.kt and app/src/test/java/com/example/crittertap/data/CritterTextTest.kt for the exact form, tone and rules. Do not edit any Kotlin.

Write one file: .superpowers/sdd/2026-12-26-categories-full/words.md, with sections Animals (30, plan order), Feelings (the 30 not yet in the catalog, spec order), Actions (the 58 not yet in it, spec order), Things (200). Order Things most familiar first: the spec's 30 starting words, then the rest with letters mixed. In each section give three fenced Kotlin blocks ready to paste: the catalog lines `critter("things/ball", 0xFF......),` ; the English map lines ; the Spanish map lines. Ids: animals plain (`wild_boar`), others `feelings/x`, `actions/x`, `things/x`, lower case with underscores for spaces and hyphens (`lie_down`, `x_ray`, `yo_yo`).

Rules:
- Feelings and actions: each word has one child, by its place in the spec's FULL list (counting the finished ones): odd = girl, even = boy. In each section start with a table of id, place, girl/boy. Text must agree: she/he in English, and Spanish gender ("Cansada" for a girl, "Cansado" for a boy).
- Descriptions: one short, concrete sentence describing something visible that an animator can draw in a 3-second loop, following the existing form "Happy. She ...". Think of the drawing: these sentences also guide the artists. Things: say what it does or is for. No brand names, nothing frightening or unsafe to imitate (knife, matches, iron, saw, oven: a neutral or careful sentence).
- Noise: animals must always have one, spelled as the voice should say it. Things and actions only when there is an obvious sound ("Vroom!"); otherwise "". Spanish noises are Spanish ones.
- Spanish natural for Latin America and Spain alike where possible, correct accents and ¡ ¿ marks. Labels unique within a category in each language (watch for: clock/watch both "reloj", glass/cup, coat/jacket, purse/wallet, pan/pot, couch/bench, comb the action and comb the thing are in different categories so may match). New animal labels must also differ from the 120 existing ones in both languages. Labels must fit one line on a watch: about 18 characters at most.
- Accent colour: opaque 0xFF......, tied to the item, light enough to read as text on black (contrast at least 4.5:1).

Then verify with a small throwaway script in the scratch or temp folder, not in the repo: counts 30/30/58/200, the same ids in the three blocks, no duplicate labels per category and language (animals against existing too), contrast, label length, no Spanish sentence equal to the English one, noises present for animals. Re-read all the Spanish once for gender and accents. Do not commit (the folder is a working folder). Report counts, results of the checks, and any word you were unsure about.
```

### 42. M1 menu icon animations

Opus, started 2026-12-26 09:56

```text
Task M1: draw five small looping menu icons for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. Read first: <repo>\.superpowers\sdd\2026-12-26-categories-full\rules.md (binding, including its "Art lane" section and the notes it points to) and the plan it names ("Menu icons" contract).

You hold the art lane alone. The open AniCraft document is a blank, unsaved, not dirty one: make the new document there (stage 300 x 300, 30 fps, black background so you see what the watch shows) and save it as tools/anicraft/shared/menu.anicraft. Do not change children.anicraft; you may open it to look at the children, but its symbols cannot be linked across documents, so draw a simple face here.

Scenes and files (animations/menu/<name>.json, create the folder first):
- menu/animals: a friendly animal head, recognisable at once as an animal, in the spirit of the app's cat (assets/animations/cat.json; view it in the preview). An ear flick or blink.
- menu/feelings: one child's face that changes from happy to sad or surprised and back, so it says "feelings" and not just "a smiley". Bold and simple.
- menu/things: a few everyday objects a child knows (for example a ball, a block and a cup) with one small playful motion. No faces on objects.
- menu/actions: a child in clear action, such as jumping with arms up. It must differ from feelings by its silhouette alone: whole body, not a face.
- menu/settings: a gear turning gently, calm and neutral, plainly secondary.

They are shown at only about 32 to 48 dp (roughly 64 to 96 px), on coloured or dark buttons: few, big shapes, thick outlines, strong colours, a pale contour so each works on both dark and mid-tone backgrounds, and fill the canvas well. One set: same line weight, same light, same amount of motion. Several loop at the same time on a watch, so keep the layers few and each file at most 40,000 bytes. Motion should be small and calm, with a rest, not five things jumping.

Look at each exported file in the browser at 300 px and at 64 px on black, on #2E7D32-like green and on a mid blue, at many frames including the loop from 89 to 0. Ask of each at 64 px: would a child of four know what it is? Redraw what fails. After export, run fixLottieOrder and check that each shape's "ty" really comes first in your files: another agent is extending that step to more folders at this moment, so if it does not reach menu/ yet, say so in the report instead of editing Gradle files or the JSON.

Save .superpowers/sdd/2026-12-26-categories-full/M1-sheet.png (all five at 300 px and 64 px, several frames). Commit only menu.anicraft and the five JSON files. In M1-report.md record sizes, layer counts, and any AniCraft lesson useful to artists who will next draw 30 animals and 200 objects.
```

### 43. N1 first five new animals

Opus, started 2026-12-26 10:02

```text
Task N1: draw and animate the first five of 30 new animals for a toddler toy on a round Wear OS watch, using only the AniCraft MCP, and work out the recipe the next five batches will follow. Ids: chick, unicorn, crow, worm, wild_boar.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding, with the "Art lane" notes it points to), M1-report.md (drawing recipe and AniCraft traps), and the five entries in words.md. Then the plan docs/superpowers/plans/2026-12-26-categories-full.md.

You hold the art lane alone. menu.anicraft is open and saved; create a new document, tools/anicraft/shared/animals.anicraft, 300 x 300, 30 fps, black background, one scene per id. Leave the owner's tools/anicraft/*.anicraft alone (you may open them to look, never save).

1. Study the style. In the browser look at about twelve existing animals (assets/animations/<id>.json: cat, dog, duck, pig, horse, owl, fox, vulture, snake, hen, zebra, penguin): proportions, outline, eyes, shading, size on the canvas, amount of motion. New animals must look like they belong to that family, at its best level or better.
2. Draw the five, whole body, big head, friendly face, one clear signature that names the animal, and a short motion that matches its sentence in words.md (the chick pecks, the worm wiggles, and so on) plus a blink. Tell-apart pairs: chick/hen/duck, unicorn/horse, crow/vulture, worm/snake/caterpillar, wild_boar/pig: compare them side by side at 120 px. The crow and other dark ones need the pale contour. If the drawing ends up differing from the sentence, change the drawing.
3. Target size per file: under 80,000 bytes, hard limit 150,000.
4. Export to app/src/main/assets/animations/<id>.json (no category prefix), then fixLottieOrder. Check your five are really repaired ("ty" first, last keyframe after a hold marked) and that no other animal file changed; another agent is extending that step right now. If it does not reach them yet, do not edit Gradle or JSON: finish the drawings and report it.
5. Add the catalog lines after `okapi` in CritterCatalog.kt, in plan order, and the wording to both maps in CritterText.kt, word for word from words.md. New animals have no recording, so no soundRes. Check the English and Spanish of these five as you go and report anything wrong. Run the full unit tests; if a test fails because of another agent's half-finished file, wait and rerun.

Save N1-sheet.png (each animal at six well-chosen frames, 300 px and 120 px, on black) and N1-compare.png (the tell-apart pairs at 120 px). Look at every frame around fast motion and at the loop. Fix what is stiff, broken or ambiguous before you report.

Commit your files only: animals.anicraft, the five JSON files, CritterCatalog.kt, CritterText.kt. Write N1-report.md with sizes, and a section "Recipe for the next animals": canvas proportions, colours, line widths, reusable symbols by exact name (eyes, lids, beaks and so on, in a Library folder "Shared"), command order that worked, and time-wasters to avoid. A less experienced artist must be able to follow it.
```

### 44. Review A1 and check on own AVD

Opus, started 2026-12-26 10:06

```text
Task RA1: review the app changes of task A1 in a toddler toy for Wear OS, and look at them running. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding). Commits: f116d86, 59c7931, 158a6ff (base efd2be4). The owner asked: "For the menu, add a small icon or lottie animation per button that represents or visually describes the category. Improve the menu design. Remove the hint text and leave it for the whole animation and the text on the bottom." The task also asked for: a double-press guard on Settings, a root-cause fix for bezel clicks that move one then two items, and that fixLottieOrder repairs AniCraft exports anywhere under assets/animations while the 120 animals and 8 finished scenes stay byte for byte unchanged. The browser mock-ups A1-mockup-not-device-*.png in that folder are the author's; the author never saw the screens on Android.

You are read-only on the repository: change no source file and commit nothing. Another agent is drawing with AniCraft and the browser at the same time: use neither. Building in the shared tree is fine; if it fails in CritterCatalog.kt or CritterText.kt, wait and retry.

Part 1, the running app. The owner's emulator (emulator-5554, AVD Wear_OS_XL_Round) is in use: never install on it, control it or stop it. Make your own temporary AVD named critter_check from a Wear system image that is already installed (download nothing); small round 384 or 396 px first, then change the size with `wm size`/`wm density` or a second profile for a 454 px one. Start it on another port, `adb -s <serial>` for every command, and at the end stop it and delete only that AVD. If this cannot work, say why and go on with part 2.
Check with screenshots, and look at them: the menu at rest and scrolled, English and Spanish; that the icons really draw and move in the Android player and match their browser look (sheet M1-sheet.png); five animals, all six feelings and both actions on the play screen: nothing cut by the round edge, nothing touching the name, no hint; long names such as "Pájaro carpintero"; the no-voice notice, readable and tappable; one simulated bezel click = one item, many clicks in both directions (`adb shell input rotaryencoder scroll`, or say if the image cannot do it); fast double press on Settings and on a category; frame times of the menu with `dumpsys gfxinfo` (an emulator, so only a hint). Things is hidden while empty: judge it from the code only.

Part 2, the code. Read the diff and the code around it for correctness: list state and process recreation, stageFit at 192, 213 and 227 dp and with a large system font, rotary step when the scale factor is odd, accessibility labels, leftovers of the hint, whether the tests test something real, the Gradle step's up-to-date checks when only one file changes.

Save screenshots as RA1-*.png in the task folder. Reply in under 40 lines: what you saw running and what you could not check; findings as Critical / Important / Minor with file:line or screenshot and a concrete fix; verdict Approved or Needs fixes.
```

### 45. Review of N1 animals

Sonnet, started 2026-12-26 10:19

```text
Task RN1: review five new animated animals (chick, unicorn, crow, worm, wild_boar; commit 90629ff) of a toddler toy for a round Wear OS watch. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers look at files), N1-report.md and the five entries in words.md. Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the author's report as unverified claims.

Render the exported files app/src/main/assets/animations/<id>.json yourself with the lottie-web copy the project's preview uses (tools/preview), on black, at 300 px and 120 px, as contact sheets: every third frame of the loop, every frame where something moves fast, and 88, 89, 0, 1. Look at the pictures critically.
Check:
- Would a child of four name the animal, and tell it from its look-alikes already in the app (hen, duck, horse, vulture, snake, caterpillar, pig)? Does the motion match the sentence in words.md?
- Breaks: parts coming apart, popping, flickering, sliding feet, stiff or frozen stretches, a jump at the loop. The worm's wiggle in every frame: its author looked at every fourth only.
- Also at fractional frames (n + 0.5) around the fast motion: the app draws these animals between whole frames, unlike the children. If joints open or parts lag there, say exactly where; the choice is then whole-frame drawing for them too.
- File: ip 0, op 90, fr 30, 300 x 300, under 80,000 bytes, drawing inside y 12-278, "ty" first in shapes.
- CritterCatalog.kt and CritterText.kt: five lines each, at the right place, equal to words.md; and whether the English and Spanish are natural and correct for a small child. (Two changes are already decided and need no mention: crow "¡Cra! ¡Cra!", boar "el lomo erizado".)

Save your best sheet as RN1-sheet.png in the task folder. Reply in under 25 lines: findings as Important / Minor with id, frame and a concrete fix; what you did not check; verdict Approved or Needs fixes. Do not pad with praise or taste.
```

### 46. T1 first ten things

Opus, started 2026-12-26 10:19

```text
Task T1: draw and animate the first ten of 200 everyday objects for a toddler toy on a round Wear OS watch, using only the AniCraft MCP, and work out the recipe that less experienced artists will follow for the other 190. Ids: things/ball, things/car, things/chair, things/table, things/spoon, things/cup, things/bed, things/book, things/shoe, things/door.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), N1-report.md (recipe and AniCraft facts), M1-report.md, the ten entries in words.md, and N1-sheet.png and M1-sheet.png for the look. Then "Things" under "Art" in the spec.

You hold the art lane alone. animals.anicraft is open and saved. Create the things_<kind>.anicraft documents these ten need, 300 x 300, 30 fps, black background, one scene per id.

What makes a good one
- One object, large and centred, filling the canvas well (y 12 to 278), the most typical form a child knows, in strong clear colours, with outlines, highlights and roundness of the same family as the animals. No faces.
- A small motion that explains it and matches its sentence in words.md: the ball bounces and squashes, the car's wheels turn and it bobs, the cup steams, the book's page turns, the door opens a little and closes. For things that do not move by themselves (chair, table, spoon) find a simple idea that shows their use, without people: a teddy or cushion plops onto the chair, a plate lands on the table, soup in the spoon. The object stays the clear subject and the extra stays small.
- Interesting throughout the 3-second loop, not one twitch and then nothing; calm enough to look at for a while. Clean loop.
- Recognisable at 120 px from the still picture alone: ask what a child of four could take it for instead.
- Under 40,000 bytes each, hard limit 100,000: there will be 200.

Then export to app/src/main/assets/animations/things/<id>.json (create the folder), run fixLottieOrder, and look at all 90 frames in the browser. Add the ten catalog lines to the empty `things` list and the wording to both maps, word for word from words.md; report wrong wording. In the same Kotlin file apply two decided corrections to the Spanish: crow noise "¡Cra! ¡Cra!", and wild_boar "el lomo erizado" in place of "el lomo peludo" (and in words.md). Run the full unit tests. Another agent is fixing SettingsRepository and its tests now, so failures in SettingsRepositoryTest are known: do not touch it, rerun at the end, and report what still fails. With Things filled, its button appears in the menu; you need do nothing for that.

Save T1-sheet.png (six frames each, 300 px, and 120 px). Commit only your documents, the ten JSON files, CritterCatalog.kt and CritterText.kt. Write T1-report.md: sizes, and "Recipe for the next things" with the look (sizes, line widths, palette), motion ideas per kind of object, shared symbols by name and document, the command order and time-wasters. End it with a table that assigns the other 190 ids to the ten documents and suggests the motion of each in a few words, grouped into batches of about ten that share a document, with the most familiar groups first: the next artists will work from it.
```

### 47. N2 five more animals

Sonnet, started 2026-12-26 11:09

```text
Task N2: draw and animate five more animals for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. Ids, in catalog order after wild_boar: stork, dragonfly, clownfish, pufferfish, hermit_crab.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), N1-report.md (its recipe is your method: shared symbols, command order, numbers, time-wasters), the "Recipe" part of T1-report.md (time-wasters, and the checking page view.html), the five entries in words.md. Look at N1-sheet.png: that is the quality to match in drawing, appeal and liveliness, and the family look to keep.

You hold the art lane alone. things_clothes.anicraft is open and saved; open tools/anicraft/shared/animals.anicraft and add your scenes at the end.

1. First two small repairs in finished scenes, then export those two again and compare: wild_boar frames 42-57, a stray pale spike between head crest and back crest beside the right ear (hide it behind the head or join it to the back crest); chick frames 14-16 and near 27, the wings stick out at eye level like ears while it pecks (lower them about 15 px there).
2. Look at three to five existing animals nearest to yours in the browser (flamingo, pelican, bee, butterfly, goldfish, crab, lobster, snail). Yours must be told apart from them at 120 px.
3. Draw each still picture first and judge it at 300 and 120 px before animating. Redraw until the silhouette and the one strong signature are right: the stork's long red legs and beak, the dragonfly's four long clear wings and thin body, the clownfish's white bands, the pufferfish's change from small to a big spiny ball, the hermit crab peeping out of a spiral shell. Then a motion that matches its sentence in words.md, lively through the whole loop, with a blink.
4. Under 80,000 bytes each. Export, fixLottieOrder, then look at all 90 frames of each and at the loop. Fix what is stiff, broken, popping or ambiguous.
5. Catalog lines and both wordings, word for word from words.md. Full unit tests.

Every browser wait needs a time limit. Save N2-sheet.png (six frames each at 300 px, and 120 px) and N2-compare.png (look-alikes at 120 px). Commit your files only: animals.anicraft, the seven JSON files, CritterCatalog.kt, CritterText.kt. Write N2-report.md: sizes, new reusable symbols, anything the recipe got wrong or left out. Be honest about which of the five is weakest and why.
```

### 48. Review T1, run new art on Android

Sonnet, started 2026-12-26 11:09

```text
Task RT1: review ten new animated objects (things/ball, car, chair, table, spoon, cup, bed, book, shoe, door; commits 7528732 and 0c022c5) of a toddler toy for a round Wear OS watch, and see them, five new animals (chick, unicorn, crow, worm, wild_boar) and the four-category menu in the real app. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), T1-report.md and the ten entries in words.md. Change and commit nothing in the repository. Treat the author's report as unverified claims.

Part 1, on Android: the browser and Android's Lottie player differ, and this art has never been seen on Android. An artist is changing chick, wild_boar and the Kotlin catalog at the same time, so build commit 0c022c5 in a temporary git worktree outside the repository folder (copy local.properties and the owner's uncommitted gradle/libs.versions.toml into it if the build needs them) and remove that worktree afterwards. Create a temporary AVD named critter_check from an installed Wear image on port 5570, use adb -s for everything, and stop and delete it afterwards. Never touch emulator-5554 or emulator-5562. At 384 px and 454 px:
- the menu with four categories, at rest and scrolled, English and Spanish: clear, icons moving, Settings reachable;
- all ten things and the five animals on the play screen, several moments of each loop. Compare with the browser look. Look hardest at the book and the door: only they use skew, which many later objects would reuse. Anything missing, misplaced, popping, or touching the name or the round edge?
- in Settings the count row of Things works, and Things in sequential order runs A to Z in both languages.

Part 2, the art, from the exported files with your own headless browser: every third frame, all frames of fast motion, and 88, 89, 0, 1, also half frames where parts turn. Would a child of four name the object from a still at 120 px? Does the motion explain it and match its sentence? Breaks, dead stretches, jumps? File rules: ip 0, op 90, fr 30, 300 x 300, under 100,000 bytes, inside y 12-278.

Part 3: catalog and text lines equal words.md and stand in its order; English and Spanish natural for a small child.

Save the most telling pictures as RT1-*.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; say plainly whether skew is safe on Android; what you did not check; verdict Approved or Needs fixes.
```

### 49. N3 five more animals

Sonnet, started 2026-12-26 11:23

```text
Task N3: draw and animate five more animals for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. Ids, in catalog order after hermit_crab: armadillo, anteater, axolotl, orangutan, capybara.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), N1-report.md (its recipe is your method), N2-report.md (reusable symbols and corrections to the recipe), the time-wasters in T1-report.md and its checking page view.html, and the five entries in words.md. Look at N1-sheet.png and N2-sheet.png: that is the quality to match in drawing, appeal and liveliness, and the family look to keep.

You hold the art lane alone. tools/anicraft/shared/animals.anicraft is open and saved; add your scenes at the end.

1. First two touch-ups in finished scenes, then export them again and look at all their frames: stork, the legs are too short for "long red legs" (make them clearly longer, about a third of the whole height, by making body and neck a little smaller or higher; keep feet and head inside y 12-278); dragonfly, the body looks thick and the wings grey (thinner, longer tail, smaller chest, wings a lighter and clearer blue).
2. Look at the nearest existing animals in the browser (hedgehog, porcupine, badger, salamander, monkey, gorilla, beaver, hamster, guinea_pig, bear). Yours must be told apart from them at 120 px.
3. Draw each still picture first and judge it at 300 and 120 px before animating. Redraw until the silhouette and the one strong signature are right: the armadillo's banded shell and its change into a ball, the anteater's very long snout and bushy tail with the tongue flicking out to ants, the axolotl's pink feathery gills and wide smile, the orangutan's long shaggy orange arms hanging from a branch, the capybara's blunt square muzzle and calm half-smile, sitting in water. Then a motion that matches its sentence in words.md, lively through the whole loop, with a blink.
4. Under 80,000 bytes each. Export, fixLottieOrder, then look at all 90 frames of each and at the loop. Fix what is stiff, broken, popping or ambiguous.
5. Catalog lines and both wordings, word for word from words.md. Full unit tests.

Save N3-sheet.png (six frames each at 300 px, and 120 px, plus the two touched-up ones) and N3-compare.png (look-alikes at 120 px). Commit your files only: animals.anicraft, the JSON files you exported, CritterCatalog.kt, CritterText.kt. Write N3-report.md: sizes, new reusable symbols, new lessons only. Say which of the five is weakest and why.
```

### 50. N4 five more animals

Sonnet, started 2026-12-26 11:39

```text
Task N4: draw and animate five more animals for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. Ids, in catalog order after capybara: lynx, manatee, pangolin, tapir, chipmunk.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), N1-report.md (its recipe is your method), N2-report.md and N3-report.md (reusable symbols, corrections, lessons), the time-wasters in T1-report.md and its checking page view.html, and the five entries in words.md. Look at N1-sheet.png, N2-sheet.png and N3-sheet.png: that is the quality to match in drawing, appeal and liveliness, and the family look to keep.

You hold the art lane alone. tools/anicraft/shared/animals.anicraft is open and saved; add your scenes at the end.

1. First one repair in a finished scene: the anteater's bushy tail is cut by the right edge of the canvas in some frames (its swing passes x 300). Move or shrink the tail or its swing so all outlines stay inside x 3-297, export again, look at all 90 frames. Keep your own animals inside x 3-297 and y 12-278 at every frame too.
2. Look at the nearest existing animals in the browser (cat, leopard, cheetah, seal, walrus, whale, hedgehog, armadillo, elephant, anteater, squirrel, hamster). Yours must be told apart from them at 120 px.
3. Draw each still picture first and judge it at 300 and 120 px before animating. Redraw until the silhouette and the one strong signature are right: the lynx's long black ear tufts, cheek ruff and short tail; the manatee's round grey body, paddle tail and blunt whiskered snout, munching sea grass; the pangolin's overlapping scales like a pine cone, small head and long tail; the tapir's short bendy trunk-like nose and its dark front with a white saddle; the chipmunk's stripes along back and face and cheeks that fill up with nuts. Then a motion that matches its sentence in words.md, lively through the whole loop, with a blink.
4. Under 80,000 bytes each. Export, fixLottieOrder, then look at all 90 frames of each and at the loop. Fix what is stiff, broken, popping or ambiguous.
5. Catalog lines and both wordings, word for word from words.md. Full unit tests, after your last change.

Save N4-sheet.png (six frames each at 300 px, and 120 px) and N4-compare.png (look-alikes at 120 px). Commit your files only: animals.anicraft, the JSON files you exported, CritterCatalog.kt, CritterText.kt. Write N4-report.md: sizes, new reusable symbols, new lessons only. Say which of the five is weakest and why.
```

### 51. Review of N2 and N3 animals

Sonnet, started 2026-12-26 11:39

```text
Task RN23: review ten new animated animals of a toddler toy for a round Wear OS watch: stork, dragonfly, clownfish, pufferfish, hermit_crab, armadillo, anteater, axolotl, orangutan, capybara, plus the repaired chick and wild_boar. Judge them as of commit 04e566a (read files with `git show 04e566a:<path>`, because an artist is working in the tree now). Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), N2-report.md, N3-report.md and the entries in words.md. Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the authors' reports as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, at 300 px and 120 px, as contact sheets: every third frame, every frame where something moves fast or a drawing is swapped, and 88, 89, 0, 1. Also half frames (n + 0.5) around fast motion: the app draws these animals between whole frames.
Check:
- Would a child of four name the animal, and tell it from its look-alikes in the app? Does the motion match the sentence in words.md?
- Breaks: parts coming apart, popping, flickering, sliding feet, stiff or frozen stretches, a jump at the loop. Look hard at the swaps: armadillo to ball and back, pufferfish growing, hermit crab going in and out.
- Anything cut by the canvas edge (known already: the anteater's tail on the right).
- File: ip 0, op 90, fr 30, 300 x 300, under 80,000 bytes, drawing inside y 12-278, "ty" first in shapes.
- Catalog and text lines at the right place and equal to words.md; English and Spanish natural and correct for a small child, and true of the animal.
- chick: do the wings still look like ears while it pecks? wild_boar: is the stray spike near the right ear gone (frames 42-57)?

Save your most telling sheet as RN23-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; what you did not check; verdict Approved or Needs fixes. No praise, no taste.
```

### 52. Fix round for the new animals

Sonnet, started 2026-12-26 11:51

```text
Task FN1: repair finished animal animations of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. The work list is <repo>\.superpowers\sdd\2026-12-26-categories-full\RN23-findings.md: 12 findings, the Important ones (1, 2, 3, 11, 12) first; all are to be done.

Read first, in the same folder: rules.md (binding; "Art lane" and "Added after N1"), the recipe in N1-report.md, the lessons in N2-report.md, N3-report.md and N4-report.md, the time-wasters in T1-report.md and its checking page view.html. RN23-sheet.png and N4-sheet.png show the faults.

You hold the art lane alone. tools/anicraft/shared/animals.anicraft is open and saved. The findings give a suggested cure; if another works better, use it, but the fault must be gone. For each animal: look at the faulty frames, repair the scene, export, fixLottieOrder, then look at all 90 frames plus the half frames around swaps and fast motion (the app draws these animals between whole frames) at 300 px and 120 px. For lynx and tapir redraw the still picture until it is right before touching the motion: photos in your mind, not the present drawing, are the measure. A repair must not bring a new fault: compare with the version before.

Limits: inside x 3-297 and y 12-278 at every frame, under 80,000 bytes each, frame 89 = frame 0. No change to ids, wording or catalog. Run the full unit tests after the last export.

Save FN1-sheet.png with before and after for each finding, frame numbers written on it. Commit only animals.anicraft and the JSON files you exported again. Write FN1-report.md: per finding what you did and what you now see at the frames named; anything not fully cured said plainly.
```

### 53. Review of N4 animals

Sonnet, started 2026-12-26 11:51

```text
Task RN4: review five new animated animals of a toddler toy for a round Wear OS watch: lynx, manatee, pangolin, tapir, chipmunk, and the repaired anteater. Judge them as of commit 5023e57 (read files with `git show 5023e57:<path>`, because an artist is working in the tree now). Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), N4-report.md and the five entries in words.md. Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the author's report as unverified claims. Already known and being repaired, so leave them out: the lynx's ear tufts look like horns, the tapir's nose looks like an elephant's trunk.

Render the exported files with the lottie-web copy of tools/preview, on black, at 300 px and 120 px, as contact sheets: every third frame, every frame where something moves fast or a drawing is swapped (chipmunk cheeks and acorn, manatee grass, lynx mouth, pangolin scales), and 88, 89, 0, 1. Also half frames (n + 0.5) around fast motion: the app draws these animals between whole frames.
Check: would a child of four name the animal and tell it from its look-alikes in the app (pangolin/hedgehog/porcupine/armadillo, manatee/seal/walrus/hippo, chipmunk/squirrel)? Does the motion match the sentence? Breaks, pops, flicker, sliding feet, frozen stretches, a jump at the loop, anything cut by the canvas edge? File rules: ip 0, op 90, fr 30, 300 x 300, under 80,000 bytes, inside y 12-278, "ty" first. Catalog and text lines at the right place, equal to words.md, natural and correct in English and Spanish, and true of the animal and of the drawing.

Save your most telling sheet as RN4-sheet.png in the task folder. Reply in under 20 lines: findings as Important / Minor with id, frame and a concrete fix; what you did not check; verdict Approved or Needs fixes. No praise, no taste.
```

### 54. N5 five more animals

Sonnet, started 2026-12-26 12:02

```text
Task N5: draw and animate five more animals for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. Ids, in catalog order after chipmunk: ferret, wombat, tasmanian_devil, gecko, cricket.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), N1-report.md (its recipe is your method), the lessons in N2-report.md, N3-report.md, N4-report.md and FN1-report.md, the time-wasters in T1-report.md and its checking page view.html, and the five entries in words.md. Look at N1-sheet.png, N3-sheet.png and N4-sheet.png: that is the quality to match in drawing, appeal and liveliness, and the family look to keep.

You hold the art lane alone. tools/anicraft/shared/animals.anicraft is open and saved; add your scenes at the end.

1. First one repair: armadillo, around frames 26-30 and 64-67. The head now shrinks to a tiny head lying in front of the shell. Instead let it slide right at nearly full size BEHIND the shell until it is hidden (a head layer below the shell layer for those frames, swapped in while head and shell do not overlap or where the swap cannot be seen), the legs tucking up with it, then the ball; and the reverse on the way out. No tiny head and no headless shell standing on legs at any frame or half frame. Look at every frame and half frame of 20-34 and 60-72.
2. Look at the nearest existing animals in the browser (otter, meerkat, skunk, bear, koala, badger, hamster, iguana, chameleon, salamander, locust, ant). Yours must be told apart from them at 120 px.
3. Draw each still picture first and judge it at 300 and 120 px before animating. Think of photos of the real animal, not of a generic cartoon. Redraw until the silhouette and the one strong signature are right: the ferret's long tube of a body, arched in a hop, with a pale face and dark mask; the wombat's barrel body, tiny ears, broad flat nose and short legs; the Tasmanian devil's black coat with the white chest band, pink ears and open mouth, cheeky and not frightening; the gecko's big round toe pads and wide eyes, clinging to a wall or leaf, tongue out; the cricket's long folded hind legs and very long feelers, rubbing its wings to sing with a few notes. An exaggerated signature must not turn into another animal: a lynx's ear tufts became horns and a tapir's nose an elephant's trunk in the last batch. Then a motion that matches its sentence in words.md, lively through the whole loop, with a blink.
4. Under 80,000 bytes each, inside x 3-297 and y 12-278 at every frame. Export, fixLottieOrder, then look at all 90 frames of each, half frames at swaps and fast motion, and the loop. When a drawing is swapped for another (a ball, an open mouth), nothing may vanish, jump in size or appear from nowhere. Fix what is stiff, broken, popping or ambiguous.
5. Catalog lines and both wordings, word for word from words.md. Full unit tests, after your last change.

Save N5-sheet.png (six frames each at 300 px, and 120 px, plus armadillo frames 25-31 and 63-68) and N5-compare.png (look-alikes at 120 px). Commit your files only: animals.anicraft, the JSON files you exported, CritterCatalog.kt, CritterText.kt. Write N5-report.md: sizes, new reusable symbols, new lessons only. Say which of the five is weakest and why.
```

### 55. N6 repairs and last five animals

Sonnet, started 2026-12-26 12:19

```text
Task N6: repair three animals, then draw and animate the last five new ones for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New ids, in catalog order after cricket: praying_mantis, eel, clam, roadrunner, sea_urchin.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), N1-report.md (its recipe is your method), the lessons in N2-report.md to N5-report.md and FN1-report.md, the time-wasters in T1-report.md and its checking page view.html, RN4-findings.md, and your entries in words.md. Look at N1-sheet.png, N3-sheet.png and N5-sheet.png: that is the quality to match in drawing, appeal and liveliness, and the family look to keep (the gecko in N5-sheet.png is the exception, see below).

You hold the art lane alone. tools/anicraft/shared/animals.anicraft is open and saved; add new scenes at the end.

1. Do all six findings in RN4-findings.md first: chipmunk cheeks and acorn, two Spanish sentences, the tapir's stray tick if still there, and the gecko, which must be redrawn because it is a frog. Commit these repairs on their own before you go on.
2. Look at the nearest existing animals in the browser (locust, cricket, snake, starfish, squid, seahorse, ostrich, kookaburra, rooster, hedgehog, porcupine, pufferfish). Yours must be told apart from them at 120 px.
3. Draw each still picture first and judge it at 300 and 120 px before animating. Think of photos of the real animal, not of a generic cartoon; ask what else a child of four could call it, and redraw until the answer is nothing: the mantis's triangular head, long upright chest and big folded front legs, swaying; the eel's long ribbon body coming out of a rock and waving, clearly a fish with a fin along its back, not a snake; the clam's two ridged shell halves opening on a friendly creature with a pearl; the roadrunner's crest, long tail and long running legs with dust; the sea urchin's round body full of long spines moving a little, purple, with a small face, on the sea floor. Keep mouth and tongue on the face. Then a motion that matches its sentence in words.md, lively through the whole loop, with a blink.
4. Under 80,000 bytes each, inside x 3-297 and y 12-278 at every frame. Export, fixLottieOrder, then look at all 90 frames of each, half frames at swaps and fast motion, and the loop. Nothing may vanish, jump in size or appear from nowhere. Fix what is stiff, broken, popping or ambiguous.
5. Catalog lines and both wordings, word for word from words.md. There are then 150 animals: check the number. Full unit tests, after your last change.

Save N6-sheet.png (six frames each at 300 px and 120 px, new ones and repaired ones) and N6-compare.png (look-alikes at 120 px, gecko beside frog, chameleon, iguana and salamander). Commit your files only: animals.anicraft, the JSON files you exported, CritterCatalog.kt, CritterText.kt. Write N6-report.md: sizes, new lessons only, per finding what you did. Say which animal is weakest and why.
```

### 56. F1 five feelings

Opus, started 2026-12-26 12:40

```text
Task F1: animate five feelings with the two existing children, for a toddler toy on a round Wear OS watch, using only the AniCraft MCP: feelings/excited (boy), feelings/proud (girl), feelings/embarrassed (girl), feelings/jealous (boy), feelings/bored (girl).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding), children.md (binding; it names the rest you must read), and the five entries in words.md.

You hold the art lane alone. animals.anicraft is open and saved; open children.anicraft. Check first that its scenes are the two masters and the eight finished words, and that nothing in it is unsaved.

What each has to win against:
- excited: not "happy" (which jumps for joy) and not "angry" (shaking fists). Anticipation that he can hardly hold in: quick small bounces on the spot, fists trembling under the chin, wide shining eyes, a big open smile, a squeal; energy rising, then bursting.
- proud: not "smile" or "brave". She plants her feet, hands on hips, lifts chin and chest, eyes nearly closed with a pleased closed-mouth smile, a small nod; perhaps a medal or star she taps once. Not haughty.
- embarrassed: not "shy" (looks away, cheeks go pink) and not "scared" (hides behind his hands), not "playful" (peekaboo, comes later). The red rises over the whole face, she covers it with both hands, peeks between the fingers with one eye, a crooked small smile, covers it again.
- jealous: not "angry" (arms crossed, stamping) and not "grumpy" (turns his back, comes later). The sideways look at something he wants is the signature: for example a balloon or ice cream that another hand holds at the edge of the picture, his eyes on it, then away with a pout, then back.
- bored: not "sad" and not "tired" (comes later). Chin sinks into her hand, cheek squashed, half lids, eyes wander to the ceiling, a long sigh that lifts a strand of hair, fingers drumming.

Draw one, look at it critically at full size and at 120 px, export it, then go on; if time or context runs short, finish fewer words properly rather than all of them loosely, and say so. After export run fixLottieOrder and look at all 90 whole frames of each file and at the loop. Put each word beside its nearest finished words at 120 px.

Then the catalog lines in the order of words.md after feelings/shy, both wordings, and the full unit tests after your last change. Save F1-sheet.png (each word at 12 frames, labelled), F1-faces.png (large faces at key frames) and F1-compare.png in the task folder. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt; one commit per finished word is welcome. Write F1-report.md. Say which word is weakest and why.
```

### 57. Review of N5 and N6 animals

Sonnet, started 2026-12-26 12:40

```text
Task RN56: review the last animated animals of a toddler toy for a round Wear OS watch, as of commit c9b51d0 (read files with `git show c9b51d0:<path>`, an artist is working in the tree now): ferret, wombat, tasmanian_devil, gecko, cricket, praying_mantis, eel, clam, roadrunner, sea_urchin; and the repaired armadillo, chipmunk, tapir, lynx, chick, hermit_crab, pufferfish, clownfish. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), RN23-findings.md, RN4-findings.md, N5-report.md, N6-report.md, FN1-report.md and the entries in words.md. Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the authors' reports as unverified claims. Already known, so leave out: the eel looks like a snake or worm; the chipmunk's full cheeks still hang like floppy ears.

Render the exported files with the lottie-web copy of tools/preview, on black, at 300 px and 120 px, as contact sheets (keep them small enough to render: a few animals a page): every third frame, every frame where something moves fast or a drawing is swapped (armadillo ball, clam lid, devil's mouth, gecko tongue, hermit crab, pufferfish), and 88, 89, 0, 1. Also half frames (n + 0.5) at swaps and fast motion: the app draws animals between whole frames.
Check: would a child of four name the animal and tell it from its look-alikes in the app? Does the motion match the sentence? Are the earlier findings really cured? Breaks, pops, flicker, sliding feet, frozen stretches, a jump at the loop, anything cut by the canvas edge? File rules: ip 0, op 90, fr 30, 300 x 300, under 80,000 bytes, inside x 3-297 and y 12-278, "ty" first. 150 animals in the catalog, no file without an entry and no entry without a file; the ten new lines at the right place, equal to words.md, natural and correct in English and Spanish, and true of the animal and the drawing.

Save your most telling sheet as RN56-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; what you did not check; verdict Approved or Needs fixes. No praise, no taste.
```

### 58. FN2 last animal repairs

Sonnet, started 2026-12-26 13:02

```text
Task FN2: the last repairs of the animal animations of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. The work list is <repo>\.superpowers\sdd\2026-12-26-categories-full\FN2-worklist.md: A and B first, then 1 to 11, all to be done.

Read first, in the same folder: rules.md (binding; "Art lane" and "Added after N1"), the recipe in N1-report.md, the lessons in N2-report.md to N6-report.md and FN1-report.md, the time-wasters in T1-report.md and its checking page view.html. RN56-sheet.png and N6-sheet.png show the present state.

You hold the art lane alone. children.anicraft is open and saved; open tools/anicraft/shared/animals.anicraft. The list suggests cures; if another works better, use it, but the fault must be gone. For each animal: look at the faulty frames, repair the scene, export, fixLottieOrder, then look at all 90 frames plus half frames around swaps and fast motion (the app draws animals between whole frames) at 300 and 120 px, and compare with the version before: a repair must not bring a new fault. For the eel redraw the still picture until nobody would say snake or worm before touching the motion; compare it with snake, worm and seahorse at 120 px. Compare the cricket with the locust.

Limits: inside x 3-297 and y 12-278 at every frame, within 175 px of the centre, under 80,000 bytes each, frame 89 = frame 0. In the catalog and words.md only the cricket's accent colour may change (contrast 4.5:1 on black), and the eel's sentence or colour if the new drawing needs it, in both languages. Full unit tests after the last export.

Commit A and B on their own, then the rest. Save FN2-sheet.png with before and after for each point, frame numbers written on it. Commit only animals.anicraft, the JSON files you exported again, and CritterCatalog.kt or CritterText.kt if changed. Write FN2-report.md: per point what you did and what you now see; anything not fully cured said plainly.
```

### 59. Review of F1 feelings

Opus, started 2026-12-26 13:02

```text
Task RF1: review five animated feelings of a toddler toy for a round Wear OS watch, as of commit 0d28294 (read files with `git show 0d28294:<path>`; an artist is working in the tree now): feelings/excited, proud, embarrassed, jealous, bored. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), children.md, F1-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md (its "Check" and "Severity" parts apply; its tools do not). Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the author's report as unverified claims. The next 83 scenes will reuse this work, so faults are cheapest now.

Render the exported files with the lottie-web copy of tools/preview, on black and under a round mask, at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1. Put each beside its nearest words: excited/happy/angry, proud/smile/happy, embarrassed/shy/scared/cry, jealous/angry/sad, bored/sad.
Check: with the sound off, would a child of four name the feeling, and what else could they take it for? Brows, eyes, mouth and posture all speaking? Life, weight, timing; accidental freezes, pops, flicker? Joints, hands and fingers, face staying on the head, anything cut off? Is the same child recognisable? File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278, "ty" first. Catalog and text lines at the right place and equal to words.md; is the sentence true of the drawing, in both languages, with the right gender? Did the commit change master scenes, finished scenes or their exports?
Known, but propose the best concrete cure: jealous looks close to sad at 120 px; the sleeve beside the ice cream ends flat at x 297.

Save your most telling sheet as RF1-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word. No praise, no taste.
```

### 60. F2 repairs and five feelings

Opus, started 2026-12-26 13:20

```text
Task F2: repair five finished feelings, then animate five more, with the two existing children of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. New: feelings/tired (boy), feelings/lonely (girl), feelings/loved (boy), feelings/calm (girl), feelings/worried (boy).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding), children.md (binding, with "Added after review RF1"; it names the rest you must read), F1-report.md (reusable symbols, rig lessons), RF1-findings.md, and your entries in words.md. Look at F1-sheet.png and F1-faces.png: that is the quality to match.

You hold the art lane alone. animals.anicraft is open and saved; open children.anicraft.

1. Do all findings in RF1-findings.md, the Important ones first. Export the changed words again, look at all 90 whole frames, commit them on their own.
2. The five new words. What each has to win against:
- tired: not "bored" (chin on hand, sighing), not "sad". He sways on his feet, rubs one eye with a fist, lids fall, the head nods down and jerks up again, once a long blink; a yawn belongs to the action "yawn", so at most a small one. Hair or shirt a little rumpled, perhaps a blanket or soft toy hanging from the other hand.
- lonely: not "sad" (standing, lip trembling, eyes down) and not "bored". She sits small on the ground hugging her knees, with empty space beside her, looks to one side and the other for somebody, then lays her cheek on her knees. The emptiness is the signature: for example a ball that rolls a little and stops, with nobody to roll it back.
- loved: not "happy", and not the later actions "hug" (a teddy) and "kiss". He holds a big soft heart to his chest, cheek against it, eyes closed in bliss, rocking gently, small hearts rising; warm, slow, melting.
- calm: not "proud" (closed eyes, chin up) and not "sleep". She sits cross-legged, hands resting on her knees, eyes softly closed, and breathes: shoulders and chest rise slowly, a small breath cloud or a leaf drifts by, a faint smile. The slowest scene of all, yet visibly breathing the whole time.
- worried: not "scared" (fists before the face, shaking) and not the later "nervous" (taps fingers, shifts from foot to foot). Brows up in the middle, he bites his lower lip, wrings his joined hands slowly, looks up at something and down again, one drop of sweat or a small grey cloud above him.

Draw one, look at it critically at full size and at 120 px beside its nearest words, export it, then go on; if time or context runs short, finish fewer words properly rather than all of them loosely, and say so. After each export run fixLottieOrder; look at all 90 whole frames and at the loop.

Then the catalog lines and both wordings in the order of words.md, and the full unit tests after your last change. Save F2-sheet.png (each new word at 12 frames, labelled, and the repaired ones before and after), F2-faces.png (large faces at key frames) and F2-compare.png in the task folder. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt. Write F2-report.md: per finding what you did, symbols to reuse, new lessons only. Say which word is weakest and why.
```

Follow-up, 2026-12-26 15:31: Continue F2 after the usage limit

```text
You were cut off by a usage limit, which has reset; go on with F2 where you stopped. State as I found it: your repairs are committed (09a6977); tired.json is exported but not committed; AniCraft still has children.anicraft open at scene index 15 (revision 9058) with the boy and the bunny; nobody else has used it. Check with anicraft_document whether everything is saved, save, then finish tired and go on with lonely, loved, calm and worried. Commit each finished word with its catalog line and wording right away, so that another interruption costs little. The rest of the task is unchanged.
```

### 61. Android run of new animals and feelings

Sonnet, started 2026-12-26 13:20

```text
Task RA2: see all new art in the real Android app. Repository <repo>, a toddler toy for a round Wear OS watch. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1") and FN2-report.md. Change and commit nothing in the repository.

An artist is working in the tree, so build commit 5b8a163 in a temporary git worktree outside the repository folder (copy local.properties and the owner's uncommitted gradle/libs.versions.toml into it if the build needs them) and remove that worktree afterwards. Create a temporary AVD named critter_check from an installed Wear image on port 5570, use adb -s for everything, and stop and delete it afterwards. Never touch emulator-5554 or any other device you did not start. RT1 did the same before; the RT1-*.png pictures show how it looked.

Look at each of these on the play screen, several moments of each loop, at 454 px, and the ones marked * also at 384 px. Compare with the browser look (lottie-web copy in tools/preview, your own headless browser):
- the 30 new animals: chick, unicorn, crow, worm, wild_boar, stork, dragonfly, clownfish, pufferfish, hermit_crab*, armadillo*, anteater, axolotl, orangutan, capybara, lynx, manatee, pangolin*, tapir, chipmunk, ferret, wombat, tasmanian_devil, gecko*, cricket, praying_mantis, eel, clam*, roadrunner*, sea_urchin*. The gecko is the only file with a mask: does Android clip the bricks to the circle, all through the loop, and at what cost in frame time (dumpsys gfxinfo, beside chick and pangolin)?
- the five new feelings: excited, proud, embarrassed, jealous*, bored* (jealous and bored are being repaired; report only what differs from the browser).
Anything missing, misplaced, popping, in the wrong layer order, cut, or touching the name or the round edge? Do long names fit in both languages? Does stepping with the bezel through all 150 animals work without a crash or a clear rise in memory (dumpsys meminfo before, after one and after two rounds)? How large is the release APK of this commit, and how long does the app take to start (am start -W, three times)?

Save the most telling pictures as RA2-*.png in the task folder, including contact sheets of all 30 animals as Android shows them. Reply in under 30 lines: findings as Important / Minor with id, moment and picture; the numbers; what you did not check; verdict.
```

Follow-up, 2026-12-26 15:31: Continue RA2 after the usage limit

```text
You were cut off by a usage limit, which has reset; go on with RA2 where you stopped. Your worktree (scratchpad ra2/wt at 5b8a163) and your emulator-5570 are still there; check that the emulator still responds. Never touch emulator-5554 or 5562. Do not repeat what you have already seen and recorded. At the end stop and delete the critter_check AVD and remove the worktree. The report is due as described in the task.
```

### 62. T2 food things and touch-ups

Sonnet, started 2026-12-26 15:47

```text
Task T2: four touch-ups, then draw and animate eight foods for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New ids (batch 1 in T1-report.md, document things_food): things/apple, banana, bread, milk, cookie, cake, egg, orange.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), T1-report.md in full (its recipe is your method; view.html is the checking page), the recipe and lessons in N1-report.md and FN2-report.md that concern AniCraft itself, and your entries in words.md. Look at T1-sheet.png: that is the quality and family look to match.

You hold the art lane alone. children.anicraft is open and saved; leave it unchanged.

1. Touch-ups from review RT1, in their own documents, exported again and committed on their own: spoon frames 33-46, the soup drop is hidden behind the bowl and then tiny (start it about 10 px lower, 1.5 times bigger); chair 5-8, the half-transparent cushion over the top rail looks like the rail turning red (fade it in lower, against the slats); car 24-25 and 60-61, the exhaust puff touches the left canvas edge and fades like a grey smudge (6 px right, end by shrinking); table 84-87, apple and plate turn muddy brown while fading (fade in 2-3 frames, or lift them out).
2. Then create tools/anicraft/shared/things_food.anicraft and draw the eight. For each: draw the still picture first and judge it at 300 and 120 px; ask what else a child of four could call it, and redraw until the answer is nothing (orange against ball, apple and peach; bread as a loaf with a cut slice; milk as a carton and a glass, plainly milk; egg against ball and potato). The object large and centred, no faces. Use the motion suggested in T1-report.md or a better one that matches the sentence in words.md; lively through the whole loop, calm enough to look at for a while.
3. Aim for under 40,000 bytes each, hard limit 100,000; inside x 3-297 and y 12-278 at every frame; no fades through half-transparent colours over other shapes, no frozen stretch over half a second, frame 89 = frame 0. Export to assets/animations/things/, fixLottieOrder, look at all 90 frames.
4. Catalog lines and both wordings, word for word, each at its place in the order of words.md (not simply at the end). Full unit tests after your last change. Commit after every two or three finished objects with their catalog lines, so an interruption costs little.

Save T2-sheet.png (six frames each at 300 px, and 120 px, plus the touch-ups before and after). Commit only your documents, your JSON files, CritterCatalog.kt and CritterText.kt. Write T2-report.md: sizes, new shared symbols, new lessons only. Say which object is weakest and why.
```

### 63. Review of F2 feelings

Opus, started 2026-12-26 15:48

```text
Task RF2: review five new animated feelings and five repaired ones of a toddler toy for a round Wear OS watch, as of commit c9ef80e (read files with `git show c9ef80e:<path>`; an artist is working in the tree now). New: feelings/tired, lonely, loved, calm, worried. Repaired: jealous, bored, excited, proud, embarrassed. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), children.md, RF1-findings.md, F2-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1. Put 3x face crops beside the nearest words: tired/bored/sad, lonely/sad/bored, loved/happy/proud, calm/proud, worried/sad/scared, jealous/angry.
Check: is each RF1 finding cured? With the sound off, would a child of four name the feeling, and what else could they take it for? Brows, eyes, mouth and posture all speaking? Life, weight, timing; accidental freezes, pops, flicker? Joints, hands and fingers (count them), anything cut off? The ball in "lonely" rolls back by itself to close the loop: does that spoil the story? Is "calm" visibly breathing? File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278, "ty" first. Catalog and text lines at the right place, equal to words.md, sentences true of the drawing, genders right in both languages. Earlier scenes and exports unchanged?

Save your most telling sheet as RF2-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word. No praise, no taste.
```

### 64. F3 repairs and five feelings

Opus, started 2026-12-26 16:04

```text
Task F3: repair six finished feelings, then animate five more, with the two existing children of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. New: feelings/nervous (girl), feelings/confused (boy), feelings/curious (girl), feelings/disgusted (boy), feelings/frustrated (girl).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding), children.md (binding, with what was added after RF1 and RF2; it names the rest you must read), F1-report.md and F2-report.md (reusable symbols, rig lessons, the cause of black split frames), RF2-findings.md, and your entries in words.md. Look at F1-faces.png, F2-sheet.png and F2-faces.png: that is the quality to match.

You hold the art lane alone; children.anicraft is open and saved.

1. Do all findings in RF2-findings.md, the Important ones first (lonely, worried). Export the changed words again, look at all 90 whole frames, commit them on their own.
2. The five new words. What each has to win against:
- nervous: not "worried" (wrings hands, bites lip, cloud) and not "scared". She taps her fingertips together at chest height in front of her yellow dress, shifts from foot to foot, eyes darting left and right, a wobbly try at a smile; quick, small, uneven rhythm.
- confused: not "curious" and not "bored". He scratches his head with one hand, head tilted, one brow high and one low, mouth pulled to one side, eyes going up to one corner and then the other; a question mark that wobbles above him.
- curious: not "surprised" and not "excited". She leans forward with her hands on her knees or cupped at her eyes, big bright eyes, brows up, small open smile, peering at something small and lively: for example a butterfly or a wiggling box, her head following it.
- disgusted: not "angry" and not "silly" (tongue out in fun, comes later). He looks at something smelly (a plate with green goo or an old sock with wavy stink lines), nose wrinkled, one eye squeezed, upper lip raised, tongue out, body leaning back and head turned away, one hand pushing it off.
- frustrated: not "angry" (crossed arms, stamping). Something will not work: a block tower that falls, or a knot; she tries, it fails, she grabs her hair with both hands, eyes squeezed, teeth together, shakes her head, puffs, looks at it again. Her hands are in her hair as the sentence says.

Draw one, look at it critically at full size and at 120 px beside its nearest words, check each verb of its sentence at 120 px, export it, then go on; if time or context runs short, finish fewer words properly rather than all of them loosely, and say so. After each export run fixLottieOrder; look at all 90 whole frames and at the loop. Commit each finished word with its catalog line and both wordings right away, in the order of words.md. Full unit tests after your last change.

Save F3-sheet.png (each new word at 12 frames, labelled, and the repaired ones before and after), F3-faces.png (large faces at key frames beside the nearest finished words) and F3-compare.png in the task folder. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt. Write F3-report.md: per finding what you did, symbols to reuse, new lessons only. Say which word is weakest and why.
```

### 65. T3 household things

Sonnet, started 2026-12-26 16:41

```text
Task T3: draw and animate nine household things for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. Ids (batch 2 in T1-report.md, document things_home, which T1 may have created already): things/key, clock, lamp, toothbrush, soap, bathtub, window, television, towel.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane" and "Added after N1"), T1-report.md in full (its recipe is your method; view.html is the checking page), T2-report.md (lessons), the lessons in FN2-report.md that concern AniCraft itself, and your entries in words.md. Look at T1-sheet.png and T2-sheet.png: that is the quality and family look to match.

You hold the art lane alone. children.anicraft is open and saved; leave it unchanged. Work in tools/anicraft/shared/things_home.anicraft (create it if missing).

1. Two small touch-ups in things_food.anicraft first, exported again and committed on their own: orange, the popped segment barely reads at 120 px (make it bigger, move it further out, gap clearly dark or pale); egg frames 30-37 and 68-72, the crack shows as a doubled zigzag band while the shell is closed (one crack line).
2. For each new object: draw the still picture first and judge it at 300 and 120 px; ask what else a child of four could call it, and redraw until the answer is nothing (clock with clear hands and a round face, not a watch; soap as a bar with foam, not a stone; towel hanging on a rail, not a flag; lamp a table lamp with shade; key large, beside a small lock). The object large and centred, no faces (a rubber duck in the bath may have one). Use the motion suggested in T1-report.md or a better one that matches the sentence in words.md; lively through the whole loop, calm enough to look at for a while.
3. Aim for under 40,000 bytes each, hard limit 100,000; inside x 3-297 and y 12-278 at every frame; nothing cut off that ends in the open; no fades through half-transparent colours over other shapes; no frozen stretch over half a second; frame 89 = frame 0. Export to assets/animations/things/, fixLottieOrder, look at all 90 frames.
4. Catalog lines and both wordings, word for word, each at its place in the order of words.md. Full unit tests after your last change. Commit after every two or three finished objects with their catalog lines.

Save T3-sheet.png (six frames each at 300 px, and 120 px). Commit only your documents, your JSON files, CritterCatalog.kt and CritterText.kt. Write T3-report.md: sizes, new shared symbols, new lessons only. Say which object is weakest and why.
```

### 66. Review of F3 feelings

Opus, started 2026-12-26 16:42

```text
Task RF3: review five new animated feelings and six repaired ones of a toddler toy for a round Wear OS watch, as of commit b048a44 (read files with `git show b048a44:<path>`; an artist is working in the tree now). New: feelings/nervous, confused, curious, disgusted, frustrated. Repaired: lonely, worried, tired, loved, calm, embarrassed. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work), children.md, RF2-findings.md, F3-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; your pages, scripts and server live in a temp folder. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1. Put 3x face crops beside the nearest words: nervous/worried/scared/embarrassed, confused/bored/curious, curious/surprised/excited, disgusted/angry/jealous, frustrated/angry/sad.
Check: is each RF2 finding cured? With the sound off, would a child of four name the feeling, and what else could they take it for (for example confused: does the hand beside his head look like scratching, a headache or listening)? Each verb of the sentence visible at 120 px? Life, weight, timing; accidental freezes, pops, flicker, mechanical linear motion? Joints, hands and fingers (count them), wrists turned impossibly, anything cut off? File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278, "ty" first. Catalog and text lines at the right place, equal to words.md, sentences true of the drawing, genders right in both languages. Earlier scenes and exports unchanged?

Save your most telling sheet as RF3-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word. No praise, no taste.
```

### 67. Feelings repairs and first actions

Opus, started 2026-12-26 16:56

```text
Task C1: repair eight finished feelings, then animate the first three actions, with the two existing children of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. New: actions/run (girl), actions/walk (boy), actions/jump (girl).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding, including the last section on temporary files), children.md (binding, with everything added after RF1, RF2 and RF3; it names the rest you must read), F1-report.md, F2-report.md and F3-report.md (reusable symbols, rig lessons, the cause of empty or split frames), RF3-findings.md, and your entries in words.md. Look at RF3-sheet.png, F3-faces.png and at the two finished actions in app/src/main/assets/animations/actions/: that is the quality to match.

You hold the art lane alone. Check with anicraft_document which document is open and that it is saved, then open tools/anicraft/shared/children.anicraft.

1. Do all findings in RF3-findings.md, the Important ones first (lonely, confused, curious, frustrated). These are the third round for lonely and tired, so look at exactly the frames each finding names, at 3x and at 120 px, before you call it done; if a fix leads to a new fault, choose another pose rather than patching. Export again, look at all 90 whole frames, commit the repairs on their own, one commit per one or two words.
2. The three actions. The sentence in words.md must be visible at 120 px with the sound off, and the three must differ from one another in posture and rhythm, not only in speed:
- run: fast, both feet off the ground in each stride, body leaning, bent arms pumping, pigtails flying behind, small dust puffs, ground marks passing.
- walk: calm, one foot always on the ground, arms swinging loosely and opposite to the legs, slight bob, ground passing slowly.
- jump: crouch, take-off with arms up, a moment in the air with a shadow shrinking below, landing with squash; one or two jumps in the loop, no travel.
The rig has only a front view. For run and walk decide first, with a quick rough pose of each, whether a three-quarter or side view of the children is needed for a child of four to see running and walking. If it is, build it as reusable symbols with the same faces, clothes and proportions, for both children, because many later actions (climb, push, pull, kick, ride, slide) can use it; write in your report how to use it. If that takes most of your room, finish run and walk properly and leave jump to the next task, and say so.
The feet must not slide against the ground; the cycle must repeat an exact whole number of times in 90 frames.

After each export run fixLottieOrder; look at all 90 whole frames and at the loop. Limit 300,000 bytes, aim 220,000. Commit each finished word with its catalog line and both wordings right away, in the order of words.md. Full unit tests after your last change.

Save C1-sheet.png (each action at 12 frames, labelled, and the repaired feelings before and after) and C1-close.png (3x crops of the frames each RF3 finding names, after the repair) in the task folder. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt. Write C1-report.md: per finding what you did and what the named frames now show, symbols to reuse, new lessons only. Say which word is weakest and why.
```

### 68. Review of T2 and T3 things

Sonnet, started 2026-12-26 16:56

```text
Task RT23: review seventeen new animated things and four touched-up ones of a toddler toy for a round Wear OS watch, as of commit 928ea1c (read files with `git show 928ea1c:<path>`; an artist is working in the tree now). New: things/apple, banana, bread, milk, cookie, cake, egg, orange, key, clock, lamp, toothbrush, soap, bathtub, window, television, towel. Touched up: spoon, chair, car, table. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, and the last section on temporary files), T1-report.md (recipe), T2-report.md, T3-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rt23. Treat the authors' reports as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1.
Check: would a child of four name the object at 120 px, and what else could they take it for? Is the motion true to the object and to its sentence (does the key go into the lock in a believable way when the keyhole is on the front? does the milk level rise as it pours? does the clock's motion run clockwise? does the brush brush?)? Life through the whole loop, no freeze over half a second, no pops, flicker, grey or muddy fades, shapes appearing from nowhere? Layer order, open ends, anything cut off by the drawing edge or the round screen? Were the four RT1 touch-ups and the orange and egg touch-ups really cured? One family look in line weight, colour and size? File rules: ip 0, op 90, fr 30, 300 x 300, under 100,000 bytes, x 3-297, y 12-278, "ty" first. Catalog and both text lines at the right place, equal to words.md, articles and genders right in Spanish. Did these commits change any other export?

Save your most telling sheet as RT23-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per object. No praise, no taste.
```

### 69. T4 things repairs and vehicles

Sonnet, started 2026-12-26 17:31

```text
Task T4: repair finished things, then draw and animate ten vehicles for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New ids (batch 3 in T1-report.md, document things_vehicles, which T1 created for the car): things/bus, train, airplane, bicycle, boat, truck, tractor, rocket, ambulance, fire_truck.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane", "Added after N1", "Temporary files" and "Things (added after RT23)"), T1-report.md in full (its recipe is your method; view.html is the checking page), T2-report.md and T3-report.md (lessons), the lessons in FN2-report.md that concern AniCraft itself, RT23-findings.md, and your entries in words.md. Look at T1-sheet.png, T2-sheet.png and RT23-sheet.png.

You hold the art lane alone. children.anicraft is saved; leave it unchanged.

1. Do all findings in RT23-findings.md, the four Important ones first (cookie, key, toothbrush, milk). Look at exactly the frames each finding names, at 300 px and 120 px, before you call it done; spoon, table, chair and car are in their second round. Export again and commit the repairs on their own, in two or three commits.
2. The ten vehicles, side view, large and centred, one family with the finished car. For each: draw the still picture first and judge it at 300 and 120 px; ask what else a child of four could call it, and redraw until the answer is nothing. They must differ from one another at 120 px in outline and colour, not only in details: bus long with many windows; truck with an open load bed; ambulance white with a red cross-free marking such as a red stripe and a heart or star of life shape, and a light on the roof (the red cross is a protected sign, do not use it); fire truck red with a ladder; tractor with one huge back wheel; train a steam engine with chimney. No faces, no lettering. Use the motion suggested in T1-report.md or a better one that matches the sentence in words.md. Wheels turn the right way for the direction of travel, and road marks pass the opposite way at a matching speed; whole turns per loop.
3. Aim for under 45,000 bytes each, hard limit 100,000; inside x 3-297 and y 12-278 at every frame; no frozen stretch over half a second; frame 89 = frame 0. Export to assets/animations/things/, fixLottieOrder, look at all 90 frames.
4. Catalog lines and both wordings, word for word, each at its place in the order of words.md. Full unit tests after your last change. Commit after every two or three finished objects with their catalog lines. If room runs short, finish fewer vehicles properly and say so.

Save T4-sheet.png (six frames each at 300 px, and 120 px; the repaired ones before and after at the frames the findings name) and T4-family.png (all eleven vehicles side by side at 120 px). Commit only your documents, your JSON files, CritterCatalog.kt and CritterText.kt. Write T4-report.md: per finding what the named frames now show, sizes, new shared symbols, new lessons only. Say which object is weakest and why.
```

### 70. Review of C1 actions and repairs

Opus, started 2026-12-26 17:31

```text
Task RC1: review three new animated actions and eight repaired feelings of a toddler toy for a round Wear OS watch, as of commit ec32b40 (read files with `git show ec32b40:<path>`; an artist is working in the tree now). New: actions/run, actions/walk, actions/jump, with a new three-quarter side view of both children that about twenty later actions will reuse. Repaired: feelings/lonely, confused, curious, frustrated, tired, disgusted, worried, embarrassed. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, and "Temporary files"), children.md, RF3-findings.md, C1-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rc1. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1. The three actions: every frame, because feet and joints matter there.
Check:
- The side view as a rig: the same two children (face, hair, clothes, proportions) as in the front view? Second pigtail, far arm and far leg right in every pose? Hips, knees, elbows and neck closed? Say plainly what must be put right before more actions are built on it.
- run, walk, jump: would a child of four name each one with the sound off, and tell run from walk? Leg order and arm swing right (opposite arm and leg)? Feet sliding or sinking? Weight, squash, airtime; is the figure large enough (jump looks small)? Dust that turns grey or fades muddy? Loop.
- The feelings: is each RF3 finding cured at the very frames it names? In lonely, does the dark yellow dome read as knees under a skirt, or as a cushion, pot or belly? New faults brought in by the repairs?
- File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278, "ty" first. Catalog and text lines at the right place, equal to words.md, sentences true of the drawing, genders right in both languages. Earlier scenes and exports unchanged?

Save your most telling sheet as RC1-sheet.png in the task folder. Reply in under 35 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word and for the side view. No praise, no taste. Something already in its third round that is merely imperfect is a Minor; Important is for what a child would misread or a parent would find odd.
```

### 71. C2 side-view fixes and five actions

Opus, started 2026-12-26 17:52

```text
Task C2: put the side view of the two children right, then animate five more actions for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New: actions/sit (boy), actions/stand (girl), actions/lie_down (boy), actions/sleep (girl), actions/wake_up (boy).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding, including "Temporary files"), children.md (binding, with everything added after RF1, RF2, RF3 and RC1; it names the rest you must read), C1-report.md (how to use the side view), F1-, F2- and F3-report.md (reusable symbols, rig lessons, the cause of empty or split frames), RC1-findings.md, and your entries in words.md. Look at RC1-sheet.png, C1-sheet.png and F3-faces.png: that is the quality to match.

You hold the art lane alone. Check with anicraft_document which document is open and that it is saved, then open tools/anicraft/shared/children.anicraft.

1. RC1-findings.md, numbers 1 and 2 (the rigs) first, compared with the front view at 3x, then 3-10. Export run, walk, jump, lonely, frustrated and curious again, look at all 90 whole frames, commit the repairs on their own.
2. The five actions. Each verb of the sentence in words.md must be visible at 120 px with the sound off. Front or side view, whichever shows it better:
- sit: he lowers himself onto a small stool or cushion and sits, content, legs dangling or swinging; the act of sitting down must be seen, not only a sitting child.
- stand: from sitting or squatting on the floor she pushes herself up and stands tall; the opposite direction of "sit", with the weight on the standing.
- lie_down: he goes from sitting to lying on a mat or the grass, on his back or side, eyes OPEN and relaxed; not asleep.
- sleep: she lies in a small bed under a blanket, eyes closed, the blanket rising and falling with slow breath, something that says night (moon, a drifting "z" shape is a letter, so prefer moon and stars); no fall, no illness.
- wake_up: he sits up in the bed, stretches both arms, yawns, eyes open, morning sun; must not look like "tired" (rubs his eye, bunny).
These five are easily confused: put sit/stand and lie_down/sleep/wake_up side by side at 120 px and change what is not told apart at once. For the way back to frame 0 choose a natural movement (he gets up again, he lies back), not a jump cut. Poses that lie down use the width of the drawing (x 3-297, inside radius 175).
Draw one, judge it, export it, then go on; if room runs short, finish fewer words properly and say so. After each export run fixLottieOrder; look at all 90 whole frames and at the loop. Limit 300,000 bytes, aim 220,000. Commit each finished word with its catalog line and both wordings right away, in the order of words.md. Full unit tests after your last change.

Save C2-sheet.png (each new action at 12 frames, labelled, and run, walk, jump before and after), C2-rig.png (both children, front view beside side view at 3x) and C2-compare.png (the pairs above at 120 px) in the task folder. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt. Write C2-report.md: per finding what the named frames now show, symbols to reuse, new lessons only. Say which word is weakest and why.
```

Follow-up, 2026-12-26 20:30: Continue C2 after the usage limit

```text
You were cut off by a usage limit, which has reset; go on with C2 where you stopped. State as I found it at 21:30: your RC1 repairs are committed (27bd021); children.anicraft is changed and was last saved at 19:07; actions/sit.json is exported but not committed; nobody else has used AniCraft. Check with anicraft_document which document is open and whether it has unsaved changes, save, then finish sit and go on with stand, lie_down, sleep and wake_up. Commit each finished word with its catalog line and both wordings right away. The rest of the task is unchanged.
```

### 72. Review of T4 vehicles and repairs

Sonnet, started 2026-12-26 17:52

```text
Task RT4: review ten new animated vehicles and the repaired things of a toddler toy for a round Wear OS watch, as of commit 61876f3 (read files with `git show 61876f3:<path>`; an artist is working in the tree now). New: things/bus, train, airplane, bicycle, boat, truck, tractor, rocket, ambulance, fire_truck. Repaired: cookie, key, toothbrush, milk, spoon, table, chair, car, orange, bathtub, window, towel, lamp, soap. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, "Temporary files" and "Things (added after RT23)"), RT23-findings.md, T4-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rt4. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1.
Check: is each RT23 finding cured at the very frames it names? Would a child of four name each vehicle at 120 px (truck against dump truck or potatoes, ambulance against van)? Wheels turning the right way for the direction of travel, road marks passing the opposite way at a matching speed, no backward flicker of spokes; propeller, pedals, ladder, train rod believable? Does each verb of the sentence show? No protected red cross, no lettering, no faces? Freeze over half a second, pops, fades, open ends, anything cut off by the drawing edge or the round screen? One family look with the car? File rules: ip 0, op 90, fr 30, 300 x 300, under 100,000 bytes, x 3-297, y 12-278, "ty" first. Catalog and both text lines at the right place, equal to words.md, articles and genders right in Spanish. Did these commits change any other export?

Save your most telling sheet as RT4-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per object. No praise, no taste. Important is for what a child would misread or a parent would find wrong; a merely imperfect repair is Minor.
```

Follow-up, 2026-12-26 20:30: Continue RT4 after the usage limit

```text
You were cut off by a usage limit, which has reset; go on with RT4 where you stopped, still against commit 61876f3. Your files are in the scratchpad subfolder rt4; check whether your server and browser still run. Do not repeat what you have already looked at. The report is due as described in the task.
```

### 73. T5 repairs and clothes

Sonnet, started 2026-12-26 20:49

```text
Task T5: repair some finished things, then draw and animate eight clothes for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New ids (batch 4 in T1-report.md, document things_clothes, which T1 may have created): things/hat, umbrella, sock, glasses, boot, shirt, pants, dress.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane", "Added after N1", "Temporary files" and "Things"), T1-report.md in full (its recipe is your method; view.html is the checking page), T2-, T3- and T4-report.md (lessons), the lessons in FN2-report.md that concern AniCraft itself, RT4-findings.md, and your entries in words.md. Look at T2-sheet.png, T4-family.png and RT4-sheet.png.

You hold the art lane alone. children.anicraft is saved; leave it unchanged.

1. Do all findings in RT4-findings.md, the bus first. Look at exactly the frames each finding names, at 300 px and 120 px, before you call it done. For the bus also look at how it slows down, stops and starts again: road, wheels and bounce together. Export again and commit the repairs on their own, in two or three commits.
2. The eight clothes, large and centred, one family with the finished shoe. For each: draw the still picture first and judge it at 300 and 120 px; ask what else a child of four could call it, and redraw until the answer is nothing (sock against boot; pants with two clear legs; dress clearly not a shirt; hat with a brim). No faces, no lettering, no person wearing them. Do not copy the yellow dress or the teal star shirt of the two children. Use the motion suggested in T1-report.md or a better one; each verb of the sentence in words.md must be visible. Clothes that move by themselves need a reason: a hanger, a line with pegs, wind, water, a bounce.
3. Aim for under 45,000 bytes each, hard limit 100,000; inside x 3-297 and y 12-278 at every frame; no frozen stretch over half a second; frame 89 = frame 0. Export to assets/animations/things/, fixLottieOrder, look at all 90 frames.
4. Catalog lines and both wordings, word for word, each at its place in the order of words.md. Full unit tests after your last change. Commit after every two or three finished objects with their catalog lines. If room runs short, finish fewer properly and say so.

Save T5-sheet.png (only the new ones, six frames each at 300 px, and 120 px) and T5-repairs.png (before and after at the frames the findings name, at 200 px, no wider than 1800 px and no taller than 2400 px, split into more files if needed). Commit only your documents, your JSON files, CritterCatalog.kt and CritterText.kt. Write T5-report.md: per finding what the named frames now show, sizes, new shared symbols, new lessons only. Say which object is weakest and why.
```

### 74. Review of C2 actions

Opus, started 2026-12-26 20:49

```text
Task RC2: review five new animated actions and the repaired side view of a toddler toy for a round Wear OS watch, as of commit a3d197e (read files with `git show a3d197e:<path>`; an artist is working in the tree now). New: actions/sit, stand, lie_down, sleep, wake_up. Repaired: actions/run, walk, jump and feelings/lonely, frustrated, curious. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, and "Temporary files"), children.md, RC1-findings.md, C2-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rc2. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every second frame of the five new actions, every frame of fast motion or a swap, and 88, 89, 0, 1; the repaired ones at the frames RC1 names and every third frame.
Check: would a child of four name each action with the sound off, and tell sit from stand, lie_down from sleep, wake_up from the feeling tired? Each verb of the sentence visible? Bodies believable while bending, sitting down, getting up and lying (hips, knees, neck, hands that support; feet that stay put; body resting ON the chair, mat and bed, not in or above them)? Timing and weight, pops in pose swaps, long stills? Extras never fade? File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278, "ty" first. Catalog and text lines at the right place, equal to words.md, sentences true of the drawing, genders right in both languages. Earlier scenes and exports unchanged? Wake_up's last frame is said to differ slightly from its first: does it show?
Already decided, do not report again: the girl's far pigtail on the crown still reads as a cap in the side view; it will be moved to the far side of the face, behind the far cheek. If you see a reason against that, say so.

Save your most telling sheet as RC2-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word. No praise, no taste. Important is for what a child would misread or a parent would find odd.
```

### 75. Android run of feelings, actions, things

Sonnet, started 2026-12-26 20:49

```text
Task RA3: check on Android everything added to a Wear OS toddler toy since the last run, at commit a3d197e. Repository <repo>; read .superpowers\sdd\2026-12-26-categories-full\rules.md first (binding, especially "Added after N1" and "Temporary files"), then RA2's line in progress.md. Artists are working in the main tree: make a temporary git worktree of a3d197e inside your own scratchpad subfolder ra3 and build there. Change and commit nothing.

Make your own AVD named critter_check with a free port, headless, as the earlier runs did (round, 454 x 454). Never touch emulator-5554 or emulator-5562, they are not ours. Install the release build if it can be built the way the README says, otherwise debug, and say which.

Look at:
1. Feelings: all 21. Actions: all 10. Things: all 37. At several moments each, compared with the same frames in lottie-web: parts missing, misplaced, wrong layer order, wrong masks or clipping, hairlines at joints, black or empty frames, anything cut by the round screen, anything touching the name. Give extra care to what is new in kind: the side view of the children (run, walk, jump, sit, stand), beds and blankets, the milk stream, the key in the lock, the window's curtains, the television's picture, the bus door.
2. The names under the pictures and the A-Z order in English and Spanish for Feelings, Actions and Things; the longest ones at 454 and at 384 px, also with font scale 1.24.
3. The menu with the four categories and their icons, once more after these additions; each category opens the right content and "back" returns to the menu.
4. Numbers, clearly marked as emulator numbers: APK size; cold start (am start -W) three times directly after installing and three times later, and, if the first ones are again about five times slower, a short look at why (for example dex2oat, first extraction, large assets; only what logcat or a second install shows, no changes to the app); memory (PSS) before and after stepping through every category twice; janky frames of the heaviest three files (actions/stand, actions/sit, feelings/frustrated) against feelings/happy.
5. Two playbacks at real speed, recorded with screenrecord and looked at frame by frame: actions/sit and actions/stand: is the movement smooth, or does a pose jump?

Save labelled picture sheets as RA3-*.png in the task folder, each no wider than 1800 px and no taller than 2400 px. At the end stop your emulator, delete the AVD and remove the worktree. Reply in under 35 lines: verdict; findings as Important / Minor with id, moment and picture; the numbers; what you did not check.
```

### 76. F4 pigtail and five feelings

Opus, started 2026-12-26 21:18

```text
Task F4: small repairs to finished actions, then animate five more feelings with the two existing children of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. New: feelings/grumpy, feelings/disappointed, feelings/guilty, feelings/grateful, feelings/hopeful (boy or girl as words.md says).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding, including "Temporary files"), children.md (binding, with everything added since, up to RC2 and the ruling on the far pigtail; it names the rest you must read), F1-, F2-, F3-, C1- and C2-report.md (reusable symbols, rig lessons, the cause of empty or split frames), RC2-findings.md, and your entries in words.md. Look at F3-faces.png, F2-faces.png, RC2-sheet.png and C2-rig.png: that is the quality to match.

You hold the art lane alone. Check with anicraft_document which document is open and that it is saved, then open tools/anicraft/shared/children.anicraft.

1. RC2-findings.md: number 0 (far pigtail) first; judge the rig beside the front view at 3x before you export anything, then 1-7. sit and stand have almost no bytes left (limit 300,000): replace, do not add; dropping needless keyframes is welcome. Export the changed words again, look at all 90 whole frames, commit the repairs on their own.
2. The five feelings. What each has to win against:
- grumpy: not "angry" (hot, stamping) and not "jealous" (sideways look at the ice cream). A sulk: arms folded, chin down, lower lip pushed out, brows low, turning the shoulder away from us, a "hmph" puff through the nose, one look back to see whether we are watching.
- disappointed: not "sad" (tears) and not "bored". Something hoped for does not come: for example an ice cream scoop that has dropped, or an empty present; first bright, then the face and shoulders sink, a long out-breath, looking down at it.
- guilty: not "shy" and not "embarrassed" (red face). A small deed in view: a broken flower pot or a crayon scribble on the wall; hands behind the back, head down, eyes glancing up and away again, one foot turning on the floor.
- grateful: not "happy", not "loved" (hugs a heart). Both hands on the chest, a warm small bow, eyes closed and then open with a soft smile; something just received beside the child, such as a flower or a little present.
- hopeful: not "excited" and not "curious". Hands clasped under the chin, looking up, eyes shining, rising on the toes; a star or a seedling that glows or grows a little. No praying figure: eyes open, face up, smiling.
If words.md gives a sentence with another deed, the sentence wins: every verb of it must be visible at 120 px.

Draw one, look at it critically at full size and at 120 px beside its nearest words, export it, then go on; if room runs short, finish fewer words properly and say so. After each export run fixLottieOrder; look at all 90 whole frames and at the loop. Limit 300,000 bytes, aim 220,000. Commit each finished word with its catalog line and both wordings right away, in the order of words.md. Full unit tests after your last change.

Save F4-sheet.png (each new word at 12 frames, labelled), F4-repairs.png (before and after at the frames RC2 names, and the pigtail in run, jump, stand, sleep) and F4-faces.png (large faces at key frames beside the nearest finished words); no sheet wider than 1800 px or taller than 2400 px. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt. Write F4-report.md: per finding what the named frames now show, symbols to reuse, new lessons only. Say which word is weakest and why.
```

### 77. T6 toys

Sonnet, started 2026-12-26 22:03

```text
Task T6: one repair, then draw and animate eleven toys and play things for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New ids (batch 5 in T1-report.md, document things_play, which exists): things/teddy_bear, balloon, drum, doll, blocks, kite, yo_yo, piano, box, microphone, headphones.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane", "Added after N1", "Temporary files" and "Things"), T1-report.md in full (its recipe is your method; view.html is the checking page), T2- to T5-report.md (lessons), the lessons in FN2-report.md that concern AniCraft itself, and your entries in words.md. Look at T2-sheet.png, T4-family.png and T5-sheet.png.

You hold the art lane alone. children.anicraft is saved; leave it unchanged.

1. things/glasses: the arms stand up from the frame like antennae in every frame. Draw them going back behind the lenses in slight perspective (short hinges at the outer rims, the arms running back and inwards, their ends curving down), and fold them inwards behind the lenses. Export, look at it, commit on its own.
2. The eleven new ones, large and centred, one family with the finished ball and things. For each: draw the still picture first and judge it at 300 and 120 px; ask what else a child of four could call it, and redraw until the answer is nothing (box clearly a cardboard box, not a present; microphone not an ice cream; yo_yo not a wheel; doll a rag doll that differs clearly from the girl of the feelings and actions; teddy bear clearly a stuffed toy with seams, not the bear of the animals). Faces only on the teddy bear and the doll. No letters or digits on the blocks: colours and shapes. Use the motion suggested in T1-report.md or a better one; each verb of the sentence in words.md must be visible; music notes grow and shrink, never fade.
3. Aim for under 45,000 bytes each, hard limit 100,000; inside x 3-297 and y 12-278 at every frame; no frozen stretch over half a second; frame 89 = frame 0. Export to assets/animations/things/, fixLottieOrder, look at all 90 frames.
4. Catalog lines and both wordings, word for word, each at its place in the order of words.md and in the list of things. Full unit tests after every commit that touches the catalog. Commit after every two or three finished objects with their catalog lines. If room runs short, finish fewer properly and say so.

Save T6-sheet.png (six frames each at 300 px, and 120 px; split into two files so that none is taller than 2400 px or wider than 1800 px; the glasses included). Commit only your documents, your JSON files, CritterCatalog.kt and CritterText.kt. Write T6-report.md: sizes, new shared symbols, new lessons only. Say which object is weakest and why.
```

### 78. Review of F4 feelings

Opus, started 2026-12-26 22:03

```text
Task RF4: review five new animated feelings and seven touched-up actions of a toddler toy for a round Wear OS watch, as of commit 1143f72 (read files with `git show 1143f72:<path>`; an artist is working in the tree now). New: feelings/grumpy, disappointed, guilty, grateful, hopeful. Touched up: actions/run, jump, stand, sleep, sit, lie_down, wake_up. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, and "Temporary files"), children.md, RC2-findings.md, F4-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rf4. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1. Put 3x face crops beside the nearest words: grumpy/angry/jealous, disappointed/sad/bored, guilty/shy/embarrassed/worried, grateful/loved/happy/proud, hopeful/excited/curious.
Check: with the sound off, would a child of four name the feeling or at least not take it for another word? Each verb of the sentence visible at 120 px? In hopeful: could the raised hands be taken for a rude gesture, a peace sign or horns, from any side, at any frame? If so give a concrete better pose. In grumpy: does the turn to the back and round again work as a movement, or does it jump? In disappointed: does the scoop come back in a believable or at least quiet way? Life, weight, timing; freezes, pops, flicker; joints, hands and fingers; anything cut off? The touched-up actions: is each RC2 finding cured at the frames it names, does the far pigtail read as the second pigtail in every pose, and no new faults? File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278 (a shoe contour at 279 is accepted), "ty" first. Catalog and text lines at the right place, equal to words.md, sentences true of the drawing, genders right in both languages. children.anicraft is now saved on one line: are its earlier scenes and symbols still the same as in a3d197e when compared as parsed JSON? Other exports unchanged?

Save your most telling sheet as RF4-sheet.png in the task folder. Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word. No praise, no taste. Important is for what a child would misread or a parent would find odd.
```

### 79. C3 feelings fixes and five actions

Opus, started 2026-12-26 22:28

```text
Task C3: repair the last batch of feelings, then animate five more actions with the two existing children of a toddler toy for a round Wear OS watch, using only the AniCraft MCP. New: actions/eat (girl), actions/drink (boy), actions/laugh (girl), actions/talk (boy), actions/sing (girl).

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding, including "Temporary files"), children.md (binding, with everything added since, up to RF4; it names the rest you must read), F1-, F2-, F3-, F4-, C1- and C2-report.md (reusable symbols, rig lessons, the cause of empty or split frames), RF4-findings.md, and your entries in words.md. Look at F4-faces.png, RF4-sheet.png, C2-sheet.png and F3-faces.png: that is the quality to match.

You hold the art lane alone. Check with anicraft_document which document is open and that it is saved, then open tools/anicraft/shared/children.anicraft.

1. RF4-findings.md, grumpy first, then hopeful, then the others. One pass; look at exactly the frames each finding names. Export the changed words again, look at all 90 whole frames, commit the repairs on their own, one commit per one or two words. The sentences stay as they are and must be true of the drawing.
2. The five actions. Each verb of the sentence in words.md must be visible at 120 px with the sound off:
- eat: a spoon goes from a bowl to the mouth, the mouth opens, closes, cheeks chew, she likes it. The food must reach the mouth and be gone from the spoon afterwards.
- drink: he lifts a cup or a glass with a straw, drinks, the level sinks or the cup tips, a small satisfied "ah". Not to be taken for eating.
- laugh: not "happy" (arms up) and not "excited". Eyes squeezed shut in arcs, mouth wide open, shoulders and belly shaking, one hand on the belly, leaning back and forward, perhaps a tear of laughter that flies off.
- talk: he talks to somebody: a speech bubble with a small picture in it (no letters), mouth moving in changing shapes, one hand explaining; differs from sing and laugh.
- sing: she sings into the air or with a small microphone (match the sentence), mouth long and round, eyes closed for a moment, swaying in rhythm, coloured notes that grow and drift.
These sit at the front or side view, whichever shows it better; hands that hold something have bent fingers around it, and mouth shapes change in rhythm, not at random. Put all five beside one another and beside happy, excited and the finished actions at 120 px, and change what is not told apart at once.
Draw one, judge it, export it, then go on; if room runs short, finish fewer words properly and say so. After each export run fixLottieOrder; look at all 90 whole frames and at the loop. Limit 300,000 bytes, aim 220,000. Commit each finished word with its catalog line in the ACTIONS list and both wordings right away, in the order of words.md; run the full unit tests before every such commit and after your last change.

Save C3-sheet.png (each new action at 12 frames, labelled), C3-repairs.png (before and after at the frames RF4 names) and C3-compare.png (the comparison at 120 px); no sheet wider than 1800 px or taller than 2400 px. Commit only children.anicraft, your JSON files, CritterCatalog.kt and CritterText.kt. Write C3-report.md: per finding what the named frames now show, symbols to reuse, new lessons only. Say which word is weakest and why.
```

### 80. Review of T5 and T6 things

Sonnet, started 2026-12-26 22:28

```text
Task RT56: review nineteen new animated things and ten repaired ones of a toddler toy for a round Wear OS watch, as of commit 5770168 (read files with `git show 5770168:<path>`; an artist is working in the tree now). New: things/hat, umbrella, sock, glasses, boot, shirt, pants, dress, teddy_bear, balloon, drum, doll, blocks, kite, yo_yo, piano, box, microphone, headphones. Repaired: bus, chair, towel, key, cookie, truck, bicycle, rocket, tractor, train, airplane, bathtub. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, "Temporary files" and "Things"), RT4-findings.md, T5-report.md, T6-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rt56. Treat the authors' reports as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1.
Check: is each RT4 finding cured at the very frames it names, and does the bus slow down, stop and start believably (road, wheels, bounce together)? Would a child of four name each new object at 120 px, and what else could they take it for (yo_yo as medal, glasses with two arches above the rims as goggles or a snail)? Does each verb of the sentence show? Do the drumsticks hit the drum, do the piano keys go down where the note rises, does the kite's line and tail follow, does the umbrella fold believably? Anything a toddler could find frightening? Freeze over half a second, pops, fades, open ends, anything cut off by the drawing edge or the round screen? File rules: ip 0, op 90, fr 30, 300 x 300, under 100,000 bytes, x 3-297, y 12-278, "ty" first. Catalog and both text lines at the right place, equal to words.md, articles and genders right in Spanish. Did these commits change any other export?
Already decided, do not report again: the doll's stitched mouth becomes a plain smile.

Save your most telling sheet as RT56-sheet.png in the task folder (no wider than 1800 px, no taller than 2400 px). Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per object. No praise, no taste. Important is for what a child would misread or a parent would find wrong.
```

### 81. T7 repairs and kitchen things

Sonnet, started 2026-12-26 23:15

```text
Task T7: repair some finished things, then draw and animate eight kitchen things for a toddler toy on a round Wear OS watch, using only the AniCraft MCP. New ids (batch 6 in T1-report.md, document things_kitchen, which exists): things/bottle, fork, plate, bowl, glass, pot, frying_pan, fridge.

Read first, in <repo>\.superpowers\sdd\2026-12-26-categories-full\ : rules.md (binding; "Art lane", "Added after N1", "Temporary files" and "Things"), T1-report.md in full (its recipe is your method; view.html is the checking page), T2- to T6-report.md (lessons), the lessons in FN2-report.md that concern AniCraft itself, RT56-findings.md, and your entries in words.md. Look at T2-sheet.png, T5-sheet.png and T6-sheet.png.

You hold the art lane alone. children.anicraft is saved; leave it unchanged.

1. Do all findings in RT56-findings.md, the bus, the umbrella and the doll first. Look at exactly the frames each finding names, at 300 px and 120 px, before you call it done; for the bus look at every frame from 60 to 89 and over the loop. Export again and commit the repairs on their own, in two or three commits.
2. The eight new ones, large and centred, one family with the finished cup and spoon. For each: draw the still picture first and judge it at 300 and 120 px; ask what else a child of four could call it, and redraw until the answer is nothing (glass clearly a drinking glass, not the cup and not the milk; bottle not the milk carton; bowl against plate and pot; frying_pan with a long handle). No faces, no lettering. If words.md means a baby bottle or a water bottle, draw that one. Use the motion suggested in T1-report.md or a better one; each verb of the sentence in words.md must be visible. Steam and bubbles grow and shrink, never fade; liquids keep a level surface when the vessel tilts.
3. Aim for under 45,000 bytes each, hard limit 100,000; inside x 3-297 and y 12-278 at every frame; no frozen stretch over half a second; frame 89 = frame 0. Export to assets/animations/things/, fixLottieOrder, look at all 90 frames.
4. Catalog lines and both wordings, word for word, each at its place in the order of words.md and in the list of things. Full unit tests before every commit that touches the catalog and after your last change. Commit after every two or three finished objects with their catalog lines. If room runs short, finish fewer properly and say so.

Save T7-sheet.png (the new ones, six frames each at 300 px, and 120 px) and T7-repairs.png (before and after at the frames the findings name); none wider than 1800 px or taller than 2400 px, split if needed. Commit only your documents, your JSON files, CritterCatalog.kt and CritterText.kt. Write T7-report.md: per finding what the named frames now show, sizes, new shared symbols, new lessons only. Say which object is weakest and why.
```

Follow-up, 2026-12-27 11:52: Continue T7, drawings only for now

```text
You were cut off by a usage limit, which has reset; go on with T7 where you stopped, with one change: drawings only for now. State at 12:52: a2ad1a7, a1e6fbd, bb0ddc4 and 6889408 are committed; pot.json and frying_pan.json are exported but not committed; things_kitchen.anicraft is open in AniCraft at scene index 7 (Pot) and has uncommitted changes. Save the document, finish pot and frying_pan, then draw fridge.

Do NOT edit or commit CritterText.kt, CritterCatalog.kt, Language.kt, UiText.kt or CritterTextTest.kt: somebody outside this task has uncommitted work there (a third language, Norwegian). Commit only things_kitchen.anicraft and your JSON files, with explicit paths. The catalog lines and wordings for pot, frying_pan and fridge follow later; list them as open in your report. If a unit test complains about files without a catalog line, report it and leave it.

Keep slow commands short: run independent checks at the same time in one call, and let your own measuring scripts finish in about a minute. Still do every check the task asks for. Then the sheets and T7-report.md as described.
```

### 82. Review of C3 actions

Opus, started 2026-12-26 23:15

```text
Task RC3: review five new animated actions and seven touched-up words of a toddler toy for a round Wear OS watch, as of commit deddcc1 (read files with `git show deddcc1:<path>`; an artist is working in the tree now). New: actions/eat, drink, laugh, talk, sing. Touched up: feelings/grumpy, hopeful, grateful, disappointed, guilty; actions/run, stand. Repository <repo>. Read .superpowers\sdd\2026-12-26-categories-full\rules.md (binding, especially "Added after N1": how reviewers work, and "Temporary files"), children.md, RF4-findings.md, C3-report.md, the entries in words.md, and .superpowers\sdd\2026-12-25-categories-pilot\art-review.md ("Check" and "Severity" apply; its tools do not). Change and commit nothing; keep your pages, scripts and server in your own scratchpad subfolder rc3. Treat the author's report as unverified claims.

Render the exported files with the lottie-web copy of tools/preview, on black, placed as the app does it (stageFit in PlayScreen.kt), at 300 px and 120 px, whole frames only: every third frame, every frame of fast motion or a swap, and 88, 89, 0, 1. Put the nearest words side by side: laugh/happy/excited/frustrated, talk/sing/eat, drink/eat.
Check: with the sound off, would a child of four name the action? Each verb of the sentence visible at 120 px? eat: does the food reach the mouth and is the spoon empty afterwards, does she chew? drink: frames 20-58 are said to change little: does it look frozen, and is the drinking seen? laugh: do the squeezed eyes and tears at 45-54 look like crying or anger? talk and sing: do mouth shapes move like speech and song? Hands around spoon, cup and microphone believable, finger count, elbows and wrists closed? Life, weight, timing; pops, flicker; anything cut off? The touched-up words: is each RF4 finding cured at the frames it names, and no new faults? File rules: ip 0, op 90, fr 30, 300 x 300, under 300,000 bytes, inside y 12-278 (279 at a contour is accepted), "ty" first. Catalog and text lines at the right place, equal to words.md, sentences true of the drawing, genders right in both languages. Other exports unchanged?

Save your most telling sheet as RC3-sheet.png in the task folder (no wider than 1800 px, no taller than 2400 px). Reply in under 30 lines: findings as Important / Minor with id, frame and a concrete fix; anything the next artists should do differently; what you did not check; verdict per word. No praise, no taste. Important is for what a child would misread or a parent would find odd.
```

## Shared rule files

Most prompts point to these files instead of repeating the rules. The working folder `.superpowers/` is not in git, so the text is kept here, as of 27 December 2026.

### .superpowers/sdd/2026-12-25-categories-pilot/global-constraints.md

````text
## Global Constraints

**Scope**
- Pilot only: happy, sad, angry, scared, surprised, shy, cry, smile. Draw nothing else. The owner approves the faces on a watch before any more art.
- Things ships with an empty catalog: hidden from the menu and settings, but its A-Z sorting and own item count work.
- Animal ids, animal files and how animals are generated do not change. Animal lines in `CritterCatalog.kt` keep the exact form `critter("id", 0xAARRGGBB, soundRes = R.raw.id),` because `tools/wire_sounds.py` edits them by pattern.
- No new dependencies. App titles stay "Tap a Critter" and "Toca un Animal".

**Working tree**
- Repository root: `<repo>`, branch `categories-pilot`. Paths below are relative to it. `SRC` = `app/src/main/java/com/example/crittertap`, `TEST` = `app/src/test/java/com/example/crittertap`.
- The owner has uncommitted work in `README.md`, `gradle/libs.versions.toml`, `tools/**`, `taskfile.yaml`. Do not revert, reformat, stage or edit any of it. The one exception is the README section added in Task 13.
- Commit each finished task to the local branch `categories-pilot` (agreed by the owner on 2026-12-25). Stage only the paths in the task's "Record changed files" step, by name: never `git add -A`, `git add .` or `git commit -a`. Never push, stash, reset, amend or switch branches. For `README.md`, commit only the section this plan adds and leave the owner's other README edits uncommitted.

**Tests**
- Unit tests: `.\gradlew.bat :app:testDebugUnitTest` (PowerShell) or `./gradlew.bat :app:testDebugUnitTest` (Git Bash), from the root. Success is `BUILD SUCCESSFUL`. One class: add `--tests "com.example.crittertap.data.CritterCatalogTest"`.
- Baseline before this plan: 49 tests, all passing.
- **How the build stays green before art exists:** Feelings, Things and Actions start as empty lists. A catalog entry and its wording are added only in the task that exports that item's file, after the export. A test fails if an entry has no file.

**Art**
- New art is made with AniCraft MCP commands only (`mcp__anicraft__anicraft_commands`, `_document`, `_run`, `_run_script`, `_render`; load them with ToolSearch). No Python or other drawing scripts. Never edit exported JSON: fix the scene and export again.
- **The AniCraft server holds ONE open document, shared by every agent in the session. Art tasks (5 to 12) run strictly one at a time, in order, and nothing else may use AniCraft while one runs.**
- `"confirm": true` is allowed only to replace `tools/anicraft/shared/children.anicraft`, the eight pilot JSON files, and files under `build/rig-trial/`.
- Frames are 0-based. Canvas 300 x 300, 30 fps, 90 frames (0 to 89), looping, exported with a transparent background. Frame 89 shows the same pose as frame 0.
- Keep every part inside the canvas and within 175 px of its centre (150, 150). The round watch cuts off the corners.
- Each exported child file is at most 300,000 bytes. Provisional until the owner tries a real watch: file size drives how long an animation takes to load, not how smoothly it plays.
- No motion inside a moving symbol: it is written out frame by frame and the file explodes. All motion sits on layers of the scene itself. Still symbols inside a symbol are fine.
- Anything dark at the silhouette (hair, shoes) gets a 3 px pale contour, `#FFE9CF`, so it shows on black.
- Pilot children, from each word's place in the spec's full list (odd = girl, even = boy): happy 1 girl, sad 2 boy, angry 3 girl, scared 4 boy, surprised 5 girl, shy 8 boy; cry 11 girl, smile 12 boy.

**Scene procedure (Tasks 5 to 12 follow it; their steps refer to P1 to P7)**

- **P1 Take the document.** Call `anicraft_document`. If `dirty` is true, stop and report: someone else's work is unsaved. Otherwise `file.open` `<repo>/tools/anicraft/shared/children.anicraft`. Read "Rig record" at the end of this plan.
- **P2 Make the scene.** `scene.select` the child's master (`rig/girl` or `rig/boy`), `scene.duplicate`, `scene.rename` to the item id, then `scene.move_down` until it is last. Never animate the master scene.
- **P3 Draw and animate.** New face parts become symbols in the Library folder `Shared` > `Face`, parts of one child in `Girl` or `Boy`, all with plain names ("Mouth wail"). Change a mouth by keyframes on the Mouth layer plus `element.swap_symbol`. Move parts with `timeline.create_motion_tween`, then `motion.set_key` (one property per call) and `motion.set_ease`. `file.save` after each stage.
- **P4 Look at the scene.** `anicraft_render` at frames 0, 15, 30, 45, 60, 75, 89 with `scale` 1. The stage is black, so this is how the watch shows it. Compare each picture with the task's beats and its "must read as" line. Check: no gaps at the joints, nothing cut off, hair visible on black, 0 and 89 alike. Fix and repeat until all hold.
- **P5 Export.** Run `mkdir -p app/src/main/assets/animations/feelings app/src/main/assets/animations/actions`. From `anicraft_document`, `from` = the sum of `frames` of all scenes before this one, `to` = `from` + 89. Run `file.export_lottie` with the absolute path, `from` and `to`. Then `file.save`, then run `./gradlew.bat :app:fixLottieOrder` from the root: the watch draws nothing until each shape's `ty` key comes first. Builds and unit tests run it too.
- **P6 Look at the exported file.** If nothing answers on `http://127.0.0.1:8099/`, start `python -m http.server 8099 --bind 127.0.0.1` from the root in the background. With the Playwright tools open `http://127.0.0.1:8099/tools/preview/index.html`, run this with `browser_evaluate` (set `ids`), then `browser_take_screenshot` with `fullPage`:

  ```js
  async () => {
    const ids = ["feelings/happy"], frames = [0, 15, 30, 45, 60, 75, 89];
    lottie.destroy();
    document.body.innerHTML = "";
    document.body.style.cssText = "margin:0;background:#000;width:1400px";
    const info = [];
    for (const id of ids) {
      const data = await (await fetch(`/app/src/main/assets/animations/${id}.json?${Date.now()}`)).text();
      const j = JSON.parse(data);
      info.push({ id, bytes: data.length, ip: j.ip, op: j.op, fr: j.fr, w: j.w, h: j.h, layers: j.layers.length });
      const row = document.body.appendChild(document.createElement("div"));
      row.style.cssText = "display:grid;grid-template-columns:repeat(7,200px)";
      for (const f of frames) {
        const cell = row.appendChild(document.createElement("div"));
        cell.style.cssText = "width:200px;height:200px";
        lottie.loadAnimation({ container: cell, renderer: "svg", loop: false, autoplay: false,
          animationData: JSON.parse(data) }).goToAndStop(f, true);
      }
    }
    return info;
  }
  ```

  Then set `frames` to the half frames `[15.9, 24.5, 33.5, 47.5].map(f => Math.floor(f) + 0.01)` and look at that row too. The app rounds a child down to a whole frame, so this is what the watch shows there. No gaps at the joints.

  Required: `ip` 0, `op` 90, `fr` 30, `w` and `h` 300, `bytes` at most 300000, and the row matches the P4 renders. If `op` - `ip` is not 90, the `to` frame is off: correct it and export again. If it is over size, apply the size ladder in "Rig record".
- **P7 Leave it clean.** `file.save`, confirm `dirty` is false. Close the browser, stop the server only if you started it, and delete the `.playwright-mcp` files you created.
- If AniCraft or Playwright tools are missing, or a command refuses something this plan does not cover, stop and report. Do not switch to scripts.
````

### .superpowers/sdd/2026-12-25-categories-pilot/art-implement.md

```text
# How to do one art task

You are the character animator of a Wear OS toy for young children. The owner asked for special attention to the faces. The girl, the boy, "happy" and "sad" are done and well liked: match their quality. The owner will edit this AniCraft document by hand, so new art is made only with AniCraft MCP commands (mcp__anicraft__*, loaded with ToolSearch), never with drawing scripts, the AniCraft command-line program, or hand-edited JSON.

Read first, in <repo>\ :
- the task's brief and `global-constraints.md`, in .superpowers\sdd\2026-12-25-categories-pilot\. "Scene procedure" P1 to P7 is how you work. Use the brief's exact values verbatim.
- "Rig record" at the end of docs\superpowers\plans\2026-12-25-categories-pilot.md: how the children are built, what makes files big, and AniCraft behaviour that cost earlier artists hours
- the finished pictures in the same .superpowers folder: task-5-extra.png, task-5-face.png, task-6-sheet.png, task-6-face.png, task-6-pair.png, task-7-sheet.png, task-8-sheet.png, task-8-face.png, task-9-sheet.png, task-10-sheet.png, task-11-sheet.png

What earlier reviews taught us
- Holding a tilt is cheap and changing it is not: tilt, hold, tilt back. The limit is 300,000 bytes.
- Children are shown on whole frames only. Judge whole frames.
- At watch size (about 120 px) a small movement must change brightness by about 75 levels or more to be seen; 49 was invisible.
- Repeated small movements need irregular timing, or they look mechanical.
- Nothing may freeze by accident. In a held pose keep a little life: a 1 px sink, one blink, a small sway.
- Hands reach the mouth only with the elbows outwards. Pupils move sideways at most about 4 px. The girl's brows can rise about 3 px above her "happy" height, the boy's 6-7 px, mostly at the inner ends.
- The end and start of the loop are easily dead: about 0.7 s of "angry" barely moves there. Put a small breath, blink or sway in it.
- A colour patch over the cheeks (blush) needs exactly the cheek's outline, or a double rim shows.
- For a hit or a jump, "angry" 36 and 48 are the model: a fast fall in one frame, the body lowest one frame later, the hair after that.
- Hands that come together in the middle, or part again, must not linger there: fists held together at the chest look like "please". Part them first, then lower them.
- Closed eyes with the mouth hidden look like a giggle. Keep such a blink to 2 frames.
- Drops, puffs and similar must not pop in or out in plain sight: hide the change in a blink or a fast movement, or fade over 2-3 frames.
- Half lids plus a one-sided or ticked smile is a smirk. Both corners must turn up.
- Named "Sine" eases are exported frame by frame. The same curve as a bezier made "shy" about a quarter smaller (see the Rig record).
- A "draw-order changes" note after an export is a real fault that AniCraft's own render hides. The cure is in the Rig record. Always look at the exported file.
- Extra layers: up to 4 are allowed in any scene if each earns its place.
- Think about what a child of four could mistake it for, and design against that.

Rules
- You are the only agent using AniCraft and the browser. If the document is dirty when you start, stop and report.
- After every export run `./gradlew.bat :app:fixLottieOrder` from the root.
- Do not change the master scenes, earlier scenes or shared symbols in a way that alters finished scenes. If you must improve a shared part, export every scene that uses it again, compare the frames, and say so.
- Leave alone: the virtual watch (emulator-5554), the owner's uncommitted files (including other files in tools/anicraft/), .worktrees/feelings.
- If a command refuses something the brief needs, stop and report BLOCKED or NEEDS_CONTEXT with what you tried.
- Do it all yourself; start no other agents or reviewers. A separate reviewer checks the result, and you may be resumed with findings.

Render often and look critically, at full size and at scale 0.4. When the brief's steps are done, run the full unit tests once and save in .superpowers\sdd\2026-12-25-categories-pilot\ (N is the task number):
- task-N-sheet.png: the exported scene at 12 well-chosen frames on black, including 0 and 89, labelled with frame numbers
- task-N-face.png: a large view of the face at two or three key frames
- any side-by-side comparison the brief asks for, as task-N-compare.png

Commit on branch categories-pilot: only the files in the brief's last step, plus the plan if you add to the Rig record, staged by name. Never amend. End the message with:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Write a full report to task-N-report.md in the same folder: new symbols, what you saw in the check frames, the size, anything new later artists must know (also added to the Rig record), the test run, files changed, what you are least happy with, concerns.

Reply in under 15 lines: Status (DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT), commit SHA and subject, size, a one-line test summary, concerns, and the report path.
```

### .superpowers/sdd/2026-12-25-categories-pilot/art-review.md

```text
# How to review one art task

You review one animated scene of a children's Wear OS toy: first whether it matches its requirements, then whether it is good. It is a task-scoped gate; a whole-branch review happens later.

Read, in this folder: the task's brief, `global-constraints.md`, the implementer's report and pictures. Also "Rig record" at the end of `docs/superpowers/plans/2026-12-25-categories-pilot.md` and the "Art" section of `docs/superpowers/specs/2026-12-25-categories-design.md`. The diff package holds a huge AniCraft document and one-line JSON: read only its Kotlin and plan parts.

Look for yourself; do not rely on the report's pictures.
- AniCraft (mcp__anicraft__*, through ToolSearch): anicraft_document, file.open, scene.select, anicraft_render, library.items, layer.parents. If the document is dirty when you start, stop and report. Look only: never edit, save or export, and leave it not dirty.
- The exported file, in the browser preview described in P6. Look at far more frames than the listed ones, above all where something moves fast, and at the loop from 89 to 0. Judge whole frames only: the app never shows in-between ones.
- Look at it at full size and at about 120 px, which is watch size.
- Stop any server you started and delete browser files you created.

Check
- The beats, face and "must read as / must not look like" lines of the brief. Would a child of four name this feeling or action with the sound off? What else could they take it for?
- Appeal, weight, timing, stiffness. Does anything pop, flicker, slide or freeze by accident?
- The face stays on the head; neck, sleeves, elbows and hips stay joined; nothing is cut off; hair shows on black; 89 matches 0.
- Export: `ip` 0, `op` 90, `fr` 30, 300 x 300, at most 300,000 bytes, no shape whose `ty` comes late, no split x and y.
- The scene has the right name, exact layer names, plain names in the Library, nothing unused. Master scenes and earlier scenes are unchanged unless the task says otherwise.
- `CritterCatalog.kt` and `CritterText.kt` match the brief word for word in both languages. Animal lines are untouched.

Rules: you are the only agent using AniCraft and the browser. Read-only on the working tree, index and branch. Do not run Gradle or touch the virtual watch (emulator-5554), the owner's uncommitted files or .worktrees/feelings. Do it all yourself; start no other agents. Treat the report as unverified claims. The implementer already ran the unit tests.

Severity: Critical and Important mean it cannot be trusted or copied until fixed: a wrong or confusing feeling, a visible break, a broken rule. Taste and polish are Minor. If the brief itself mandates a defect, report it as Important, labelled plan-mandated.

Reply with the report only, with a frame number or file:line for every finding:
### Spec Compliance (✅ or ❌ with details; ⚠️ for anything you cannot verify)
### Strengths
### Issues (Critical / Important / Minor), each with a concrete fix
### Assessment: Task quality: Approved | Needs fixes, with 1-2 sentences of reasoning
```

### .superpowers/sdd/2026-12-26-categories-full/rules.md

```text
# Rules for every agent of this build
Root: <repo>, branch categories-pilot. Plan: docs/superpowers/plans/2026-12-26-categories-full.md. Spec: docs/superpowers/specs/2026-12-25-categories-design.md.
Older notes that still hold: .superpowers/sdd/2026-12-25-categories-pilot/global-constraints.md (its "pilot only", "Animal ids do not change" and hint lines are superseded).

- The owner has uncommitted work: README.md, gradle/libs.versions.toml, tools/** (all of tools/anicraft/*.anicraft directly in that folder, tools/*.py, tools/critters, tools/preview), taskfile.yaml. Never edit, stage, revert or reformat it. New art goes only under tools/anicraft/shared/.
- Other agents work in the same tree at the same time. Touch only your own files. Commit with `git commit -m ... -- <paths>` after `git add` of new files by name. Never push, stash, reset, amend, switch branches, or use add -A / commit -a. If a build fails in a file that is not yours, wait a little and retry, then report it.
- The owner is debugging the app now: do not install on, clear or control any emulator or device that is already running, and do not run connectedDebugAndroidTest. Stop only programs you started.
- CritterCatalog.kt and CritterText.kt belong to the art lane. Every other Kotlin file and the Gradle files belong to task A1.
- No new dependencies. Start no other agents.
- End commit messages with a Co-Authored-By line naming the Claude model that did the work, address noreply@anthropic.com.
- Write a report to <task>-report.md in this folder. Reply in under 15 lines: status, commits, tests as actually run, concerns. State plainly what you did not check.

## Art lane
- Only AniCraft MCP commands (mcp__anicraft__*, load with ToolSearch). No drawing scripts, no AniCraft command-line program, no hand-edited JSON. You are the only agent using AniCraft and the browser. If `anicraft_document` says dirty when you start, stop and report. Leave it saved.
- Read "Rig record" at the end of docs/superpowers/plans/2026-12-25-categories-pilot.md first: size and export lessons. Procedure P4 to P7 in the older global-constraints.md is how you look, export and check. `"confirm": true` only for files your own task creates or its named document.
- Canvas 300 x 300, 30 fps, 90 frames, transparent, black in the app. Frame 89 = frame 0. Drawing between y 12 and y 278, within 175 px of the centre, all outlines closed. Dark silhouettes need a pale contour (#FFE9CF, 3 px).
- One scene per item, named by its id; motion only on layers of the scene, bezier eases, plain layer and symbol names so the owner can edit it.
- Look at every exported file, not only at AniCraft's render, at full size and at 120 px.
- After export run `./gradlew.bat :app:fixLottieOrder`.
- An item enters the catalog and both languages only after its file exists. Take its wording and colour from words.md in this folder.

## Added after N1
- Artists for animals and things: also read "Recipe for the next animals" in N1-report.md; N1-sheet.png is the quality to match.
- Reviewers never use AniCraft or the Playwright browser: the next artist holds both. Look at exported files with your own headless browser (for example `msedge --headless=new --user-data-dir=<temp folder> --screenshot=<png> --virtual-time-budget=5000 <url>`) and your own server on a port other than 8099, with your page kept in a temp folder. Reviewers change and commit nothing.
- Things go into tools/anicraft/shared/things_<kind>.anicraft, kinds: kitchen, food, furniture, home, clothes, school, tools, vehicles, places, play. Catalog order is always that of words.md, whatever the drawing order: insert each line at its place.
- Also read "What the recipe got wrong or left out" in N2-report.md. Newer reports may add more: read the latest one of your kind (N for animals, T for things).
- Every browser wait needs a time limit.

## Temporary files (added after RF3)
Every agent makes its own subfolder in the scratchpad, named after its task, and writes nothing into the scratchpad root.

## Things (added after RT23)
- Show the action entering its target: key in the hole, liquid stopping at the surface.
- Every bite or cut outline is closed; check it at 300 px.
- Effects never cover the part that names the object.
- Extras grow, drop or move in and out; never fade, never pop in one frame; hidden below 25% scale.
- Each verb of the sentence is visible.
- (RT4) Nothing travels while its door is open. Extras, crumbs and sparkles included, start and end at 25% scale or less, or leave the picture; a thing that "vanishes in mid-air" needs a place to land.
- (RT56) Repeating patterns (road, sleepers, rain) move with one shared offset; check the spacing on every frame of a stop or restart. Particles have scale keys at both ends. An effect sits over the thing that causes it.
```

### .superpowers/sdd/2026-12-26-categories-full/children.md

```text
# Drawing the children (feelings F1-F6, actions C1-C12)
Read rules.md first, then "Rig record" at the end of docs/superpowers/plans/2026-12-25-categories-pilot.md in full, then .superpowers/sdd/2026-12-25-categories-pilot/art-implement.md ("What earlier reviews taught us") and P1-P7 in global-constraints.md there. Look at task-5-face, task-6-pair, task-7-sheet, task-8-sheet, task-9-sheet, task-10-sheet, task-11-sheet and task-15-sheet (all .png there): the quality and the two characters to keep. The owner asks for the most care in the faces.

- Document: tools/anicraft/shared/children.anicraft. Scenes copied from rig/girl or rig/boy as in P2, named by id, always added last. Never change master scenes, finished scenes or shared symbols.
- Whole frames only (the app draws ids with "/" on whole frames). At most 300,000 bytes per file; aim for 220,000. Drawing inside y 12-278 and x 3-297.
- For each word, before drawing: write in your report the beats (frame ranges), the face (brows, lids, pupils, mouth, cheeks) and two lines, "must read as" and "must not look like", naming its nearest words here and in the finished ones. Brows, eyes, mouth AND posture must all speak, in a small story, not a held pose.
- Feelings show the child alone, felt from inside; actions show the deed, larger, with a prop or another angle. Two words that a child could mix up with the sound off are a fault.
- The sentence in words.md must be true of what is seen. If a better drawing needs another sentence, say so in the report and use the better one in both languages.
- Check hands: number of fingers, which hand, joints closed at elbow and wrist at every frame.
- Report: what the next artist can reuse, by exact symbol name; new lessons only.

## Added after review RF1
- Nothing may rely on the screen's rim to hide a cut: the app draws the canvas smaller than the screen. Everything ends in a finished, outlined shape, props and other people's hands too.
- Before you call a face done, put a 3x crop of it beside the nearest finished word. Brows AND mouth must both differ, not only the prop.
- A small hand movement needs a changing background behind it; skin on skin does not show. A still stretch over about 0.5 s looks frozen, the loop 80-89 and 0-10 included.
- Hands touching in front of the chest or under the chin read as "please": keep that for hopeful, grateful or worried.
- Swaying the torso needs the tops of the legs to follow.

## Added after review RF2
- Skin on skin failed three times: put cloth or a prop behind every hand or knee that tells the story, and check each verb of the sentence at 120 px.
- The tops of the legs follow EVERY sway of the torso. Four fingers on every hand (three dividing lines).
- A head that lays itself down stays over the body; 10-12 frames each way.
- nervous: hands at chest height on cloth, away from worried.

## Added after review RF3
- Two round shapes under a collar read as a chest: raised knees are ONE wide dome, darker than the torso, hem visible.
- A hand that scratches, grabs or holds has bent fingers, and what it touches reacts (hair, cloth, lid).
- After closing a joint, check it at 3x at both ends of the movement.
- Compare the posture, not only the face, with the finished words (hand on hip = proud).
- Do not write "repaired" for a finding before looking at the very frames it names.

## Added after review RC1
- Before animating a new view, put it beside the front view at 3x: sock, hem, shoe contour, laces, hair ties, lengths.
- Every paired part (pigtail, arm, leg) keeps its own recognisable end in the most extreme pose.
- Swinging fists stay below the chin.
- Extras (dust, stones, clouds, hearts) never fade: they grow, shrink or move, hidden below 25% scale.
- Ruling of the coordinator (after C2): in the girl's side view the far pigtail does NOT sit on the crown (reads as a cap). In a three-quarter view it belongs at the far side of the face: tie at the far temple, tail hanging or flying behind the far cheek, drawn behind the head. To be changed in rig/girl side by the next children's artist; re-export run, jump, stand and every later side-view word of hers.

## Added after review RC2
- A supporting hand ends on the top face of what it presses, never over its front edge.
- When a skirted body bends, the hem hangs down.
- A head on a pillow leaves the pillow readable at 120 px.

## Added after review RF4
- Head and body turn together, with a narrow in-between of 1-2 frames.
- Pupils aim at the object, not just "up".
- Passing arm poses are checked against finished words too (hands on hips = proud).
- Puffs leave the face before they shrink. A blink covers every change of mood.
- Hand signs must be safe and clear at 120 px: one large hand in front of cloth.

## Added after review RC3
- An act longer than half a second needs parts that move against each other; bobbing the whole figure does not count.
- What is eaten or drunk is visibly less afterwards.
- Report the top row as well as the lowest (inside y 12-278).
```
