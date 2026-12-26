# Categories, full build

Follows `docs/superpowers/specs/2026-12-25-categories-design.md` (the authority where this file is silent).
On 2026-12-26 the owner told us to proceed past the pilot, and asked for: 30 more animals, a better menu with a
small icon or animation per button, and no hint text on the play screen (only the animation and the name).
All new art is made with the AniCraft MCP. The coordinator delegates everything.

## Lanes

AniCraft holds one open document for all agents, so the art lane runs one agent at a time. Code and wording run beside it.

| Lane | Task | Model |
| --- | --- | --- |
| App | A1 menu, hint removal, Settings guard, bezel step, build step for new animals | Opus |
| Words | W1 names, sentences, noises and colours of all 318 new items, English and Spanish | Sonnet |
| Art | M1 five menu icons | Opus |
| Art | N1-N6 30 animals, 5 at a time | Opus for N1, then Sonnet if N1's recipe holds |
| Art | F1-F6 30 feelings, 5 at a time | Opus |
| Art | C1-C12 58 actions, 5 at a time | Opus |
| Art | T1-T20 200 things, 10 at a time | Sonnet, Opus for T1 |
| Review | after every batch, by a fresh agent | Opus for children, Sonnet for the rest |

T1 comes straight after N1, so that Things shows in the menu early.

## The 30 animals, in catalog order after `okapi`

chick, unicorn, crow, worm, wild_boar, stork, dragonfly, clownfish, pufferfish, hermit_crab, armadillo, anteater,
axolotl, orangutan, capybara, lynx, manatee, pangolin, tapir, chipmunk, ferret, wombat, tasmanian_devil, gecko,
cricket, praying_mantis, eel, clam, roadrunner, sea_urchin

Each must be told apart from its neighbours already in the app: crow/vulture, stork/flamingo, wild_boar/pig,
unicorn/horse, chipmunk/squirrel, ferret/otter, cricket/locust, capybara/beaver, lynx/cat, orangutan/monkey.

## Menu icons (contract between A1 and M1)

`app/src/main/assets/animations/menu/{animals,feelings,things,actions,settings}.json`, drawn in
`tools/anicraft/shared/menu.anicraft`, scenes `menu/<name>`. 300 x 300, 30 fps, 90 frames, transparent, at most
40,000 bytes each, readable at 32 dp on a coloured button.
