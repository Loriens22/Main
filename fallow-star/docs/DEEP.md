# THE DEEP WORLDS — design

Three places under three worlds, one engine (`src/deep/`). Own names, own landmarks, own ideas; nothing is copied from other games or films.

| world | place | lore | you travel in | size |
|---|---|---|---|---|
| Tarn | **THE LOW FIELD** – a drowned caldera, the only deep water on a shallow planet | Maren Oyelaran named every place after her grandmother's farm, "because it helps to have been somewhere before" | **COOT**, a two-seat submarine | 4.4 km × 4.4 km, down to 2 600 m |
| Mars | **THE HOUSE UNDERNEATH** – lava tubes, halls and buried brine under Ares Terrace | the first survey crew mapped it like a house: Cellar, Boiler Room, Ballroom, Long Corridor | **BADGER**, a six-wheeled cave rover with jump jets and a winch | 3.6 km × 3.6 km, down to 1 500 m |
| Jupiter | **THE WASHING LINE** – open sky round the aerostat | cloud lanes named like laundry | **SWIFT**, a two-seat gas skiff | 14 km of air, 1–9 bar |

## Rules
- The deeper, the stranger and the worse. Small and harmless near the top; things that swallow a vehicle whole at the bottom.
- Harmless animals stay harmless (Ferracaris, Cathedral, Icebloom, Skyjelly …). Hunters warn, approach, strike, recover, give up. No teleporting, no endless chase. An attack needs real contact.
- Losing (hull gone, crushed, swallowed) → you wake at the surface station; the craft is winched back; carried samples are lost, everything known, bought and finished stays.
- `Wildlife damage` can be switched off; `Scientific / Speculative` switch hides the invented species. Tarn's surface stays bleak and lonely. Mars' surface stays empty apart from the odd hermit.
- Field guide entries carry OBSERVED / WORKING HYPOTHESIS / UNKNOWN (Tarn) and OBSERVED / INFERRED / HYPOTHETICAL / SPECULATIVE (Mars, Jupiter).
- Tarn's tide (the wave above) drives states 0–4: quiet, precursors, retreat, high hazard, after. Animals and currents answer it.

## Tarn: regions (depth m)
1 **Duckwalk** 15–70: sunlit flats and boulder lanes round the station stack · 2 **Stonerows** 40–140: maze of dry-stone-like walls · 3 **The Stalls** 120–320: organ pipes of basalt that sound when the tide pulls · 4 **Kettle Row** 380–620: black and white smokers · 5 **The Hayloft** 300–470: a cavern whose ceiling is an orchard of glass trees growing down; its fruit are gas bubbles, each with its own small weather · 6 **The Long Drop** 200–1 150: a shaft with a ledge winding down · 7 **Threshing Floor** 900–1 050: plain of nodules, ploughed in perfect rows by something · 8 **Cold Pantry** 1 100–1 240: a lake at the bottom of the sea, with a shore and waves · 9 **Grandfather's Rib** 700–900: a skeleton 380 m long; its light still beats · 10 **Lost Property** 620–700: where Mimic Crawlers keep what they took, sorted by colour · 11 **The Stair** 1 250–1 700: basalt steps, each twelve metres high, for someone · 12 **The Well** 1 700–2 600: no light, no sound, Old Harvest · **Undercroft** · **The Long Grass**: blades sixty metres high with a wind of their own · **The Allotments** · **The Candle Works** · **The Tannery** · **The Dovecote** · **The Ice House** · **The Fairground** · **Under the Bed**, 3 500 m down.

The joke behind it: Tarn is somebody enormous's *field*, Mars is their *house*, Jupiter is their *washing*.
## Mars: regions
Scale of the house: about fifty to one. A child is sixty metres tall and a ten-centimetre toy car is a vehicle. The Doorstep, the Long Corridor, the Wallpaper Room, the Coal Hole, the Pantry, the Glasshouse, the Nursery, the Ballroom, the Chapel, the Bathroom (a buried lake under ice), the Boiler Room, Under the Stairs, Grandfather (the clock heard everywhere) and the Attic; behind the wallpaper the Library, the Sewing Room, the Mushroom Cellar, the Wine Cellar, Under the Floorboards, the Hearth with its flue, the Music Room, the Icebox, the Toy Cupboard, and at 1 560 m the Back Garden, which has a pond, a hedge maze, a swing and a moon.
## Jupiter: layers
No ground anywhere: 9 km of open sky by 5.4 km of depth, from half a bar to twenty-six. You hang from a davit at the end of a gangway in SWIFT, a linen flyer with two fans, and are dropped off the hook. Let go of the controls and she stays where she is.

**The Smock** (white haze, under 1 bar) · **The Washing Line** (seven poles, a rope, and washing with a scale of two hundred to one; pegs with somebody on them; an apron pocket full of egg boxes) · **The Hem** (the basket, the airer) · **The Pressed Deck** (brown cloud, ironed flat, and the iron) · **The Undersides** (below the deck, no sun, rain that never lands; Nobody dances here) · **The Copper** (a wash-boiler over a coal grate) · **The Mangle** (rollers 240 m across, with the storm wall coming out of them) · **The Floating Colony**.

Weather goes round by itself: fair, looks like rain, *the Gloves come and take the washing in*, rain, clearing. While it is fair, everything hangs in the sun. Things to be careful of: the nip of the Mangle, the boil, the coals, the flat of the iron, lightning, being folded and put away.

The story is Nan Fairweather's, who forecasts lying down because at two and a half times one's weight there is no other way, and Aldous Pipit's, who went down eleven years ago to look at something and said he would only be a minute.

## Animals
**Three sorts.**
- *The pictured ones and the hand-made inventions*, one Blender script each (`tools/deep/species/`), data in `src/deep/species/`. From the pictures, Tarn: cathedral, stalker, breaker, architect, ferracaris, crown, mimic, maw, siren, chorus. Mars: prism, hermit, ghost, basalt, monarch, serpent, icebloom, ferric, ribbon. Jupiter: skimmer, skyjelly, stormbeast, colony, voltdrifter, deepdiver, gasgrazer, aeromite, stormhunter; and of our own the Peg Martin, the Lint and the Hanger-on.
- *The colossi*, showpieces with a routine of their own (`tools/deep/giants/`, `src/deep/colossi*.ts`): fifteen on Tarn, twelve on Mars, three on Jupiter (the Stormbeast, the Gloves, Nobody). Each has a place to be whether anybody is looking or not, a warning, something it wants, and a way of being got round without a weapon.
- *The Census* (`src/deep/brood/`): 1 112 species on Tarn and 1 074 on Mars, each with a name, a size, a home, a temper, a coat and a note in the register. A species is one line of text: body plan and variant, palette, pattern, relief, light, habits. The seventy-odd body plans per world are Blender models with sliders (`tools/deep/brood/`); the coats are painted on the graphics card when the animal is first met.

**What they can do.** Needs, hearing, sight and smell with range and line of sight, memory, warning, approach, strike, recovery, giving up. Habits: shy, bold, nosy, hunt, lure, guard, trap, follow, parade, bluff, thief, asleep and so on.

## Missions
57 on Tarn, 59 on Mars, 34 on Jupiter, in story chains with a letter-writer, a crew and a finale each, plus the **post**: letters asking for something small, made up from what lives where, that never run out. Kinds of step: go, scan, fetch and carry (some things are fragile), hold still, hold still in the dark, stay beside an animal, drive one off, photograph, find a species by its description, turn a valve, float, dive to a depth, ride something. A step can have a time limit. The finale on Mars is a birthday; the one on Jupiter is a boiled egg.

## Progress of a game
Hull, charge, depth (or heat) rating. Scan animals, finish jobs, bring back salvage → **workshop** at the station: hull frames I–V (depth 160 / 420 / 800 / 1 400 / 2 700 m), battery, screws, lamps, sonar, armour, arm, and tools, each made for a kind of animal: *lamp flash* (light-shy), *thumper* (hears: sonic), *arc* (electric sense), *spike* (armour), *cold lance* (heat hunters), *decoy* (chasers), *last word* (leviathans). Three marks each.

## Engine
- `field.ts` noise and signed-distance pieces, shared by worker and game: the wall you see and the wall you hit are the same function, so there can be no holes. `realm_*.ts` geography. `mesh.worker.ts`, `mesher.ts`, `rock.ts` surface nets in a streamed octree.
- `medium.ts` one lighting model for everything: sun by diffuse attenuation, caustics, two headlamps with shadows, small lights and washes, absorption on the way out and back, scattering, silt that settles on what faces up, sonar that draws the ground as contour lines. Light animals in a full beam keep their pattern (a soft shoulder on the lit part). `vol.ts` lamp beams. `moods.ts` a palette and a weather for each region.
- `craft.ts` rigid bodies in fluid, on wheels, in gas. A rover hung up on something rocks itself loose. `beast.ts` bones driven by swimming waves, gaits with feet that stay where they are put, trailing chains with drag. `minds*.ts` needs, senses, memory, danger. `unseen.ts` leaves out animals behind rock.
- `jobs*.ts`, `letters*.ts` missions and post. `tools.ts` workshop. `wardrobe.ts` paint, lamp glass, bonnet figures, hats. `voice*.ts` sounds. `hud.ts`, `chart.ts`, `register.ts`, `album.ts` instruments, chart, field guide, census, photographs (P).
- **Memory.** Skins of the great animals are kept within a budget per quality preset and fetched again when needed (`wear` and `shed` in `src/core/assets.ts`); so are the coats of the census (`brood/wear.ts`).
- **The washing.** `washing.ts` hangs, blows, drops, folds and lifts garments the size of a village: two skins with a hollow between them that can be flown through, solid to the touch, moving in the vertex shader and in the collision alike. `clouds.ts` and `sky.worker.ts` make the sky out of banks and decks that can be flown into. `copper_jupiter.ts` boils.
- **Ways in.** `entry.ts`: the hoist (Tarn), the pit-head (Mars), the boom (Jupiter). The ride hides the loading.
- **Rooms of Mars.** `roomlib.ts` places furniture in a room's own coordinates; `rooms_a.ts`, `rooms_b.ts` furnish; `fields.ts` loads what is near and drops what is not.

## Detail by size on the screen
`src/deep/lod.ts` with `thin.worker.ts`. A worker on the player's machine makes up to five plainer versions of every shape from the same corners, so nothing more is downloaded. A plainer one is drawn only while what it leaves out is thinner than 1.15 dots of the picture, at any distance, any window and any lens. `Lighter` looks after one object of many parts, `Crowd` and `stands()` after many of one thing, `rock.ts` after the rock, `flora.ts` after plants, `beast.ts` after animals. Leaves and hairs are never dropped for being small, and thin plates in front of others may stray only a part of their own thickness. The deep worlds draw a third to a fifth of the triangles they used to, with the same picture (mean difference below one step in 255). Surfaces use it through `surface.ts: lighten()`.

## Status
All three are playable. Tarn and Mars have a census of more than a thousand kinds each; Jupiter does without one, and has fewer, larger things in more air.
