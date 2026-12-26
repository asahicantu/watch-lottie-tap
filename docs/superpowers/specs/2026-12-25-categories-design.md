# Categories: Animals, Feelings, Things, Actions

Status: approved by the owner on 2026-12-25. Items marked **(call)** were decided by Claude, not by the owner.

## Intent

Tap a Critter is a Wear OS toy for a young child: tap an animation, hear it named and described. Today it
only has animals. The owner wants four categories to choose from, each with its own set of animations and the
same behaviour the app has now. They also want new art they can open and edit by hand in AniCraft, because
art that exists only as code has become hard to maintain and improve.

## Goals

- Choose between Animals, Feelings, Things and Actions.
- Every category plays as animals do today: tap speaks, double tap deals the next, bezel steps, settings apply.
- Feelings: full-body animated children, both a girl and a boy, with the most care going into the face.
- Things: 200 everyday objects, A to Z.
- Actions: what a person can do.
- Every new word in English and Spanish.
- The AniCraft document is the original for all new art. The app's Lottie file is only ever an export of it.

## Non-goals

- Redrawing the 120 animals or changing how they are generated.
- New sound recordings, new languages, quizzes, scores, or showing letters on screen.
- Renaming the app. The titles stay "Tap a Critter" and "Toca un Animal" **(call)**. The Spanish one says
  "animal", which no longer covers every category, so the owner may want to change it.

## Anti-goals

- New drawing scripts (Python or otherwise). New art is made with AniCraft MCP commands only.
- Two words that look alike. "Sad" and "cry", or "happy" and "smile", must be told apart with the sound off.
- Fixing an app file by editing exported JSON: the next export would lose the fix.
- Animations that stutter on a watch.

## Constraints found in the project

- Play, shuffle and voice do not depend on items being animals. `CritterCatalog`, `CritterTexts`,
  `SettingsRepository.catalogSize`, `MenuScreen`, `SettingsScreen`, `PlayViewModel` and `CritterApp` do.
- `CritterVoice.say` and `replay` always queue a pause and the noise when there is no recording.
- App canvas: 300 x 300, 30 fps, 90 frames, looping, transparent background, shown on black. A dark outline
  or dark hair disappears on black, so it needs a pale contour.
- AniCraft 0.3.0 exports Lottie directly. Tested: scenes in one document share library symbols, and
  exporting a frame range gives one scene on its own.
- Motion nested inside other motion is exported frame by frame. The existing fox, duck and bear came out at
  534-637 kB each, against 49-63 kB in the app. A simple un-nested tween came out at 1.5 kB. Layers parented
  to a moving layer are also written frame by frame, but only their transforms: 5.9 kB for a 3-layer,
  25-frame sample.
- No command was found for linking a library symbol between documents.
- The AniCraft MCP server can write only inside this repository.

## Approaches

1. **Shared documents, one scene per word (chosen by the owner).** Improve a master part once and every scene
   using it changes. Costs: bigger documents, and a word is found by scene name.
2. **One document per word, from a template.** Easy to find and edit alone, as with the animals today. But
   later template improvements never reach existing files, so fixing a face means editing about 100 files.

## Art

**Documents (call on names).** Under `tools/anicraft/shared/`:

- `children.anicraft`: the girl, the boy, every feeling and every action.
- About ten things documents, grouped by kind so parts such as wheels, handles and screens are shared:
  kitchen, food, furniture, home, clothes, school, tools, vehicles, places, play. The builder assigns words.

Scenes are named by item id, such as `feelings/happy`. Library folders and layers get plain names, such as
"Girl / Face / Mouth open", so a person can find their way around.

**The children (call on looks).** Girl and boy, about five years old, same proportions and same rig, different
hair, clothes and skin tone. Large head, about 40% of the height, so the face reads at watch size. Face parts
are separate: brows, upper and lower lids, eyes and pupils, cheeks, mouth, plus tears, sweat and blush.
Each feeling uses the brows, eyes, mouth **and** posture, and moves through a small story rather than holding a
pose: "surprised" notices, jumps, then stares.

**Girl or boy.** Each feeling and each action has one child, split evenly and alternating down the list
**(call)**. This also keeps Spanish correct: a girl is "Cansada", a boy is "Cansado".

**Similar words.** Feelings show the child alone, felt from the inside. Actions show the deed, larger and
usually with a prop or another angle. "Sad" is slumped, looking down, lip trembling, with no tears. "Cry" is
sitting with fists at the eyes and tears streaming.

**Things.** One object, large and centred, with a small motion that explains it: the car's wheels turn, the
scissors snip, the lamp switches on. No faces on objects **(call)**, so they stay distinct from feelings.

**Motion.** Avoid motion inside moving symbols. Start and end each loop on the same pose. The pilot decides
between parented layers and bones for the child.

**Export.** Done with the AniCraft export command, one scene at a time, to
`app/src/main/assets/animations/<item id>.json`. Animal files stay where they are.
The build then puts one key, each shape's `ty`, first in the new files, because the watch player skips
everything before it and would draw nothing. It also marks a last keyframe that follows a hold as a hold (`"h": 1`),
because the player would otherwise drop it. Nothing else changes, and nobody has to remember the step.

## App

**Menu.** The four categories replace the single Play button **(call)**, so playing is still one tap away:

        (cat)
    Tap a Critter
    [  Animals  ]
    [  Feelings ]
    [  Things   ]
    [  Actions  ]
    [  Settings ]

**Items.** New items reuse `Critter`. Their id includes the category, such as `things/car`, which gives unique
ids and the asset path with no new lookup. Animal ids do not change, because the sound tool depends on them.

**Speech.** Unchanged, except that an item's noise may be empty. Then neither the pause nor the noise is
queued: the description (or name) is spoken, then silence. Items with an obvious sound get a spoken one, such
as "Vroom!" for the car **(call)**. Animals must still all have a noise.

**Settings.** Volume, order, voice detail and language stay shared by all categories. "Number of items"
becomes one row per category **(call)**, starting at everything. The number saved today carries over to
Animals. The minimum is 10, or the category's size if it has fewer, as it will during the pilot.

**Which items a smaller number keeps.** As now, the first ones in the catalog, so each catalog is ordered most
familiar first. Things starts with: ball, car, chair, table, spoon, cup, bed, book, shoe, door, house, apple,
banana, bread, milk, hat, key, phone, clock, lamp, bus, train, airplane, bicycle, computer, toothbrush, soap,
umbrella, pencil, scissors. The rest follow with letters mixed.

**A to Z.** In Sequential order, Things runs alphabetically by the name in the chosen language, ignoring
accents, and the bezel follows the same order **(call)**. Other categories keep catalog order.

## Words

### Feelings (36)

Alternating girl, boy. Body states such as hungry and cold are included because children say "I feel cold"
**(call)**.

FEELINGS: happy, sad, angry, scared, surprised, excited, proud, shy, embarrassed, jealous, bored, tired, lonely, loved, calm, worried, nervous, confused, curious, disgusted, frustrated, grumpy, disappointed, guilty, grateful, hopeful, brave, silly, playful, relieved, hurt, sick, hungry, thirsty, cold, hot

### Actions (60)

Alternating girl, boy.

ACTIONS: run, walk, jump, sit, stand, lie down, sleep, wake up, eat, drink, cry, smile, laugh, talk, sing, dance, clap, wave, hug, kiss, climb, crawl, swim, ride, throw, catch, kick, push, pull, carry, cut, draw, paint, write, read, build, cook, stir, pour, wash, brush teeth, comb, bathe, get dressed, sweep, dig, plant, water, open, close, point, listen, look, whisper, shout, sneeze, yawn, stretch, spin, fall

### Things (200)

A: airplane, ambulance, apple, apron
B: backpack, ball, balloon, banana, basket, bathtub, battery, bed, bell, belt, bench, bicycle, blanket, blocks, boat, book, boot, bottle, bowl, box, bread, bridge, broom, brush, bucket, building, bulldozer, bus, button
C: cake, calculator, calendar, camera, candle, car, carrot, castle, chair, cheese, clock, coat, coin, comb, computer, cookie, couch, crane, crayon, cup, curtain
D: desk, dice, dishwasher, doll, door, dress, drill, drum
E: egg, elevator, envelope, eraser
F: fan, faucet, fence, fire truck, flag, flashlight, flower, fork, fountain, fridge, frying pan
G: garbage truck, gift, glass, glasses, globe, glove, glue, guitar
H: hairdryer, hammer, hammock, hat, headphones, helicopter, helmet, hose, house
I: ice cream, iron
J: jacket, jigsaw puzzle, juice
K: kettle, key, keyboard, kite, knife
L: ladder, lamp, leaf, lemon, light bulb, lighthouse, lock
M: magnet, magnifying glass, map, microphone, microwave, milk, mirror, mop, motorcycle
N: napkin, necklace, newspaper, notebook
O: orange, oven
P: paintbrush, pants, pen, pencil, phone, piano, picture, pillow, pizza, plate, pot, printer, purse
Q: quilt
R: radio, ring, robot, rocket, rope, ruler
S: sandwich, saw, scarf, scissors, screwdriver, shirt, shoe, shovel, shower, sink, skateboard, skirt, slide, soap, sock, spoon, stairs, stroller, suitcase, swing
T: table, taxi, teapot, teddy bear, telescope, television, tent, toaster, toilet, tooth, toothbrush, towel, tractor, traffic light, train, trash can, truck
U: umbrella
V: vacuum cleaner, vase, violin
W: wagon, wallet, washing machine, watch, watering can, wheel, whistle, window
X: x-ray, xylophone
Y: yarn, yo-yo
Z: zipper

Some words share a family (coat and jacket; boot and shoe). Each needs its own silhouette and colour.

## Order of work

1. **Pilot.** The app changes, the girl and boy, six feelings (happy, sad, angry, scared, surprised, shy) and
   the actions cry and smile. Things is hidden until it has items.
   The owner looks at it on a real watch. **Nothing else is drawn until they approve the faces.**
2. The remaining feelings, then the remaining actions, in batches the owner can look at.
3. Things, one document at a time.

An item joins the catalog only once its animation exists, so the app can be built and used at every step.

**Pilot limits (call).** Each exported child file is at most 300,000 bytes, and it plays without visible stutter on
the owner's watch. Rig, animate, export and measure one child first, before drawing the other pilot scenes.
If it fails, simplify the rig. The limit was first 150 kB, a guess. Measured on the virtual watch, file size
drives how long an animation takes to load, not how smoothly it plays. The new limit is provisional until the
owner tries a real watch.

## Checks

- Tests: an empty noise queues only the description or name; every item in every category has both languages
  and an animation file that exists; names are unique within a category; animals still need a noise; the saved
  number carries over to Animals; a category smaller than 10 works; Things sorts A to Z in both languages.
- Every scene is rendered at several frames on black and looked at before export, and again from the exported
  file.
- The README covers the categories and how to edit and export a scene.

## Left to the builder

Rig construction, colours, timing, exact sentences, spoken sounds, accent colours, and how words are divided
between the things documents.
