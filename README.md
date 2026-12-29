# Tap a Critter — a Lottie toy for Wear OS

A standalone Wear OS app for Samsung Galaxy Watch. It plays a Lottie animation
in the middle of the screen and speaks it aloud: first a sentence about it, then
its noise. **453 items**: 150 animals, 36 feelings, 200 things, 60 actions
and 7 of Pebble the penguin, in
**English**, **Spanish** or **Norwegian**.

## Screens

| Screen | What it does |
| --- | --- |
| **Menu** | One button with a moving picture per category, and Settings. Swipe right anywhere to come back here. |
| **Play** | The toy itself. |
| **Settings** | Volume (0–100% in 10% steps), how many items each category plays, their order, how much the voice says, and language. All persist. |

## Gestures on the play screen

| Gesture | What happens |
| --- | --- |
| **Single tap** | Speaks the description ("A fox. It is clever and very quick.") then the noise ("Yip! Yip!") |
| **Double tap** | Deals the next critter from a shuffled round and introduces it |
| **Rotating bezel / crown** | Steps through the catalog in order |

Every touch also presses the critter in and springs it back, throws a ring of
stars outwards, and buzzes — a single firm click for a tap, a double pulse when
a new critter arrives. Without that, the only feedback is a sound, which a small
child may not connect to their own finger.

A single tap waits out the system double-tap timeout (~300 ms) before it fires;
that is what makes the two gestures distinguishable and is normal for any
double-tap UI. It is also the main reason this is a toy for a child who can
already tap deliberately — reliable double-tapping is usually a 4-to-5-year-old
skill, not a 2-year-old one.

### How the next critter is picked

Not by rolling a die. Uniform random feels wrong in practice — a child meets the
cat three times in a dozen taps and never meets the giraffe. [`CritterShuffler`]
deals from a shuffled deck instead: **a round is every critter exactly once**,
and only when the round runs out is a new one shuffled. The card that opens a
new round is swapped if it would repeat the one that closed the last, so a
double tap never appears to do nothing. Browsing with the bezel marks that
critter as dealt too, so the round stays honest.

[`CritterShuffler`]: app/src/main/java/com/example/crittertap/data/CritterShuffler.kt

## The items

[`catalog.json`](app/src/main/assets/catalog.json) is the whole app in one file:
every category and item, with its animation, recording, colour and words in all
three languages. The app reads it when it starts. The original thirty animals are
still the first ones in the list.

---

## Requirements

* JDK 17+ (built against the Microsoft OpenJDK 21 on this machine)
* Android SDK with **platform 36** installed (`compileSdk = 36`)
* A Galaxy Watch 4 or newer (`minSdk = 30`, Wear OS 3+), or the
  `Wear_OS_Large_Round` emulator

`local.properties` holds the path of your Android SDK. It is not in git.

## Build

Every command below is also a task in `taskfile.yaml`: run `task` to list them,
or `task deploy` to build, install and open the app ([Task](https://taskfile.dev)).

```bash
./gradlew :app:assembleDebug
```

The debug APK lands in `app/build/outputs/apk/debug/app-debug.apk`. It is ~37 MB
because debug builds skip R8; the minified release APK is about **7.6 MB**:

```bash
./gradlew :app:assembleRelease
```

The release build is signed with the debug key. Choose your own key in
`app/build.gradle.kts` before you distribute it.

```bash
./gradlew :app:testDebugUnitTest
```

The gesture tests need a running watch emulator or a connected watch:

```bash
./gradlew :app:connectedDebugAndroidTest
```

## Run on the emulator

```bash
"$ANDROID_HOME/emulator/emulator" -avd Wear_OS_Large_Round
```

```bash
./gradlew :app:installDebug
```

Note: the Wear OS emulator image has **no text-to-speech engine installed**, so
the app runs silently there and shows a small `no voice engine` or `no speaker/headset` note at the top
of the play screen. That note does not appear on a real Galaxy Watch, which
ships with Samsung/Google TTS.

## Install on the Galaxy Watch

1. On the watch: **Settings → About watch → Software → Build number**, tap it 7
   times to unlock developer options.
2. **Settings → Developer options → ADB debugging → on**, then
   **Wireless debugging → on**.
3. Wear OS 4/5 (Galaxy Watch 5 and newer) uses pairing codes — tap
   **Pair new device** on the watch and run:

   ```bash
   adb pair <watch-ip>:<pairing-port>
   ```

   Wear OS 3 (Galaxy Watch 4) skips this step.
4. Connect and install:

   ```bash
   adb connect <watch-ip>:<debug-port>
   ```

   ```bash
   adb -s <watch-ip>:<debug-port> install -r app/build/outputs/apk/debug/app-debug.apk
   ```

IP and ports are shown on the watch's Wireless debugging screen. Keep the watch
on its charger and on the same Wi-Fi as the PC.

---

## Adding a critter

This is for an animal. For the other categories read *Categories and the
children* too.

1. Drop `<id>.json` into `app/src/main/assets/animations/animals/` (or add
   `tools/critters/<id>.py` defining a function of the same name, and
   regenerate — see *Where the animations come from*).
2. Add a block to the `items` of `animals` in `app/src/main/assets/catalog.json`:

   ```json
   {
     "id": "otter",
     "animation": "animations/animals/otter.json",
     "color": "#795548",
     "texts": {
       "english": { "name": "Otter", "description": "An otter. It floats on its back.", "noise": "Chirp! Chirp!" },
       "spanish": { "name": "…", "description": "…", "noise": "…" },
       "norwegian": { "name": "…", "description": "…", "noise": "…" }
     }
   }
   ```

No Kotlin changes. Every build runs `checkCatalog` first, which stops and lists
each mistake with the item's name: a missing text or file, an id used twice, a
misspelt field, a stray comma. The unit tests also fail if a description is a copy
of the English one, or if two items in a category share a name.

## Categories and the children

The menu shows the categories in the order of `catalog.json`. Each has its own
number of items in Settings. To add one, add a block with these fields:

| Field | Meaning |
|---|---|
| `id` | small letters; do not change it later, the saved settings use it |
| `color` | the menu button |
| `icon` | the picture on the button |
| `names` | the name in each language |
| `sortByName` | optional, `true` plays the items A to Z in the chosen language (Things) |
| `smoothMotion` | optional, `true` also draws between whole frames (Animals); art with parts that jump, like the children, comes apart there |
| `items` | its items; the animations go in `animations/<category id>/` |

An empty `noise` means nothing is said after the words.

The feelings and actions are two children, a girl and a boy, drawn in
AniCraft:

* **Edit a word:** open `tools/anicraft/shared/children.anicraft` and pick the
  scene named after its id.
* **Change a child:** edit its symbols in the Library folders `Girl`, `Boy` or
  `Shared` > `Face`. One symbol is often not enough: some scenes use their own
  copies (the boy's smile parts, many with `close` in the name, and the girl's
  sitting, crying and wailing ones) or their own brows, lids, mouths, arms,
  forearms and legs, so change those too. Then export every word that shows
  that child again.
* **New scenes** are copied from the `rig/…` scenes, which hold the resting
  poses. Duplicating drops the layer parents: set them again as in `rig/…`,
  and keep new scenes last.
* **Export a word:** export Lottie over that scene's frames only (`from` = the
  frames of all scenes before it, `to` = `from` + 89), with a transparent
  background, to the word's file above. The next build runs `fixLottieOrder` by
  itself, which the watch needs to draw the file.
* **Never edit the JSON by hand:** the next export would lose the change.

The things are in `tools/anicraft/shared/things_*.anicraft`, the thirty newest
animals in `animals.anicraft` and the menu pictures in `menu.anicraft`, one
scene per picture. They are exported in the same way; menu pictures go to
`animations/menu/`.

Pebble comes from a project of its own (`pebble.anicraft`, 600 x 600, 48 fps). Its
exports were converted for this app: 300 x 300, 30 fps at the same speed, enlarged
to fill the picture, and with a cream edge, or the dark blue is lost on the black
screen.

Limits: 300 x 300, 30 fps, 90 frames (Pebble's loops are shorter), at most 300 kB (things 100 kB), and no motion inside a
moving symbol. The rig is parented layers (not bones). The children stand at
normal size; a constant scale on `Torso` enlarges them (cry 1.2, smile 1.9).

## Adding a language

1. Add a case to `Language` with its BCP-47 tag.
2. Add a `UiStrings` block to `UiText` — all on-screen phrases.
3. Add its section, the name of the case in small letters, to every `names` and
   `texts` in `catalog.json`, and to `languages` in `checkCatalog`
   (`app/build.gradle.kts`).

The wording lives in these two places rather than `strings.xml` on purpose: the language
is chosen **inside the app**, not by the watch's system locale, and the critter
names have to switch with it.

Whether the watch actually *speaks* a new language depends on its TTS engine
having that voice. If it does not, the settings screen says so instead of
silently reading Spanish with an English voice.

## Where the animations come from

The feelings, actions, things, menu pictures and the thirty newest animals are
drawn in AniCraft (see *Categories and the children*). The other 120 animals are
**generated**. Nothing is downloaded, so there are no third-party licence strings
attached:

```bash
python tools/gen_critters.py
```

```
tools/lottie_kit.py       Bodymovin JSON primitives — ellipses, rects, bezier
                          paths, fills, strokes, animated transforms
tools/lottie_bounds.py    measures the built geometry so each critter can be
                          scaled and centred to a common size
tools/critter_parts.py    shared features — the idle bob, blinking eyes,
                          wiggling ears, slit pupils, teeth, tufts
tools/critters/<name>.py  one file per animal, named after it: gorilla.py
                          defines gorilla(). Adding a file is all it takes
                          to add an animal — nothing registers it anywhere
tools/gen_critters.py     the runner
tools/live_preview.py     the edit loop: rebuilds the animal you are editing
                          and pushes it to the browser as you save it
tools/gen_anicraft.py     builds tools/anicraft/<name>.anicraft, an editable
                          AniCraft document per animal. Files that exist are
                          kept; naming one with --force discards its edits
tools/anicraft_kit.py     bodies, faces and actions the AniCraft redraws share
tools/anicraft_art_*.py   the redraws, one function per animal. A redraw wins over
                          critters/<name>.py, in the app and in AniCraft.
                          Edits made in AniCraft itself do not reach the app
```

While working on an animal, run the live preview instead of regenerating by
hand:

```bash
python tools/live_preview.py          # opens on the animal you edited last
```

It watches `tools/critters/*.py`, rebuilds in ~30 ms on save, switches the page
to whichever animal you are editing, and shows the traceback in the page
instead of dying if the file does not compile.

Each generated animal is 300×300, 30 fps, 3 s, with no image assets, no
expressions and no fonts — the subset that renders fastest on a watch.

`critter()` measures the finished geometry with `tools/lottie_bounds.py` and
applies one corrective scale-and-offset, so every generated critter ends up exactly 272
units across its longer axis and centred on the canvas. Without it, hand-placed
features drift outside the canvas and get clipped — the rabbit's ears used to
overflow the top by 70 units — and an elephant would arrive on screen nearly
twice the size of a parrot.

To preview them in a browser while iterating:

```bash
python -m http.server 8099
```

then open `http://127.0.0.1:8099/tools/preview/index.html`.

**Using files from lottiefiles.com instead** works the same way: download the
`.json`, drop it in `assets/animations/animals/`, add its block to the catalog. Prefer
shape-only animations — image assets, masks and mattes are heavier on a watch —
and check each file's licence before shipping it.

## Sound

`CritterVoice` speaks in two parts: the description, a 280 ms silence, then the
noise. 22 animals and all of Pebble have a recording in
`app/src/main/assets/sounds/`, which plays in
place of the spoken noise. Everything else is spoken, so the words always match
the catalog and the chosen language.

It talks to a `SpeechEngine` interface rather than to `TextToSpeech` directly.
That split exists because **the Wear emulator ships no text-to-speech engine at
all**, so the order of the two parts, the volume, the language switch and the
recording hand-off cannot be confirmed by listening — `CritterVoiceTest` drives
a fake engine and asserts them instead.

To use a real recording for another item, put it in
`app/src/main/assets/sounds/<category id>/` and name it in the item's block in
`catalog.json`:

```json
"sound": "sounds/animals/cat.ogg",
```

Pebble's effects are not recordings: `python tools/gen_pebble_sounds.py` builds them
with numpy and saves them with ffmpeg. Edit a function there and run it to change one.

The description is still spoken first; the recording starts when it finishes,
in place of the spoken noise. Volume from the settings screen applies to both.

## Layout

```
app/src/main/
  assets/catalog.json                every category and item, with all of its words
  assets/animations/                 one folder per category, plus menu
  assets/sounds/                     the recordings, one folder per category
  java/com/example/crittertap/
    MainActivity.kt                  keeps the screen awake, sets the content
    ui/CritterApp.kt                 the three destinations and swipe-back
    ui/MenuScreen.kt                 one button per category, with its picture / settings
    ui/PlayScreen.kt                 tap, double tap, rotary, and the animation
    ui/SettingsScreen.kt             volume, item counts, order, voice detail, language
    ui/PlayViewModel.kt              which item is shown, and what comes next
    ui/FittedText.kt                 one line of text that shrinks to fit
    ui/theme/Theme.kt                black-background Wear Material 3 theme
    data/Catalog.kt                  reads catalog.json
    data/Category.kt                 one menu button and the items it plays
    data/Critter.kt                  one item: animation, colour, words, optional recording
    data/CritterShuffler.kt          the shuffled deck that deals them
    data/Language.kt                 English, Spanish, Norwegian
    data/UiText.kt                   settings and messages, per language
    settings/SettingsRepository.kt   all of the settings, in shared preferences
    audio/CritterVoice.kt            what to say and in what order (no android.*)
    audio/SpeechEngine.kt            the engine + player interfaces it talks to
    audio/AndroidSpeechEngine.kt     TextToSpeech and MediaPlayer behind them
    ui/CritterHaptics.kt             the two buzzes
    ui/SparkleBurst.kt               the stars thrown on each touch
app/src/test/…                       catalog, translations, speech sequencing
app/src/androidTest/…                what the two gestures mean
```
