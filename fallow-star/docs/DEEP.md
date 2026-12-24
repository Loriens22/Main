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
1 **Duckwalk** 15–70: sunlit flats and boulder lanes round the station stack · 2 **Stonerows** 40–140: maze of dry-stone-like walls · 3 **The Stalls** 120–320: organ pipes of basalt that sound when the tide pulls · 4 **Kettle Row** 380–620: black and white smokers · 5 **The Hayloft** 300–470: a cavern whose ceiling is an orchard of glass trees growing down; its fruit are gas bubbles, each with its own small weather · 6 **The Long Drop** 200–1 150: a shaft with a ledge winding down · 7 **Threshing Floor** 900–1 050: plain of nodules, ploughed in perfect rows by something · 8 **Cold Pantry** 1 100–1 240: a lake at the bottom of the sea, with a shore and waves; you can float on it · 9 **Grandfather's Rib** 700–900: a skeleton 380 m long; its light still beats · 10 **The Lost Property** 620–700: where Mimic Crawlers keep what they took, sorted by colour · 11 **The Stair** 1 250–1 700: basalt steps, each twelve metres high, for someone · 12 **The Well** 1 700–2 600: no light, no sound, Old Harvest.
## Mars: regions
1 **Doorstep** (shaft, frost curtains) · 2 **Long Corridor** · 3 **Wallpaper Room** (the pattern is alive) · 4 **Coal Hole** (basalt, mimics) · 5 **Pantry** (salt shelves, brine) · 6 **Glasshouse** (selenite beams) · 7 **Nursery** (Icebloom gardens) · 8 **Ballroom** (dome 260 m high, dust falls, Chandeliers) · 9 **Cathedral** (Ferric Cathedral) · 10 **Bathroom** (buried lake under ice, Monarch) · 11 **Boiler Room** (thermal, Rift Serpent) · 12 **Under the Stairs** · 13 **Grandfather** (the clock whose ticking is heard everywhere; when it stops, it is looking for you).
## Jupiter: layers
**Smock** (ammonia haze, 1 bar) · **The Washing Line** (aerostat, 5 bar) · **Hem** (water cloud, 7–9 bar) · storm wall · Floating Colony.

## Species (file `src/deep/species.ts`; models `tools/deep/species/NAME.py`)
Pictured, must match their picture – Tarn: cathedral, stalker, breaker, architect, ferracaris, crown, mimic, maw, siren, chorus. Mars: prism, hermit, ghost, basalt, monarch, serpent + icebloom, ferric, ribbon (text only). Jupiter: skimmer, skyjelly, stormbeast, colony, voltdrifter, deepdiver, gasgrazer, aeromite, stormhunter.
Own inventions – Tarn: **ewe** (bell jelly in flocks), **shepherd** (cuttlefish that herds them with light), **plough** (furrows the plain), **thimble** (school of finger-long fish living in found shells and bolts), **sower** (ray whose eggs fall like stars), **scarecrow** (hunts by pretending to be a submarine with two headlamps), **stillwife** (only moves when your lamps are off it), **undertaker** (crab with fourteen-metre legs), **harvest** (Old Harvest, swallows vehicles). Mars: **wallpaper**, **chandelier**, **doorman**, **butler**, **auger**, **grandfather**.

## Progress of a game
Hull, charge, depth (or heat) rating. Scan animals, finish jobs, bring back salvage → **workshop** at the station: hull frames I–V (depth 160 / 420 / 800 / 1 400 / 2 700 m), battery, screws, lamps, sonar, armour, arm, and tools, each made for a kind of animal: *lamp flash* (light-shy), *thumper* (hears: sonic), *arc* (electric sense), *spike* (armour), *cold lance* (heat hunters), *decoy* (chasers), *last word* (leviathans). Three marks each.

## Engine
- `field.ts` noise and signed-distance pieces, shared by worker and game: the wall you see and the wall you hit are the same function, so there can be no holes. `realm_*.ts` geography. `mesh.worker.ts` surface nets + plants. `terrain.ts` streamed octree.
- `mat.ts` one lighting model for everything: sun by diffuse attenuation, caustics, two headlamps with one shadow map, eight small lights, absorption on the way out and back, scattering, sonar that draws the ground as contour lines. `water.ts` surface seen from both sides, snow, volumetric lamp beams.
- `craft.ts` rigid bodies in fluid / on wheels / in gas. `beast.ts` bones driven by swimming waves, gaits with feet that stay where they are put, trailing chains with drag. `minds.ts` needs, senses, memory, danger. `jobs*.ts` missions. `gear.ts` workshop. `voice.ts` sounds. `hud.ts` instruments, chart, field guide.
