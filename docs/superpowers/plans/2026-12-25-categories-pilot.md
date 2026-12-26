# Categories Pilot Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The app offers categories instead of one Play button, and Feelings (6 items) and Actions (2 items) play with new, hand-editable animated children, ready for the owner to judge the faces on a watch.

**Architecture:** `CritterCatalog` holds one list per `Category`; a category with no items is hidden, so the code is finished and green before any art exists. The play screen receives a ready-made list, so ordering and item counts live in the catalog and the settings. The art is one AniCraft document with a master scene per child and one scene per word, each exported to the app's asset folder.

**Tech Stack:** Kotlin, Compose for Wear OS, Lottie Compose 6.7.1, JUnit 4, AniCraft 0.3.0 (MCP).

**Spec:** `docs/superpowers/specs/2026-12-25-categories-design.md` ("Order of work" step 1 only)

## Global Constraints

**Scope**
- Pilot only: happy, sad, angry, scared, surprised, shy, cry, smile. Draw nothing else. The owner approves the faces on a watch before any more art.
- Things ships with an empty catalog: hidden from the menu and settings, but its A-Z sorting and own item count work.
- Animal ids, animal files and how animals are generated do not change. Animal lines in `CritterCatalog.kt` keep the exact form `critter("id", 0xAARRGGBB, soundRes = R.raw.id),` because `tools/wire_sounds.py` edits them by pattern.
- No new dependencies. App titles stay "Tap a Critter" and "Toca un Animal".

**Working tree**
- Repository root: `C:\Users\asahi\source\misc\watch-lottie-tap`, branch `categories-pilot`. Paths below are relative to it. `SRC` = `app/src/main/java/com/example/crittertap`, `TEST` = `app/src/test/java/com/example/crittertap`.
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

- **P1 Take the document.** Call `anicraft_document`. If `dirty` is true, stop and report: someone else's work is unsaved. Otherwise `file.open` `C:/Users/asahi/source/misc/watch-lottie-tap/tools/anicraft/shared/children.anicraft`. Read "Rig record" at the end of this plan.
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

## Review Focus

1. An item with no noise is tapped, even before the voice engine is ready: the words are spoken, then nothing, with no odd pause. (Task 1)
2. A category with fewer than 10 items is opened or adjusted in settings: no crash, and every item plays. (Task 3)
3. A saved number is larger than the category now holds, or a category the user never adjusted grows later: the number shown is never above what exists, and an untouched category plays everything. (Task 3)
4. A category holds a single item, as Feelings does after Task 5: double tap and bezel keep working. (Task 4)
5. Things runs in Spanish with a reduced number: the most familiar items are kept first, then sorted, with "Águila" before "Ardilla". (Task 2)

---

### Task 1: An empty noise is silence

**Files:**
- Modify: `SRC/audio/CritterVoice.kt` (`say`, about line 82; `replay`, about line 116), `SRC/data/CritterText.kt` (doc comment, lines 3-8)
- Test: `TEST/audio/CritterVoiceTest.kt`

**Interfaces:**
- Produces: `CritterText.noise` may be `""`. Signatures are unchanged.

- [ ] **Step 1: Write the failing tests** in `CritterVoiceTest`

```kotlin
private val quiet = text.copy(noise = "")

private fun queued(engine: FakeSpeechEngine) =
    engine.calls.filter { it !is FakeSpeechEngine.Call.Stop }

@Test
fun `an empty noise queues only the description`() {
    val (v, engine, _) = voice()
    v.say(cat, quiet)
    assertEquals(listOf(quiet.description), engine.spoken)
    assertEquals("no trailing pause", 1, queued(engine).size)
}

@Test
fun `an empty noise queues only the name on replay`() {
    val (v, engine, _) = voice()
    v.replay(cat, quiet)
    assertEquals(listOf(quiet.label), engine.spoken)
    assertEquals("no trailing pause", 1, queued(engine).size)
}

@Test
fun `an empty noise stays silent when the tap came before the engine was ready`() {
    val engine = FakeSpeechEngine()
    val v = CritterVoice(engine, FakeSoundPlayer())
    v.say(cat, quiet)
    engine.becomeReady()
    assertEquals(listOf(quiet.description), engine.spoken)
    assertEquals(1, queued(engine).size)
}

@Test
fun `a recording still plays when the noise is empty`() {
    val (v, engine, player) = voice()
    v.say(cat.copy(soundRes = 7), quiet)
    engine.finish("cat${CritterVoice.DESCRIBE_SUFFIX}")
    assertEquals(listOf(7 to 1f), player.played)
}
```

- [ ] **Step 2: Run** `.\gradlew.bat :app:testDebugUnitTest --tests "com.example.crittertap.audio.CritterVoiceTest"`. Expected: the first three FAIL (3 calls instead of 1), the fourth passes.
- [ ] **Step 3: Implement.** In both `say` and `replay`, queue the silence and the noise only when `critter.soundRes == null && text.noise.isNotEmpty()`. Say in the `CritterText` doc comment that an empty `noise` means nothing follows the words.
- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL, 53 tests.
- [ ] **Step 5: Record changed files:** `CritterVoice.kt`, `CritterText.kt`, `CritterVoiceTest.kt`.

---

### Task 2: Categories in the catalog

**Files:**
- Create: `SRC/data/Category.kt`
- Modify: `SRC/data/CritterCatalog.kt`
- Test: `TEST/data/CritterCatalogTest.kt`, `TEST/data/CritterTextTest.kt`

**Interfaces:**
- Produces:
  - `enum class Category { Animals, Feelings, Things, Actions }` (menu order)
  - In `CritterCatalog`: `val all: List<Critter>` (now every item of every category), `fun of(category: Category): List<Critter>`, `val available: List<Category>` (non-empty ones, in enum order), `fun deck(category: Category, count: Int, language: Language, items: List<Critter> = of(category)): List<Critter>`
  - `private val animals`, `feelings`, `things`, `actions`; art tasks add lines to `feelings` and `actions`

- [ ] **Step 1: Write the failing tests** in `CritterCatalogTest` (keep the existing three)

```kotlin
private val sample = listOf("zebra", "squirrel", "eagle", "ant", "spider").map { CritterCatalog[it] }

@Test
fun `every item belongs to exactly one category`() {
    assertEquals(CritterCatalog.all, Category.entries.flatMap { CritterCatalog.of(it) })
    assertEquals(120, CritterCatalog.of(Category.Animals).size)
}

@Test
fun `ids outside animals carry their category`() {
    (Category.entries - Category.Animals).forEach { category ->
        val prefix = "${category.name.lowercase()}/"
        assertTrue(CritterCatalog.of(category).all { it.id.startsWith(prefix) })
    }
}

@Test
fun `only categories with items are available`() {
    assertTrue(Category.Animals in CritterCatalog.available)
    Category.entries.forEach {
        assertEquals("$it", CritterCatalog.of(it).isNotEmpty(), it in CritterCatalog.available)
    }
}

@Test
fun `every item has its animation file and new ones stay under 300 kB`() {
    CritterCatalog.all.forEach { item ->
        val file = File("src/main/assets/${item.assetPath}")
        assertTrue("missing $file", file.isFile)
        if ('/' in item.id) assertTrue("$file is ${file.length()} bytes", file.length() <= 300_000)
    }
}

@Test
fun `things run A to Z by the name in the chosen language, ignoring accents`() {
    fun ids(language: Language) =
        CritterCatalog.deck(Category.Things, 5, language, sample).map { it.id }
    // Águila, Araña, Ardilla, Cebra, Hormiga
    assertEquals(listOf("eagle", "spider", "squirrel", "zebra", "ant"), ids(Language.SPANISH))
    assertEquals(listOf("ant", "eagle", "spider", "squirrel", "zebra"), ids(Language.ENGLISH))
}

@Test
fun `a smaller number keeps the first items, then sorts things`() {
    fun ids(category: Category) =
        CritterCatalog.deck(category, 3, Language.SPANISH, sample).map { it.id }
    assertEquals(listOf("eagle", "squirrel", "zebra"), ids(Category.Things))
    assertEquals("other categories keep catalog order",
        listOf("zebra", "squirrel", "eagle"), ids(Category.Animals))
}
```

In `CritterTextTest`: change `no wording is left blank` so `label` and `description` are checked for every id but `noise` only for `CritterCatalog.of(Category.Animals)`. Change `labels are unique within a language` to `labels are unique within a category`, looping over `Category.entries` as well. The other tests stay and now cover every category through `all`.

- [ ] **Step 2: Run** the two test classes. Expected: compilation FAILS (`Category` unresolved).
- [ ] **Step 3: Implement.** Create the enum. In `CritterCatalog`, rename the existing `all` list to `private val animals` without touching its lines, and add the three others as `private val feelings: List<Critter> = listOf()` and so on. Declare `all`, `available` and `byId` below the four lists, because an object initialises top to bottom. `deck` takes `count` items first and then, for `Things` only, sorts with `java.text.Collator.getInstance(language.locale)` at `Collator.PRIMARY` strength, comparing `CritterTexts.of(it.id, language).label`. Update the class comment: a new item's id carries its category (`feelings/happy`) and its file is `animations/<id>.json`.
- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL, 59 tests.
- [ ] **Step 5: Check the sound tool still sees the animals.** Run `python tools/wire_sounds.py --dry-run`. Expected: it lists animals from `ant` to `zebra` and nothing starting with `feelings`, and `git status --short` shows no new change from it.
- [ ] **Step 6: Record changed files:** `Category.kt`, `CritterCatalog.kt`, `CritterCatalogTest.kt`, `CritterTextTest.kt`.

---

### Task 3: A number of items per category

**Files:**
- Modify: `SRC/settings/SettingsRepository.kt`, `SRC/ui/SettingsScreen.kt`, `SRC/data/UiText.kt`, `SRC/ui/CritterApp.kt` (lines 68, 84, 90)
- Create: `TEST/settings/FakePreferences.kt`
- Test: `TEST/settings/SettingsRepositoryTest.kt` (create), `TEST/data/CritterTextTest.kt`

**Interfaces:**
- Consumes: `Category`, `CritterCatalog.of(category)`, `CritterCatalog.available` (Task 2)
- Produces:
  - `class SettingsRepository(prefs: SharedPreferences)` plus `constructor(context: Context)`, so `SettingsRepository(context)` still works
  - `val itemCounts: Map<Category, Int>` (Compose state, private set; replaces `catalogSize`), `fun updateItemCount(category: Category, value: Int)` (replaces `updateCatalogSize`)
  - `SettingsRepository.clampCount(value: Int, available: Int): Int` in the companion
  - `UiStrings.animals`, `.feelings`, `.things`, `.actions` and `fun UiStrings.nameOf(category: Category): String`

- [ ] **Step 1: Write the failing tests.** `FakePreferences(initial: Map<String, Any> = emptyMap())` implements `SharedPreferences` and its `Editor` over one public `val values: MutableMap<String, Any>`; methods the repository does not use throw `UnsupportedOperationException`.

```kotlin
class SettingsRepositoryTest {

    @Test
    fun `the number saved before categories carries over to animals`() {
        val settings = SettingsRepository(FakePreferences(mapOf("catalog_size" to 40)))
        assertEquals(40, settings.itemCounts[Category.Animals])
    }

    @Test
    fun `every category starts at everything and saves nothing by itself`() {
        val prefs = FakePreferences()
        val settings = SettingsRepository(prefs)
        Category.entries.forEach {
            assertEquals("$it", CritterCatalog.of(it).size, settings.itemCounts[it])
        }
        assertTrue(prefs.values.isEmpty())
    }

    @Test
    fun `changing one category leaves the others alone`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 40))
        val settings = SettingsRepository(prefs)
        settings.updateItemCount(Category.Feelings, 10)
        assertEquals(40, prefs.values["catalog_size"])
        assertTrue("catalog_size_feelings" in prefs.values)
        settings.updateItemCount(Category.Animals, 30)
        assertEquals(30, prefs.values["catalog_size"])
        assertEquals(30, settings.itemCounts[Category.Animals])
    }

    @Test
    fun `a saved number above what exists is brought down`() {
        val settings = SettingsRepository(FakePreferences(mapOf("catalog_size" to 999)))
        assertEquals(120, settings.itemCounts[Category.Animals])
    }

    @Test
    fun `the minimum is 10, or the category size when it has fewer`() {
        assertEquals(10, SettingsRepository.clampCount(5, available = 120))
        assertEquals(20, SettingsRepository.clampCount(20, available = 36))
        assertEquals(36, SettingsRepository.clampCount(46, available = 36))
        assertEquals(6, SettingsRepository.clampCount(-4, available = 6))
        assertEquals(6, SettingsRepository.clampCount(16, available = 6))
        assertEquals(0, SettingsRepository.clampCount(10, available = 0))
    }
}
```

In `CritterTextTest.ui strings exist for every language`, add every `strings.nameOf(category)` to the list of strings checked.

- [ ] **Step 2: Run** `--tests "com.example.crittertap.settings.SettingsRepositoryTest"`. Expected: compilation FAILS.
- [ ] **Step 3: Implement the repository.** Preference key: `catalog_size` for Animals, `catalog_size_<category name in lowercase>` for the others. The default is the category's size, and the value read is clamped too. Keep the counts in one `mutableStateOf` map.
- [ ] **Step 4: Add the wording.** English: Animals, Feelings, Things, Actions. Spanish: Animales, Emociones, Cosas, Acciones. The headings "Catalog Size" and "Tamaño del catálogo" stay.
- [ ] **Step 5: Update the settings screen.** Replace `catalogSize: Int` with `itemCounts: Map<Category, Int>` and `onCatalogSize` with `onItemCount: (Category, Int) -> Unit`. Under the existing size heading, show for each of `CritterCatalog.available` a `SectionLabel(strings.nameOf(category))` and a `CatalogSizeRow(size, max, onSize)`, where `max` is the category's size. Minus is enabled while `size > SettingsRepository.clampCount(0, max)`, plus while `size < max`, so both are off for a category of 10 or fewer. Update the preview. In `CritterApp`, pass `settings.itemCounts` and `settings::updateItemCount`, and give the play screen's factory `settings.itemCounts.getValue(Category.Animals)` until Task 4.
- [ ] **Step 6: Run the full unit tests, then** `.\gradlew.bat :app:assembleDebug`. Expected: BUILD SUCCESSFUL twice, 64 tests.
- [ ] **Step 7: Record changed files:** the four sources and three test files above.

---

### Task 4: Choose a category from the menu

**Files:**
- Modify: `SRC/ui/PlayViewModel.kt` (lines 46-52, 126-134), `SRC/ui/CritterApp.kt`, `SRC/ui/MenuScreen.kt`, `SRC/data/UiText.kt` (remove `play`)
- Test: `TEST/ui/PlayViewModelTest.kt`, `TEST/data/CritterTextTest.kt` (line 75), `app/src/androidTest/java/com/example/crittertap/ui/PlayScreenTest.kt` (lines 44, 118)

**Interfaces:**
- Consumes: `CritterCatalog.deck(category, count, language)`, `CritterCatalog.available`, `CritterCatalog.of(category)` (Task 2); `settings.itemCounts`, `strings.nameOf(category)` (Task 3)
- Produces:
  - `PlayViewModel(savedStateHandle: SavedStateHandle, critters: List<Critter>, shufflingMode: ShufflingMode = ShufflingMode.Random)` and `PlayViewModel.factory(critters: List<Critter>, shufflingMode: ShufflingMode)`
  - `Routes.PLAY = "play/{category}"`, `Routes.play(category: Category): String`
  - `MenuScreen(strings: UiStrings, categories: List<Category>, onPlay: (Category) -> Unit, onSettings: () -> Unit, modifier: Modifier = Modifier)`

- [ ] **Step 1: Write the failing tests.** In `PlayViewModelTest`, set `critters = CritterCatalog.of(Category.Animals)`, pass `critters` where the tests pass `critters.size`, and use `critters.take(10)` in the sequential test. Add:

```kotlin
@Test
fun `it plays only the list it was given`() {
    val few = critters.take(3)
    val viewModel = PlayViewModel(SavedStateHandle(), few)
    val seen = mutableSetOf(viewModel.uiState.value.critter)
    repeat(8) { viewModel.onNextCritterTriggered { critter, _ -> seen += critter } }
    assertEquals(few.toSet(), seen)
}

@Test
fun `sequential play and the bezel follow the given order`() {
    val deck = CritterCatalog.deck(Category.Things, 5, Language.SPANISH, critters.take(5))
    val viewModel = PlayViewModel(SavedStateHandle(), deck, ShufflingMode.Sequential)
    assertEquals(deck[0], viewModel.uiState.value.critter)
    viewModel.onNextCritterTriggered { _, _ -> }
    assertEquals(deck[1], viewModel.uiState.value.critter)
    viewModel.onRotaryScroll(1) { _, _ -> }
    assertEquals(deck[2], viewModel.uiState.value.critter)
}

@Test
fun `a category with a single item survives double taps and the bezel`() {
    val viewModel = PlayViewModel(SavedStateHandle(), critters.take(1))
    viewModel.onNextCritterTriggered { _, _ -> }
    viewModel.onRotaryScroll(-1) { _, _ -> }
    assertEquals(critters[0], viewModel.uiState.value.critter)
}

@Test
fun `the play route carries the category`() {
    assertEquals(Routes.PLAY.replace("{category}", "Feelings"), Routes.play(Category.Feelings))
}
```

- [ ] **Step 2: Run** `--tests "com.example.crittertap.ui.PlayViewModelTest"`. Expected: compilation FAILS.
- [ ] **Step 3: Implement the view model and routes.** The play destination reads `category` from its back stack entry's arguments with `Category.valueOf`, and passes `CritterCatalog.deck(category, settings.itemCounts.getValue(category), settings.language)` to the factory. Leave the "stop the voice" listener comparing with `Routes.PLAY`: a destination's `route` is the pattern, not the filled-in address.
- [ ] **Step 4: Implement the menu.** One `MenuButton` per entry of `categories`, in the Play button's colours, labelled `strings.nameOf(category)`, above Settings. `CritterApp` passes `CritterCatalog.available`. Remove `play` from `UiStrings` and both languages, and from `CritterTextTest`. Update the comments and preview in `MenuScreen.kt`; the preview passes `Category.entries`.
- [ ] **Step 5: Update `PlayScreenTest`.** Use `CritterCatalog.of(Category.Animals)` for the factory and for `catalog`.
- [ ] **Step 6: Run** `.\gradlew.bat :app:testDebugUnitTest :app:compileDebugAndroidTestKotlin :app:assembleDebug`. Expected: BUILD SUCCESSFUL, 68 unit tests. The menu shows Animals and Settings only, as no other category has items yet.
- [ ] **Step 7: Record changed files:** the four sources and three test files above. State that the device tests were compiled, not run, unless `adb devices` lists a device; if it does, also run `.\gradlew.bat :app:connectedDebugAndroidTest`.

---

### Task 5: The girl, "happy", and the rig decision

Prove one child from drawing to exported file before anything else is drawn.

**Files:**
- Create: `tools/anicraft/shared/children.anicraft`, `app/src/main/assets/animations/feelings/happy.json`
- Create, throwaway (ignored by git): `build/rig-trial/`
- Modify: `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`, and "Rig record" at the end of this plan

**Interfaces:**
- Consumes: the empty `feelings` list in `CritterCatalog` (Task 2)
- Produces: scene `rig/girl` with the layers below, Library folders `Girl`, `Boy` (empty) and `Shared` > `Face`, scene `feelings/happy`, and a filled "Rig record"

**The child, for both children.** Five years old, cartoon, front view, in the style of the app's animals: flat fills, a 3 px outline in a darker shade of each fill, big eyes with a glint. Standing height 250 px (y 28 to 278), centred on x 150. Head 100 px tall with the face filling it: eyes about 24 px wide, at 55% of the head's height. The girl: skin `#EDB98A`, auburn hair `#8A4B2A` in two bunches with coral ties `#FF6F61`, sunny yellow dress `#FFC93C`, white socks, red shoes `#D94A4A`.

**Layers of a master scene, top to bottom.** One object per layer, because children of a layer follow its first object. Exactly these names:

| Layer | Holds | Follows |
| --- | --- | --- |
| Forearm left, Forearm right | forearm and hand, turning at the elbow | its upper arm |
| Upper arm left, Upper arm right | turning at the shoulder | Torso |
| Brow left, Brow right | one brow each | Head |
| Upper lids | both lids, skin coloured with a dark lash edge | Head |
| Lower lids | both lids, skin coloured | Head |
| Pupils | both pupils with glints | Head |
| Mouth | one mouth symbol, swapped by keyframes | Head |
| Head | head, ears, nose, front hair, plus Eye white and Cheek symbols placed inside, still | Torso |
| Hair back | bunches, or the back of the hair | Head |
| Torso | body and clothes, turning at the hips | nothing |
| Leg left, Leg right | leg and shoe, turning at the hip | nothing |

That is 15 layers. A scene may add at most 2 more, for tears, sweat or blush. Open lids rest slightly over the eye whites, so "wide eyes" means lids fully up. "Left" is the viewer's left.

- [ ] **Step 1: Start the document.** Call `anicraft_document`; stop if `dirty` is true. Run `mkdir -p tools/anicraft/shared build/rig-trial`. Then `file.new` with width 300, height 300, fps 30; `doc.set_stage` with background `#000000`; rename the scene `rig/girl`; `file.save_as` to `tools/anicraft/shared/children.anicraft` (absolute path). If scene names refuse "/", use " - " instead and write that in the Rig record.
- [ ] **Step 2: Draw the girl** at rest, arms down, small closed smile. Turn each part into a graphic symbol (`modify.convert_to_symbol`), file it in its Library folder, and set its joint with `modify.transformation_point`. Render frame 0 at scale 1 and at scale 0.4. The smaller one must still read as a smiling girl.
- [ ] **Step 3: Parent the layers** as in the table with `layer.set_parent`, and extend every layer to 90 frames with `timeline.insert_frame`. Test: key Head rotation 12 at frame 45, render it, confirm the whole face and hair turn together, then undo.
- [ ] **Step 4: Animate `feelings/happy`** with P2 and P3.

  | Frames | Beat |
  | --- | --- |
  | 0-12 | Stands with a small smile, then her eyes widen: she has an idea |
  | 12-20 | Bends down, arms back |
  | 20-34 | Jumps about 24 px, both arms thrown up in a V, bunches trailing |
  | 34-42 | Lands with a small squash |
  | 42-72 | A second, smaller bounce, forearms waving overhead |
  | 72-89 | Settles back to the first pose |

  Face from frame 16 to 74: wide open laughing mouth with upper teeth and tongue, lower lids pushed up by the cheeks, brows high and round, pink cheeks.
  Must read as: joy with the whole body, sound off. Must not look like: a calm smile, or surprise (which has a round mouth and wide eyes).
- [ ] **Step 5: Check, export and measure** with P4, P5 and P6. This is the parented result.
- [ ] **Step 6: Try bones on a copy.** With `children.anicraft` saved, `file.save_as` to `build/rig-trial/bones.anicraft`. In its `feelings/happy`, remove the parents of torso, head and arms and connect those six parts with `bone.add` instead (hips to torso to head; torso to each upper arm to forearm). Key the same beats with `bone.pose`. Face layers follow the armature if `layer.set_parent` lets it lead with the head; if not, note that and measure the body alone. Export to `build/rig-trial/bones.json` and render frames 0, 30 and 60. Stop after one honest attempt: this is a measurement, not a second finished animation. Then `file.save` the copy and `file.open` `children.anicraft` again.
- [ ] **Step 7: Decide and record** in "Rig record". Keep parented layers if the file is at most 300,000 bytes and looks right, because every part stays a plainly named layer the owner can move by hand. Choose bones only if parented layers fail either point, bones pass both, **and** the face follows the head. In that case rebuild `rig/girl` and `feelings/happy` with bones in `children.anicraft` and repeat Step 5.
- [ ] **Step 8: If the chosen rig is over 300,000 bytes,** apply the size ladder in "Rig record" one rung at a time, exporting and measuring after each. If it is still over after the last rung, stop: save, record the numbers, add no catalog entry, and report. Tasks 6 to 12 must not start until the coordinator has a decision from the owner.
- [ ] **Step 9: Add the item.** In `CritterCatalog.feelings`:

```kotlin
critter("feelings/happy", 0xFFFFD54F),
```

At the end of the `english` and `spanish` maps in `CritterText.kt`:

```kotlin
"feelings/happy" to CritterText("Happy", "Happy. She is so happy that she jumps for joy.", "Yay!"),
```
```kotlin
"feelings/happy" to CritterText("Feliz", "Feliz. Está tan feliz que salta de alegría.", "¡Yupi!"),
```

- [ ] **Step 10: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 11: Record changed files:** `children.anicraft`, `happy.json`, `CritterCatalog.kt`, `CritterText.kt`, this plan. Report both measured sizes.

---

### Task 6: The boy, and "sad"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/feelings/sad.json`

**Interfaces:**
- Consumes: scene `rig/girl` and its layer names, Library folders `Girl` and `Shared` > `Face`, "Rig record" (Task 5)
- Produces: scene `rig/boy` with the same layer names and joints, Library folder `Boy`, scene `feelings/sad`

- [ ] **Step 1: P1, then make `rig/boy`.** Duplicate `rig/girl`, rename it and move it directly below `rig/girl`. For every part that differs, `library.duplicate` the girl's symbol, move the copy to `Boy`, redraw it, and swap it in with `element.swap_symbol`. Eye whites, pupils and mouths stay the shared ones. Same proportions and joints. The boy: skin `#B97A4B` (lids and hands too), short curly hair `#3A2A22` with the pale contour, teal T-shirt `#2BB3A3`, blue shorts `#4B6FD6`, white shoes `#F2F2F2`.
- [ ] **Step 2: Render `rig/girl` and `rig/boy`** at frame 0. They must look like two children of one family of drawings, told apart at scale 0.4, and the girl must be unchanged.
- [ ] **Step 3: Animate `feelings/sad`** with P2 and P3.

  | Frames | Beat |
  | --- | --- |
  | 0-20 | Stands slumped, shoulders low, arms hanging, head tilted down |
  | 20-40 | A slow sigh: the torso rises about 4 px, then sinks lower |
  | 40-70 | Looks up for a moment, lip trembling, then drops his eyes again |
  | 70-89 | Back to the first slump |

  Face: inner ends of the brows raised, upper lids half down, pupils low, small mouth turned down whose lower lip trembles (swap two mouths every 3 frames from 44 to 66).
  Must read as: quiet, heavy sadness felt inside. Must not look like: crying. **No tears**, hands never near the face, slow movement only.
- [ ] **Step 4: Check, export and view** with P4, P5 and P6.
- [ ] **Step 5: Add the item** after `feelings/happy` in the catalog and in both maps:

```kotlin
critter("feelings/sad", 0xFF64B5F6),
```
```kotlin
"feelings/sad" to CritterText("Sad", "Sad. He looks down and his lip trembles.", ""),
```
```kotlin
"feelings/sad" to CritterText("Triste", "Triste. Mira hacia abajo y le tiembla el labio.", ""),
```

- [ ] **Step 6: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 7: Record changed files:** `children.anicraft`, `sad.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 7: "Angry"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/feelings/angry.json`

**Interfaces:**
- Consumes: scene `rig/girl`, "Rig record" (Task 5); catalog entry `feelings/sad` (Task 6)
- Produces: scene `feelings/angry`

- [ ] **Step 1: Animate `feelings/angry`** (girl) with P1, P2 and P3.

  | Frames | Beat |
  | --- | --- |
  | 0-18 | Arms crossed over her chest, looking sideways, brows lowering |
  | 18-30 | Arms snap down to stiff fists, she turns to face us and leans in |
  | 30-54 | Stamps one foot twice, at 36 and 48, the body jolting each time |
  | 54-72 | Shakes with a puff, cheeks red |
  | 72-89 | Crosses her arms again |

  Face: brows low and steep towards the nose, upper lids flat across the eyes, clenched teeth in a square mouth from 28 to 70, a tight line the rest of the time, a red blush layer fading in and out.
  Must read as: cross, about to shout. Must not look like: scared or sad. The brows' inner ends are the lowest point.
- [ ] **Step 2: Check, export and view** with P4, P5 and P6.
- [ ] **Step 3: Add the item** after `feelings/sad` in the catalog and in both maps:

```kotlin
critter("feelings/angry", 0xFFFF6B5E),
```
```kotlin
"feelings/angry" to CritterText("Angry", "Angry. She crosses her arms and stamps her foot.", "Grrr!"),
```
```kotlin
"feelings/angry" to CritterText("Enfadada", "Enfadada. Cruza los brazos y da pisotones.", "¡Grrr!"),
```

- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 5: Record changed files:** `children.anicraft`, `angry.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 8: "Scared"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/feelings/scared.json`

**Interfaces:**
- Consumes: scene `rig/boy` (Task 6), "Rig record" (Task 5); catalog entry `feelings/angry` (Task 7)
- Produces: scene `feelings/scared`

- [ ] **Step 1: Animate `feelings/scared`** (boy) with P1, P2 and P3.

  | Frames | Beat |
  | --- | --- |
  | 0-14 | Stands uneasy, eyes sliding to one side |
  | 14-24 | Flinches away from that side, shoulders up, knees together |
  | 24-66 | Shivers (2 px side to side, every 2 frames), both hands in front of his mouth, peeking over them |
  | 66-89 | Checks the other side and lowers his hands to the first pose |

  Face: brows high with the inner ends up, upper lids fully up, pupils small and darting, wavy tense mouth before the hands cover it, one or two sweat drops on the forehead.
  Must read as: wants to hide. Must not look like: surprise. He shrinks and pulls away; surprise opens up.
- [ ] **Step 2: Check, export and view** with P4, P5 and P6.
- [ ] **Step 3: Add the item** after `feelings/angry` in the catalog and in both maps:

```kotlin
critter("feelings/scared", 0xFFB39DDB),
```
```kotlin
"feelings/scared" to CritterText("Scared", "Scared. He shivers and hides behind his hands.", "Eek!"),
```
```kotlin
"feelings/scared" to CritterText("Asustado", "Asustado. Tiembla y se esconde detrás de sus manos.", "¡Ay!"),
```

- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 5: Record changed files:** `children.anicraft`, `scared.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 9: "Surprised"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/feelings/surprised.json`

**Interfaces:**
- Consumes: scene `rig/girl`, "Rig record" (Task 5); catalog entry `feelings/scared` and `scared.json` (Task 8); `happy.json` (Task 5)
- Produces: scene `feelings/surprised`

- [ ] **Step 1: Animate `feelings/surprised`** (girl) with P1, P2 and P3.

  | Frames | Beat |
  | --- | --- |
  | 0-18 | Stands relaxed, looking down to one side, and notices something |
  | 18-24 | Freezes and blinks once |
  | 24-36 | A quick jump of about 16 px, arms flying out to the sides, bunches up |
  | 36-72 | Stares at us without moving, hands to her cheeks |
  | 72-89 | Lets out her breath and returns to the first pose |

  Face from 24 to 74: lids fully up so all the white shows, brows as high as they go and round, mouth a tall "O".
  Must read as: "Oh! I did not expect that." Must not look like: scared (no shrinking, no shiver, no sweat) or happy (no smile, no teeth).
- [ ] **Step 2: Check, export and view** with P4, P5 and P6, using `ids = ["feelings/surprised", "feelings/scared", "feelings/happy"]`. All three rows must be told apart at a glance. If not, change surprised.
- [ ] **Step 3: Add the item** after `feelings/scared` in the catalog and in both maps:

```kotlin
critter("feelings/surprised", 0xFFFFB74D),
```
```kotlin
"feelings/surprised" to CritterText("Surprised", "Surprised. She jumps and opens her eyes very wide.", "Oh!"),
```
```kotlin
"feelings/surprised" to CritterText("Sorprendida", "Sorprendida. Da un salto y abre mucho los ojos.", "¡Oh!"),
```

- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 5: Record changed files:** `children.anicraft`, `surprised.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 10: "Shy"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/feelings/shy.json`

**Interfaces:**
- Consumes: scene `rig/boy` (Task 6), "Rig record" (Task 5); catalog entry `feelings/surprised` (Task 9); `sad.json` (Task 6)
- Produces: scene `feelings/shy`

- [ ] **Step 1: Animate `feelings/shy`** (boy) with P1, P2 and P3.

  | Frames | Beat |
  | --- | --- |
  | 0-20 | Hands clasped in front, one toe turned in, head tilted, looking away |
  | 20-40 | Peeks at us from the corner of his eye |
  | 40-52 | Caught: looks away fast, shoulders up, cheeks turning pink |
  | 52-76 | Sways gently from side to side, a tiny smile appearing |
  | 76-89 | Back to the first pose |

  Face: brows slightly raised in the middle, lids half down, pupils to the side and low, tiny crooked smile, a pink blush layer.
  Must read as: wants to say hello but does not dare. Must not look like: sad. The smile and the pink cheeks make the difference.
- [ ] **Step 2: Check, export and view** with P4, P5 and P6, using `ids = ["feelings/shy", "feelings/sad"]`. The two rows must be told apart at a glance. If not, change shy.
- [ ] **Step 3: Add the item** after `feelings/surprised` in the catalog and in both maps:

```kotlin
critter("feelings/shy", 0xFFF48FB1),
```
```kotlin
"feelings/shy" to CritterText("Shy", "Shy. He looks away and his cheeks turn pink.", ""),
```
```kotlin
"feelings/shy" to CritterText("Tímido", "Tímido. Aparta la mirada y se le ponen rosas las mejillas.", ""),
```

- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 5: Record changed files:** `children.anicraft`, `shy.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 11: "Cry"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/actions/cry.json`

**Interfaces:**
- Consumes: scene `rig/girl`, "Rig record" (Task 5); the empty `actions` list in `CritterCatalog` (Task 2); `sad.json` (Task 6)
- Produces: scene `actions/cry`

- [ ] **Step 1: Animate `actions/cry`** (girl) with P1, P2 and P3. She **sits on the ground**, legs out in front, larger than in the feelings: the head about 120 px tall. Draw a new symbol for the bent leg and swap it in.

  | Frames | Beat |
  | --- | --- |
  | 0-45 | Both fists at her eyes, twisting, shoulders shaking every 8 frames |
  | 45-65 | Fists come away, head back, mouth wide open in a wail |
  | 65-89 | Fists return to her eyes |

  Face: eyes squeezed shut in curved lines (lids fully down), brows' inner ends up, big wailing mouth. Two tear layers run the whole time: large pale blue drops `#8FD3FF` falling from each cheek, each path starting and ending invisible so the loop has no jump.
  Must read as: loud crying. Must not look like: sad, which is standing, quiet and dry-eyed.
- [ ] **Step 2: Check, export and view** with P4, P5 and P6, using `ids = ["actions/cry", "feelings/sad"]`. In every column the two must differ in pose, face and tears. If not, change cry.
- [ ] **Step 3: Add the item** as the first line of `CritterCatalog.actions` and at the end of both maps:

```kotlin
critter("actions/cry", 0xFF4FC3F7),
```
```kotlin
"actions/cry" to CritterText("Cry", "Cry. She rubs her eyes and big tears fall.", "Waah! Waah!"),
```
```kotlin
"actions/cry" to CritterText("Llorar", "Llorar. Se frota los ojos y le caen lágrimas grandes.", "¡Buaaa! ¡Buaaa!"),
```

- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 5: Record changed files:** `children.anicraft`, `cry.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 12: "Smile"

**Files:**
- Modify: `tools/anicraft/shared/children.anicraft`, `SRC/data/CritterCatalog.kt`, `SRC/data/CritterText.kt`
- Create: `app/src/main/assets/animations/actions/smile.json`

**Interfaces:**
- Consumes: scene `rig/boy` (Task 6), "Rig record" (Task 5); catalog entry `actions/cry` (Task 11); `happy.json` (Task 5)
- Produces: scene `actions/smile`

- [ ] **Step 1: Animate `actions/smile`** (boy) with P1, P2 and P3. **Close view:** head and shoulders only, the head about 190 px tall, the body leaving through the bottom of the canvas. Delete the leg layers from this scene.

  | Frames | Beat |
  | --- | --- |
  | 0-16 | Calm face, closed straight mouth, looking at us |
  | 16-40 | The corners of the mouth rise slowly, then the lips part into a broad smile full of teeth |
  | 40-70 | Holds it, tilts his head, both index fingers pointing at his cheeks |
  | 70-89 | Hands drop and the smile eases back to the calm face |

  Use at least four mouths for the change, so it grows rather than jumps. Cheeks lift, lower lids rise a little, eyes stay open and warm, brows relaxed.
  Must read as: "this is how you smile". Must not look like: happy, which is a whole girl jumping with her arms up. Here nothing jumps and the mouth is the only big movement.
- [ ] **Step 2: Check, export and view** with P4, P5 and P6, using `ids = ["actions/smile", "feelings/happy"]`. The two rows must differ in framing, movement and mouth. If not, change smile.
- [ ] **Step 3: Add the item** after `actions/cry` in the catalog and in both maps:

```kotlin
critter("actions/smile", 0xFFAED581),
```
```kotlin
"actions/smile" to CritterText("Smile", "Smile. He shows his teeth in a great big smile.", ""),
```
```kotlin
"actions/smile" to CritterText("Sonreír", "Sonreír. Enseña los dientes con una sonrisa enorme.", ""),
```

- [ ] **Step 4: Run the full unit tests.** Expected: BUILD SUCCESSFUL. Then P7.
- [ ] **Step 5: Record changed files:** `children.anicraft`, `smile.json`, `CritterCatalog.kt`, `CritterText.kt`. Report the size.

---

### Task 13: README, full check and debug build

**Files:**
- Modify: `README.md` (one added section, directly before `## Adding a language`)

**Interfaces:**
- Consumes: everything above, and "Rig record"

- [ ] **Step 1: Add the section** `## Categories and the children`. Change no other line of the README. It covers, briefly:
  - The menu offers each category that has items; Things appears once it has some. Each has its own number of items in Settings. Things runs A to Z in the chosen language.
  - An id outside Animals carries its category (`feelings/happy`), and its file is `app/src/main/assets/animations/<id>.json`. An empty noise means nothing is said after the words.
  - To edit a word: open `tools/anicraft/shared/children.anicraft` in AniCraft and pick the scene named after its id. To change a child everywhere, edit its symbols in the Library folders `Girl`, `Boy` or `Shared` > `Face`. The `rig/…` scenes are the resting poses that new scenes are copied from.
  - To export a word: export Lottie over that scene's frames only (`from` = the frames of all scenes before it, `to` = `from` + 89), transparent background, to its app file. Never edit the JSON by hand, because the next export would lose it.
  - Limits: 300 x 300, 30 fps, 90 frames, at most 300 kB, no motion inside a moving symbol. Include the rig that was chosen.
- [ ] **Step 2: Check all eight together** with P6, with every pilot id in `ids`. Each row is distinct, and every size is at most 300000. Then P7.
- [ ] **Step 3: Full run.** `.\gradlew.bat :app:testDebugUnitTest :app:compileDebugAndroidTestKotlin :app:assembleDebug`. Expected: BUILD SUCCESSFUL, 71 unit tests, 0 failures, and `app/build/outputs/apk/debug/app-debug.apk` exists.
- [ ] **Step 4: Check the owner's work is intact.** `git diff --stat -- gradle/libs.versions.toml tools` shows the same five files as before the plan: `libs.versions.toml` 2, `critters/__init__.py` 4, `gen_critters.py` 15, `live_preview.py` 12, `animations_data.js` 2 changed lines. If the owner changed them meanwhile, report it and touch nothing. `git diff README.md` still holds their `taskfile.yaml` and `gen_anicraft.py` additions. `git diff --cached` is empty.
- [ ] **Step 5: Record changed files:** `README.md`, plus the full list for the whole plan from `git status --short`. Report the eight sizes.

**For the owner, on a real watch** (nothing else is drawn until they approve):
1. The faces: is each feeling clear at arm's length with the sound off? Are the girl and boy likeable?
2. Sad against Cry, and Happy against Smile: never confused?
3. Any stutter, above all in the largest file, and right after a double tap?
4. Dark hair and shoes visible on black; nothing cut off by the round edge or covered by the name.
5. The menu: Animals, Feelings, Actions, Settings, all easy to reach. Things is absent.
6. Speech in both languages. Sad, Shy and Smile end after the words, with no noise. "Enfadada" and "Sorprendida" for the girl, "Asustado" and "Tímido" for the boy.
7. Settings: the number chosen for Animals before the update is still there. Feelings and Actions show 6 and 2 with both buttons off.
8. Open `children.anicraft` in AniCraft: can they find a scene and a face part by name, and move it?

---

## Rig record

*Filled in by Task 5. Tasks 6 to 12 follow it.*

| | Parented layers | Bones |
| --- | --- | --- |
| Size of `feelings/happy` (bytes) | first version 1,309,372; after the ladder 145,879; after the first review **195,814 without** head tilt and body lean, **289,345 with** them | 416,742 (one trial, before the drawing was simplified) |
| Layers in the exported file | 101, then 69, now 71 | 91 |
| Face follows the head | yes | no: it follows the torso, and slides off the head when the head tilts |
| Looks right at frames 0, 30, 60 | yes | yes, but wrong at frame 50 (the face slides) |

- **Chosen rig:** parented layers. The bones trial failed both the size and the face. It was not measured again with the simplified drawing, because the face alone rules it out.
- **Rungs of the size ladder used:** 1 (keys that change nothing, and all scaling and turning of torso, head and hair, removed; no parent had to go): 228,729 bytes. Then 5, taken before 2 to 4 because it costs the owner no movable part (shapes of one style joined into one path, two finger outlines simplified): 154,657 bytes. Then part of 3 (resting and raised lower lids are two swapped symbols, not one stretched symbol) and fewer upper-arm keys: 145,879 bytes. Rungs 2 and 4 were not needed.
- **Anything a later scene must know:**
  - "/" works in scene names. Export ranges since Task 6: `rig/girl` 0-89, `rig/boy` 90-179, `feelings/happy` 180-269, `feelings/sad` 270-359, `feelings/angry` 360-449, `feelings/scared` 450-539, `feelings/surprised` 540-629, `feelings/shy` 630-719, `actions/cry` 720-809, `actions/smile` 810-899. New scenes go last.
  - **`scene.duplicate` drops every layer parent,** and the parts fly to a corner. Right after duplicating, set them again with `layer.set_parent` and `"keep": false`: Head and both upper arms to Torso; each forearm to its upper arm; brows, lids, pupils, mouth, Hair back (and Blush) to Head. Frame 0 must then look like `rig/girl`.
  - **What makes the file big.** Every shape becomes its own exported layer, about 0.6-1 KB when still. Moving a part by x and y only is cheap (about 1 KB a shape). Turning a parent writes the position of every shape under it frame by frame (3-6 KB a shape). Turning is allowed, but the full set in `happy` (Head and Torso turning for most of the scene) cost about 94,000 bytes and leaves about 10,000 spare. A scene that also needs tears or sweat should turn less: keep Head and Torso still for part of the scene, or turn one of them only. Turning Torso also writes out everything on Head. Scaling anything with an outline is the worst (10-37 KB a shape): never put scale keys on Torso, Head, Hair back, legs, brows or lids. One constant scale without keys costs nothing (see Task 11).
  - Give a child and its parent keys on the same frames with the same ease, or keep one of them still. Otherwise the motion is written frame by frame.
  - After every export look for shapes with separate x and y positions (`"s":true` inside `"p"`). The browser preview then shows an empty picture. It happens when x and y, or a turn and x, end on different frames. Let the last keys of x, y and rotation on Torso and Head fall on the same frame, and put rotation keys a frame after the x keys.
  - The watch player drops a last keyframe without `"h": 1`; after a hold, the held pose then stays until the layer ends (a foot in the air, lids half shut), while the browser looks right. Since Task 14 `fixLottieOrder` marks such a keyframe as a hold, so nothing needs doing in AniCraft.
  - Keep the whole drawing at y 12 or lower down, or it covers the hint above it on the watch. From the resting pose there are 16 px of room for a jump: make it feel higher with a deeper crouch first, and by pulling the legs up 5 px more than Torso.
  - **The bottom of the canvas is not the edge of the screen,** and its sides are not either. The name stands below it, so anything that runs off the canvas shows a hard cut line on the watch. End every drawing above y 278 and close its outline.
  - Crouch and squash: lower Torso over planted legs (10-18 px). The dress hides the overlap, nothing is scaled.
  - Several outlines of the same fill and stroke in one `draw.path` count as one shape.
  - For a new version of a part use `library.duplicate` and redraw inside it, so the joint stays put; then `timeline.goto`, `layer.select` with `"select": true`, `element.swap_symbol`. The swap changes only the keyframe under the playhead.
  - Coordinates inside a symbol start at its own registration point, not at the stage corner.
  - `Lower lids` is the resting pair and is nearly invisible. `Lower lids half` (at y 16.6) covers the bottom third of the eye; use it for 2 frames on the way in and out. `Lower lids raised` pushes the eyes up into a laugh: rest it at y 16.6 and never lower than y 20, or its skin colour reaches the cheeks.
  - `element.set_stroke` with only `cap` adds an outline to a shape that has none.

*Added by Task 6 (the boy, "sad"):*

- **Sizes:** `feelings/sad` is **109,016 bytes** (52 exported layers). Joining the two eye whites and the two cheeks took `feelings/happy` from 289,345 to 277,740 bytes with no visible change; after the new `Lower lids` it is **276,704 bytes** (67 layers). The symbols are now `Eye whites` and `Cheeks`, one instance of each inside the head.
- **Holding a tilt is cheap, changing it is not:** tilt, hold, tilt back. `sad` holds Torso at 2 degrees for the whole scene and Head at 7, turns Head only at 40-48 and 60-70, and does the sigh with y only. That version was 93,503 bytes. Letting both upper arms turn 3-4 degrees with the sigh added about 8,500.
- **The boy:** `rig/boy` has the girl's layer names, joints and resting places. His own symbols are in `Boy`, including `Boy cheeks`, brows, upper lids and lower lids, because those carry skin or hair colour. Eye whites and mouths are the shared ones. Pupils are `Pupils brown` for him and `Pupils green` for her, both in `Shared` > `Face`. Skin `#B97A4B` with outline `#7A4A2A`; neck `#A4683C`; nose and ear lines `#8A5330`; hair `#3A2A22` with outline `#1D1310` and highlights `#7A5642`; shirt outline `#17776B`; brows `#2A1C16`; lashes `#2A1A12`.
- **Boy symbols that exist:** Boy head, hair back, torso, leg left/right, upper arm left/right, forearm left/right, cheeks, brow left/right, brow left/right sad, upper lids, upper lids half, upper lids closed, lower lids.
- **Not drawn yet for him:** open hands, high brows, fully raised lower lids. The girl's or shared ones have her skin or hair colour: duplicate them into `Boy` and recolour before use.
- `Boy upper lids half` is the heavy, outward-sloping lid of `sad`; it can move by y from -14.4 to -4 without showing the top of the eye. `Boy upper lids closed` stays at y -9.8, and a slow blink is half lid down, 4 frames closed, half lid up.
- For the opposite child, a face symbol without skin or hair colour (a mouth) goes in `Shared` > `Face`. Lids and brows do not.
- `draw.path` without `"stroke": null` draws the tool's own dark outline. Always give both `fill` and `stroke`.
- `motion.set_ease` changes only the segment that holds `frame` (or the playhead), not the whole track. Call it once per segment, with a frame inside it.
- `Lower lids` and `Boy lower lids` at rest (y 25.62) follow the round bottom of the eye from outside and cover nothing. Lower than about y 26 they cut into the top of the cheeks.
- Pupils high under a half lid look like an eye-roll. For a pleading look up, raise the lids as well, so the big glint stays visible.
- **Trembling lip:** upper line almost still, lower lip in three positions (`Mouth sad`, `Mouth sad tremble 1` up and right, `Mouth sad tremble 2` down and left with a sliver of dark), each held 1 or 2 frames. In `sad` (46-62) the holds are irregular since Task 12b: high 2, middle 2, high 2, middle 1, low 2, high 2, middle 2, high 1, middle 1, high 2. The dark sliver shows only once, at 53-54. A regular order looks mechanical. Meanwhile the body sinks 1 px, so nothing is frozen. Check it at 120 px: thin lines alone do not show there, the dark sliver does.
- A red lower lip closed off by a line looks like painted lips. Keep the lip close to the skin colour.
- Pupils move sideways at most about 4 px. At 6 the iris spills onto the skin.
- Hands reach the mouth only with the elbows outwards. With the elbows inwards the arms cross into an X.
- `motion.split` copies the value at the cut into both parts. Before swapping the symbol of the middle part, set its own y.

*Added by Task 7 ("angry", the girl):*

- **Size:** `feelings/angry` is **231,562 bytes** (95 exported layers). Torso and Head turn at 17-25 and 70-79 and hold in between. Every swapped symbol adds exported layers, but a still one is cheap: all the puffs together cost about 18,000 bytes.
- **New symbols.** `Girl`: `Girl arms crossed`, `Girl forearm left fist`, `Girl forearm right fist`. `Shared` > `Face`: `Brow left angry`, `Brow right angry`, `Upper lids angry`, `Mouth tight`, `Mouth clenched teeth`, `Blush red`. `Shared`: `Puff small`, `Puff big`, `Puff fading`. Brows and lids carry her hair and skin colour, and so do the fists: for the boy, duplicate them into `Boy` and recolour. Mouths, `Blush red` and puffs fit both children.
- **Crossed arms** are one drawing (both arms, sleeves and hands) on the layer `Arms crossed`, which follows Torso. While it shows, the four arm layers have empty keyframes, and the other way round.
- **Swapping it without a pop:** let the body sink first, then show the loose arms already apart (fists about 15 px from the middle) and moving outwards. Fists that meet in the middle, even for one frame, look like pleading.
- **Angry face:** inner brow ends lowest and just above the lid, the lid line nearly straight and sloping to the nose, the big glint left visible. A tight mouth must be almost flat: with a little more curve it looks sad.
- **Fists:** her resting hands are loose, not fists. `Girl forearm ... fist` has the same joint as the resting forearm. Straight, stiff arms are the forearm turned 18 degrees outwards with the upper arm at rest.
- **A step with weight:** 3 frames up, 1 frame held, 1 frame down. The body is lowest one frame after the foot lands, the bunches go up as the body falls and lowest a frame later, the arms swing out and back.
- **Looking sideways:** pupils 3.7 px, mouth 3 px and brows 2 px the same way, and a head tilt. Move the pupils back while the lids are closed or after they open: beside a closed lid the iris sticks out.
- On a layer with a parent, `element.set_transform` takes stage coordinates, but `motion.set_key` takes the parent's.
- `timeline.insert_blank_keyframe` plus `library.place` puts a new drawing on a layer frame by frame. One layer can hold several puffs, or different things at different times.

*Added by Task 8 ("scared", the boy):*

- **Size:** `feelings/scared` is **209,568 bytes** (59 exported layers). The shiver is about 25 x keys on Torso; every part that follows Torso gets them too. Torso (-5 degrees) and Head hold their tilt from 19 to 66 or longer.
- **New symbols.** `Boy`: `Boy forearm left fist`, `Boy forearm right fist`, `Boy brow left scared`, `Boy brow right scared`, `Boy upper lids wide` (only a lash line above the eye, no skin). `Shared` > `Face`: `Pupils brown small`, `Mouth wavy 1`, `Mouth wavy 2` (the same wave the other way up: swap them for a tremble). `Shared`: `Sweat drop`.
- **Hands in front of the mouth, elbows outwards:** the head goes down between the shoulders, not only the hands up. Values that work, in the parent's coordinates: Head y -67.5, upper arms y -25.5 and rotation -4 / 4, forearms (fists) rotation -142 / 142. The sleeves then just touch the lower rim of the eyes: a Head lower than -66 covers them.
- With the mouth hidden, the nose line can look like a small smile. Keep the fists close under it and let the brows and wide eyes speak.
- Small pupils at y 5.5 may move 3.2 px sideways and still show white all round.
- Swap the pupils and lids in the first frame of a fright, or while the eyes are closed, and nobody sees the change.
- **Shiver:** x keys 2 or 3 frames apart, 2 to 3.5 px from side to side, with weaker moments. At 120 px one swing changes about 200 to 500 pixels by more than 75 levels.
- **Knees together:** Leg left x 134 and rotation 5, Leg right x 161 and rotation -7. Straight legs that meet at the top and stand apart at the shoes are enough.
- **Turning a leg can split x and y** in the export although all its keys are on the same frames, because the turn moves a shape up by a fraction of a pixel. A y key of about half a pixel on the same frames cured it.
- A screenshot taken straight after loading can be black even when the file is fine. Wait about 1.5 seconds in `browser_evaluate` first, then look for `"s":true` as well.
- Playwright saves only inside `app/release` or its `.playwright-mcp` folder in this setup; move the pictures afterwards.

*Added by Task 9 ("surprised", the girl):*

- **Size:** `feelings/surprised` is **237,152 bytes** (79 exported layers, no extra scene layers). Torso and legs only move and never turn, except the legs in the jump; Head turns at 0-15 and 79-89 and is straight in between.
- **New symbols.** `Girl`: `Girl forearm left hand on cheek`, `Girl forearm right hand on cheek`. `Shared` > `Face`: `Brow left surprised`, `Brow right surprised`, `Upper lids wide`, `Pupils green medium`, `Mouth O tall`, `Mouth O small`. The hands, brows and lids carry her skin and hair colour: for the boy, duplicate them into `Boy` and recolour.
- **Hands on the cheeks:** the older open hand continues the line of the forearm, so it lands beside the mouth and looks like shouting. The new forearm is bent at the wrist, so the fingers point up beside the eyes. Rotation: upper arms 55 / -55, forearms 143.6 / -143.6, with Head y about -84 to -86.
- **Letting go of the cheeks:** drop the upper arms first (55 to 8 in 3 frames, 74-77), so the hands leave downwards, and spread the opening of the forearms over 76-80 (135, 104, 63.5, 37.5, 24). The hand then moves at most about 30 px per frame. Opening them in one frame is a jump. With the elbows still up they pass the ears (looks like covering them), and open hands held out at the sides look like a shrug: use the loose hand from there on.
- **Round high brows** rest at y -21.5. That is as high as they go under the fringe.
- `Pupils green medium` leaves white all round without the fear that tiny pupils show. Put them in together with the wide lids and the tall mouth in one frame: the sudden change is the surprise.
- Her large pupils have little room beside them. Looking down to one side: x -2.3, y 8.3, with the upper lids at y -7.2. Further out the iris runs over the rim when the head is tilted.
- A slow move of 1 px in 10 frames does not show at 120 px. A breath needs 4-5 px in 16 frames, a sway about 2 px with a small head turn.

*Added by Task 10 ("shy", the boy):*

- **Size:** `feelings/shy` is **162,596 bytes** (45 exported layers) with Torso, Head and both legs turning. One extra layer, `Blush`. `Arms clasped` replaces the four arm layers, which are deleted in this scene.
- **Ease with a bezier, not a named sine.** The exporter writes "Sine" (and Elastic) eases frame by frame. The same curve given as `{"bezier": [0.37, 0, 0.63, 1]}` to `motion.set_ease` took this scene from 213,979 to about 154,000 bytes with nearly the same motion.
- **New symbols.** `Boy`: `Boy arms clasped`, `Boy leg right toe in`, `Boy blush` (exactly the outline of `Boy cheeks`), `Boy brow left shy`, `Boy brow right shy`, `Boy upper lids shy`, `Boy lower lids half`. `Shared` > `Face`: `Pupils brown medium`, `Mouth shy`, `Mouth shy pressed`, `Mouth shy smile`.
- `library.duplicate` keeps the folder of the original: move a boy's copy of a girl's part to `Boy` afterwards.
- **Shoulders up:** move `Arms clasped` up 5 px on Torso and Head down 3.5 px. The sleeves then cover the chin a little.
- **Swaying with planted feet:** move each leg by x and turn it so that the shoe stays (0.8 degrees for each px). Torso goes about 1 px further than the legs, with a held lean of 3 degrees each way. Give the legs y keys of 0.5 to 1 px on the same frames, or the export splits x and y; if one shape still splits, make those y steps a little larger.
- **A look away and a peek:** `Pupils brown medium` leaves room for white on one side. Away is x 3.2, y 10 with the lids at y -7.5; looking at us is x -1.6, y 5.5 with the lids at y -11.5. At x -3 he looks past us to the other side.
- Half lids, a side look and a crooked smile together soon look sly. A smile that rises on one side, or ends in a tick, is a smirk. Draw it small and nearly symmetrical and let the head tilt make it crooked; raise the inner brow ends. Raised lower lids only help while he looks at us.
- Put raised lower lids in and out behind a 2-frame blink, on the layer for the frames between the blinks only: their crease ends show beside a closed lid, and lower than about y 20 they cut into the blush.

*Added by Task 11 ("cry", the girl, sitting):*

- **Size:** `actions/cry` is **256,883 bytes** (71 exported layers) with Head and all four arm layers turning. Three extra layers: `Skirt`, `Tears left`, `Tears right`. `Pupils` and `Lower lids` are deleted in this scene, because her eyes never open.
- **Enlarging a child:** set the parents first, then give `Torso` alone a constant scale (`element.set_transform` with `sx` and `sy`, no scale keys). Everything that follows Torso grows with it, joints and outlines included. Do not scale the children again, and keep their key values as they are: they stay in the parent's units. Layers without a parent (legs, `Skirt`, drops) get the same scale one by one, and their own x and y.
  - **Cost: none.** With 1.2 the trial file was 51,483 bytes with a y movement on Torso, and turning Head and one forearm added about 21,000, or 1 KB a shape. No split x and y, no gaps at the joints.
  - A point of a part is on the stage at Torso x + scale * x, Torso y + scale * y. Her head is 100 units high with its middle about 80 above Torso, so 1.2 gives 120 px.
  - Outlines grow too: 3 px becomes 3.6. At 1.9 (a head of 190 px) they are 5.7, which looks heavy: see Task 12 for the thinner copies.
- **New symbols.** `Girl`: `Girl torso sitting` (ends at the belt), `Girl skirt sitting`, `Girl leg sitting` (used for both legs, turned 15 degrees each way), `Girl head eyes shut` (no eye whites, so the lids need no skin patch), `Girl head wailing` (nose and cheeks higher, jaw lower: this is the head thrown back). `Shared` > `Face`: `Brow left crying`, `Brow right crying`, `Mouth sob 1`, `Mouth sob 2`, `Mouth wail 1`, `Mouth wail 2`, `Eyes squeezed shut with tears`, `Eyes shut behind fists` (short lashes: only for use behind fists). `Shared`: `Tear big`. The brows and the lines around the eyes carry her colours.
- **Sitting, seen from the front:** the skirt lies wide and flat, its hem arches over each leg, and the shoe soles face us. The skirt is a still layer of its own under Torso, so the body can shake while she stays planted. A skirt that only flares looks like jumping.
- **Fists at the eyes:** upper arms 102 / -102, forearms 110 / -110, Head y -80. The elbows are then high and outside, and mouth and chin stay free. Rub with forearm turns of 8 to 11 degrees, the two sides out of step.
- **On the way down and up again keep the elbow bent** (drop the upper arm first, then open the forearm). Turning both evenly passes through a stiff T.
- **A wail is not a yawn:** round mouth, sleepy U-shaped eyes and raised fists look like stretching. A wide mouth with the lower corners pulled down, slanting pinched lids, tears pooled along the lids and fists down beside her do not.
- **Tears** start under the eye, not at its outer corner: beside the temple they look like sweat. With the layer just under the forearms they come out from behind the fists by themselves.
- **The loop:** a drop may cross from 89 to 0 if both frames have the same position. Let it do so in its slow part, so nobody sees the one frame of rest.
- **"draw-order changes (one fixed order is used)" in the export result is a real fault**, although `anicraft_render` looks right: lids and tears were drawn over the fists. Two symbols swapped on one layer had the same shapes in a different order. Give shared shapes the same order in both (`arrange.send_to_back`, `arrange.bring_to_front`) and export until the note is gone.
- `file.export_lottie` does not create a folder.

*Added by Task 12 ("smile", the boy, close view):*

- **Size:** `actions/smile` is **208,707 bytes** (54 exported layers, after Task 15) with Head turning in six steps. Four extra layers: `Cheeks`, `Neck`, `Sleeve rim left`, `Sleeve rim right`; the legs are deleted in this scene.
- **Close view, a closed bust (Task 15):** Torso scale 1.68 at x 150, y 262 at rest. The head is then about 179 px without the pale rim, hair starts at y 20 and the bust ends at y 275. Torso may go from y 258 (hair at y 16) to y 263.3 (bust at y 276). The first version (scale 1.9) ran off the bottom of the canvas, which was wrong. At this scale a 3 px outline becomes about 5 and looks heavy beside the other scenes, so this scene uses copies with thinner lines (2.2, on screen about 3.7). Most of their names end in `close`. Use them only at about this scale.
- **The bust:** `Boy bust close` closes in a shallow curve below the star, with a pale rim under it. The sleeves are closed shapes with nothing in them. Their pale rims are layers of their own at the very back that follow the upper arms: inside the sleeve symbols they would draw a pale line across the shirt. The neck is a layer behind the head, so that the bust can lie in front of the arms.
- **New symbols.** `Boy`: `Boy head close` (no cheeks inside: they are on the `Cheeks` layer so they can rise), `Boy hair back close`, `Boy bust close`, `Boy neck close`, `Boy sleeve left close`, `Boy sleeve right close`, `Boy sleeve left rim`, `Boy sleeve right rim`, `Boy brow left close`, `Boy brow right close`, `Boy upper lids close`, `Boy upper lids closed close`, `Boy lower lids smiling close`, `Boy hand pointing`, `Boy arm left pointing`, `Boy arm right pointing` (the left one mirrored). `Shared` > `Face`: `Eye whites close`, `Pupils brown close` (a light arc in the iris), and `Mouth close 1 straight` to `Mouth close 8 broad smile`.
- **A smile that grows:** eight mouths, each held 3 or 4 frames on the way up and 2 or 3 on the way down, with the same corners rising each time. Cheeks go up 3, brows 2.5, lower lids from y 22 to 18.3. Put the lid crease and the small lines beside the mouth in only once teeth show: with a closed mouth they look like wrinkles.
- **Teeth:** one white band that follows the upper lip, with a thin dark gap under it. No lines between teeth.
- **Mouth lines on his skin:** `#8a3a2a` differs from his skin by less than 75 levels and hardly shows at 120 px. `#6a241d` does.
- **Hands that come from behind the bust (Task 15):** each pointing arm is one drawing from the sleeve over the elbow to the fingertip, on the layers `Forearm left` and `Forearm right`, which follow Torso here and not the upper arms. At rest it lies flat behind the shirt (rotation -88 / 88, elbow on the far side). To point, it moves outwards and turns upright on the same frames, so the hand comes out over the shoulder and never crosses the mouth. Layer order: sleeves, Torso, arms, face, Head, Hair back, Neck, sleeve rims.
- The layer order here is Upper lids, Mouth, Cheeks, Lower lids: the cheeks cover the lower edge of the lid skin, and the mouth lies over the cheeks.
- `timeline.clear_keyframe` on the first frame of a span joins it to the span before it. That is the way to move a swap to another frame: `motion.split` at the new one, then clear the old one.

*Added by Task 12b (the polish pass):*

- **Sizes now:** `sad` 109,201, `angry` 235,755, `scared` 210,990, `surprised` 230,561, `cry` 254,615, `smile` 197,253 bytes (208,707 after Task 15). The sizes in the sections above are from before this pass.
- **Taking fists away from the mouth:** lift the elbows outwards (upper arms 42 / -42) and fold the forearms a little further (-162 / 162) first. The fists then part instead of meeting. Hold the elbows out (39) until the fists are below the chest, then lower everything. Keep the frightened eyes until the fists are apart, and blink after that.
- **Folding the arms:** bring one fist in higher than the other (forearms -110 and 138, upper arms 36 / -36). Two fists at one height look like pleading, two fists at the belt like a tummy ache.
- **Pooled tears** need a strip of skin between the lash line and the water, and no white glint. Without them they look like half-open blue eyes.
- **Falling drops** fade over their last 3 falling frames, and are gone before they reach a forearm.
- **Head lower in `angry`:** the sleeves limit it. `Mouth clenched teeth` sits 2.25 higher on the face there, so Head can rest at y -76.5 (lowest -76) with the mouth clear of the sleeves.
- `file.save_as` to another path makes that file the open document. To go back, `file.save_as` to `children.anicraft` again.

**Size ladder.** Use it only when a file is over 300,000 bytes. One rung at a time, exporting and measuring after each, and look again (P4) after each.
1. Remove the parent from any layer that does not need to move in this scene, and remove keys that change nothing.
2. Join layers that move as one in this scene: both brows into one symbol, or forearm and upper arm into one bent arm symbol.
3. Replace lid and brow movement with two or three swapped symbols on keyframes.
4. Merge Hair back into Head, and drop the scene's extra layers down to one.
5. Simplify the drawing: fewer points in hair and clothes, no inner shading.

If all five are not enough, stop and report the measured sizes. Do not raise the limit, thin the JSON by hand, or go on to the next scene.
