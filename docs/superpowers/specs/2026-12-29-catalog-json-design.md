# One catalog file: design and plan

Approved by the owner on 2026-12-29.

**Why:** a person can open one file and see everything the app consists of; the app fills itself from it.

## Design

`app/src/main/assets/catalog.json` lists the categories in menu order. Each has `id`, `color`,
`icon`, `names` per language and `items`; `sortByName: true` (things) shows its items A to Z.
Each item has `id`, `animation`, optional `sound`, `color` and `texts` per language
(`name`, `description`, `noise`; an empty noise means nothing follows the words). One line per language.

- A new item or category needs only this file and its animation, no Kotlin.
- The app reads the file once at start (`data/Catalog.kt`, Android's own `org.json`).
- `checkCatalog` runs before every build and lists every mistake with the item's name.
- Sounds are plain assets in `assets/sounds/<category>/`, named by path in the catalog.
- Unchanged: all wording, colours, order and saved settings (`catalog_size_<category id>`).
- Not in the file: settings labels and messages (`UiText`), the list of languages (`Language`).

## Approaches considered

1. One file, read at start: **chosen**, the single overview is the point.
2. One file per category: shorter files, no single overview.
3. Kotlin generated from the file at build time: slightly faster start, more machinery.

## Plan

1. Record every item as the old code gives it; write `catalog.json` from the Kotlin lists.
2. `Category` and `Critter` become plain data; `parseCatalog(json)` / `loadCatalog(context)`
   replace `CritterCatalog` and `CritterTexts`; screens, settings, voice and player take their data from them.
3. `checkCatalog` in `app/build.gradle.kts`; prove it with broken copies of the file.
4. `tools/wire_sounds.py`, `taskfile.yaml` and the README follow.
5. Compare all items before and after; unit tests; release build; emulator: menu, one item per
   category, a recording, saved settings after an update, start time before and after.

## Review focus

- A typing mistake in the file: the build stops and names the item, never a crash on the watch.
- Saved item counts and language survive the update.
- The same id in two categories (`comb`) stays two items.
- `.oga` recordings must be stored uncompressed, or they cannot be opened.
- Accents and `¡` survive.
