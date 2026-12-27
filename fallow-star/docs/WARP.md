# The Solstice expedition

The second part of the game: an orbital yard, a ship that folds space, a double star 4.24 light-years away and four worlds to walk on. It is added to the first part and replaces nothing: farm, base, PERENNIAL, the Furrow, the old worlds, saves and tests stay as they were.

Everything here is original. The pictures handed in by the owner of the game were studied for shape, proportion and mood; no model, texture, sound, logo or name was taken from them.

## 1. What is real and what is made up

- Real: orbits, gravity, masses and sizes that fit each other, light from two dwarf stars, silence in vacuum, the distance.
- Speculative: the drive. A warp field needs matter nobody has ever seen. The ship's encyclopedia says so in plain words.
- Made up: the Asterion system, its planets, all life, the deck plates that press feet to the floor, the mineral that lets rock float on Lyravia.
- The ship's log marks every line as fact, estimate or fiction.

## 2. Names

| Thing | Name |
|---|---|
| Ship | SOLSTICE, registry DRV-01 |
| Orbital yard | HIGH YARD |
| Landing pods | LADYBIRD 01 to 04 |
| Stars | Asterion A, Asterion B |
| Planets | Lyravia, Cindervale, Verdantis, Nivalith |

All names live in `src/space/bodies.ts` and `src/warp/names.ts`.

## 3. How it joins the old game

| Old part | What changes |
|---|---|
| `space/bodies.ts` | A third system, `asterion`, with two stars and four planets |
| `space/cosmos.ts` | Several suns, stars as globes with flares, the warp field as a bend of the sky |
| `game/game.ts` | After launch a choice of two; `Trip` takes over the loop the way a dive does; saves carry a `trip` block |
| everything else | untouched |

`src/warp/trip.ts` owns the loop from the moment SHUTTLE and yard are clamped together until the player flies home. The old loop does not run meanwhile; its clock does (all orbits are functions of time).

A save without a `trip` block is an old save and loads as before.

## 4. The ship in numbers

Ship axes in Blender: x to starboard, y to the bow, z up; metres. In the game: x, z up as y, bow towards −z.

| Part | Place |
|---|---|
| Length | 166 m, from y = 80.4 to y = −86 |
| Command disc | centre y 57, radius 23.4 |
| Neck | radius 9.75, y 14 to 36, oval hatches at y 31 on both sides |
| Core | radius 13, y −42 to 10 |
| Field rings | outer radius 36, inner 30.5, 13 wide, at y 22 and y −61 |
| Side cradles | tanks of radius 4.6 at x ±19, y −36 to 8 |
| Nozzle | y −76 to −86 |

### Decks and rooms

Floors: upper +2.4, main −1.6, lower −5.8, pod bay −10.6.

| No | Room | x | y | floor | height |
|---|---|---|---|---|---|
| 1 | Bridge | −7 … 7 | 50 … 66 | 2.4 | 3.6 |
| 2 | Astrometry | −6.5 … 6.5 | 50.2 … 63 | −1.6 | 3.2 |
| 3 | Field operations | −9 … −1.9 | 38 … 49 | −1.6 | 3.0 |
| 5 | Spine | −1.6 … 1.6 | −27.6 … 50 | −1.6 | 2.9 |
| – | Forward stairs and lift | 1.9 … 7 | 38 … 49 | −1.6 → 2.4 | |
| 15 | Port lock and collar | −9.4 … −1.9 | 28.5 … 33.5 | −1.6 | 2.8 |
| 15 | Starboard suit lock | 1.9 … 9.4 | 28.5 … 33.5 | −1.6 | 2.8 |
| 13 | Ring access | lobby −6 … −1.9, y 19.5 … 25.5, then a weightless tube up the top strut into the ring | | | |
| – | Lower stairs | 1.9 … 6.5 | 10.4 … 17 | −1.6 → −5.8 | |
| 6 | Mess and galley | −11.3 … −1.9 | 0 … 10 | −1.6 | 3.0 |
| 6 | Quarters: lounge, three cabins, washroom | −10.8 … −1.9 | −13 … −0.2 | −1.6 | 2.8 |
| 7 | Medical | 1.9 … 11 | 2 … 10 | −1.6 | 3.0 |
| 8 | Hibernation | 1.9 … 11.3 | −13 … 1.8 | −1.6 | 3.0 |
| 9 | Laboratories | 1.9 … 11.3 | −27 … −13.2 | −1.6 | 3.0 |
| 10 | Life support and growing room | −11.3 … −1.9 | −27 … −13.2 | −1.6 | 3.0 |
| 11 | Stores | −8 … 8 | −2 … 9 | −5.8 | 3.2 |
| 12 | Pod bay, four stations | −7.4 … 7.4 | −31 … −2.6 | −10.6 | 8.0 |
| 4 | Engineering control | −6.5 … 6.5 | −38 … −27.9 | −1.6 | 3.2 |
| E | Engine room | −7.5 … 7.5 | −58 … −38.4 | −6 | 11 |
| 14 | Observation gallery | −6 … 6 | −62 … −58.4 | −1.6 | 3.2 |
| F | Field core | −6 … 6 | −74 … −62.4 | −6.5 | 13 |

Who borders on whom:

```
bridge – forward stairs – spine
astrometry – spine – field operations
yard – gangway – port lock – spine – suit lock
spine – ring lobby ~ tube ~ ring
spine – mess – quarters – spine
spine – medical – hibernation – spine
spine – laboratories,  spine – life support
spine – lower stairs – stores – pod bay (gallery at −5.8) – pods 01…04
spine – engineering control – engine room – observation gallery – field core
```

Every room has two ways out except the cabins, the washroom, the ring and the field core. Pressure walls stand at y 50, 34, 14, −27.6 and −38.4; each has a door that closes by itself when a neighbour loses air.

Weight: deck plates give 1 g in all rooms. Ring access, the yard's truss tunnel and the open hulls are weightless and have handholds.

## 5. High Yard

Same axes as the ship in its berth. The yard stands to port.

| Place | x | y |
|---|---|---|
| Landing deck | −74 … −32 | 84 … 128 |
| Lock | −55 … −51.6 | 74 … 80 |
| Corridor | −55 … −51.6 | 40 … 74 |
| Inspection gallery | −56.5 … −50.3 | −20 … 40 |
| Operations | −70 … −56.8 | 0 … 14 |
| Ring workshop | −70 … −56.8 | 16 … 34 |
| Gangway | −50 … −9.9 | 29.4 … 32.6 |
| Truss tunnel, weightless, to the stern cupola | −53 | −60 … −20 |

Around the ship: a cradle of gantry frames with clear gaps for both rings, service arms, floodlights, radiators, solar wings, tanks, beacons.

## 6. Asterion

4.24 light-years from the Sun. Two red dwarfs circle each other; the planets circle both.

| | Mass | Radius | Light | Orbit |
|---|---|---|---|---|
| Asterion A | .38 suns | .38 suns | .022 suns, 3,480 K | .045 AU from B, 4.5 days |
| Asterion B | .21 suns | .24 suns | .0055 suns, 3,190 K | |

| Planet | From the pair | Radius | Gravity | Day | Air |
|---|---|---|---|---|---|
| Cindervale | .135 AU | 5,200 km | 6.9 m/s² | 61 h | thin, dusty |
| Lyravia | .175 AU | 7,100 km | 8.8 m/s² | 31 h | dense, pink haze, rings |
| Verdantis | .222 AU | 6,050 km | 8.1 m/s² | 23 h | wet, teal |
| Nivalith | .36 AU | 4,700 km | 5.6 m/s² | 22 h | thin, clear, polar light |

The nearest planet is three times as far out as the stars are apart, which is outside the zone where a pair of stars throws planets away.

## 7. The flight

1. Launch from Longacre. In orbit the shuttle asks: PERENNIAL or HIGH YARD. If nobody answers it docks with PERENNIAL, as it always did.
2. Clamped to the landing deck, the way leads on foot: seat, side hatch, tunnel, lock, corridor, gallery, gangway, port lock, spine, bridge.
3. DEPART PLATFORM: hatches shut, gangway back, arms open, thrusters out of the cradle.
4. ENGAGE WARP PREPARATION: by hand (aim, balance the two rings, trim, power) or by autopilot. No field while berthed, with a pod out or with a door open.
5. The crossing: awake, awake with a faster clock, or asleep.
6. Arrival, field down, burn into orbit of the planet chosen.
7. Pods: ten seconds of countdown; from *confirm* to the ground at most 120 seconds. The same limit holds from *confirm* on the ground to an open hatch in the bay.
8. SOLSTICE stays in orbit whatever happens below.

## 8. The pictures

| No | Shows | Used for |
|---|---|---|
| 01, 02, 03 | Ship from the bow, from the side above, from the beam | `solstice.py` |
| 04, 05 | Stern | **not received**; built from the text of the directive |
| 06, 07 | Long dark machine with orange grids, twin catwalks | engine room |
| 08 | Blue column, dark ring, white and magenta beam, red rails | field core |
| 09 | Ringed globe | Lyravia from orbit |
| 10–14 | Meadow; hills; glowing forest, twice; floating islands with aurora | Lyravia's five regions |
| 15, 22 | Grazer | Bloomback Grazer |
| 16, 17 | Round blue walker | Azure Blub |
| 18 | Antlered long-neck | Antlered Chorister |
| 19 | White spire on legs | Lumen Monolith |
| 20 | Veiled strider | Veilwalker |
| 21 | Blue slab | Cerulean Slabber |
| 23, 24, 24b | Dark blue globe; red sun over spires; clouds over glossy ground | Cindervale |
| 25, 26 | Teal globe; misty green valley | Verdantis |
| 27, 28 | Round-windowed landing capsule | LADYBIRD |

Nivalith has no picture and is an own design.

## 9. Where things are in the code

| File | Holds |
|---|---|
| `src/warp/trip.ts` | The loop of the second part: ship, yard, frames of reference, views, coming and going, what is saved |
| `route.ts` | The long moves: shuttle to deck, out of the cradle, crossing, parking orbit, berthing. Each can be watched, walked about in, skipped or taken over |
| `drive.ts`, `glow.ts`, `shade.ts` | The field drive step by step, the light it makes, the bend of the sky |
| `aboard.ts`, `solstice.ts`, `yard.ts`, `hull.ts` | Everything a hand can touch; rooms, doors, lamps; the yard; the outside of the ship near and far |
| `crew.ts` | Ruth Abara and the yard crew, Emi Tanaka who comes along |
| `pods.ts`, `pod.ts`, `podui.ts`, `podart.ts`, `zones.ts` | The four LADYBIRDs, how they fly, their switches and screens, the landing places |
| `computer.ts`, `library.ts` | WREN: orders, star chart, crew and pods, the ship, library, log |
| `scr.ts`, `scryd.ts`, `panel.ts` | What the screens show, helm and desks |
| `sounds.ts` | The small sounds and where they come from |
| `land/` | The four worlds: map (`…map.ts`), ground and rocks (`…land.ts`, `…mats.ts`), plants (`flora.ts`, `field.ts`), animals (`herd.ts`, `kinds.ts`, `cry.ts`), weather, aurora, brine, pools, springs, stations and camps, surveys (`survey.ts`, `…work.ts`), notebook (`notes.ts`, `fieldui.ts`, `ranger.ts`) |
| `src/deep/…lyra…` | The Understorey, below Lyravia, on the engine of the other deep worlds |

Blender scripts are in `tools/blender` (ship, yard, pods, props), `tools/warp` (rocks, plants, crystals, ice of the four worlds) and `tools/deep` (animals). The globes are painted by `tools/planets/asterion.py`.

## 10. The pods

Four, numbered on hull, bay floor and screens. Seen from outside a round-shouldered capsule on four legs with a big round window of spokes; inside two seats, side windows, a curved console and real switches.

- *Confirm* starts a count of ten, spoken and shown. During it the hatch shuts, the pressure is checked and the bay is pumped out.
- From *confirm* to the ground at most 120 seconds of the player's time. The way down is a real flight path of about forty minutes, run faster in the middle, where nothing changes; close to the ground and in the bay the clock runs one to one.
- The way back: count, climb, rendezvous, docking, pressure, hatch, again at most 120 seconds.
- By hand: the same path with the stick in your hand, and the autopilot takes over when asked or when it must.
- Empty pods can be sent down to a landing place, called to where you stand, and called home.
- While any pod is out, SOLSTICE keeps her orbit and the drive is locked.
- If something goes wrong: Recover pod, Repair now, Return to starship, Restore safe orbit. Nobody can be stranded.

## 11. The four worlds

Each is a square of about 3 km worked out in detail, inside a wide land for the view from the air, on a globe that matches it. Colours, height of the sun and phase of the moons agree between orbit, descent and ground.

| World | Landing places | What there is to do |
|---|---|---|
| Lyravia | Sift Meadow, Rib Hills, Lantern Hollow, Stillwater, Oilglass Shallows | Six kinds of animal with bands, moods, food, calls and memory; islands where you weigh less than half; auroras; a notebook that fills as you watch; a lift to the Understorey |
| Cindervale | Redglass Basin, Faint Horizon, Twinflare Heights, Rift of Mirrors, Ring Flats | Always evening. Black glass, needles of rock, brine. Survey for the station NIMBUS 1 built |
| Verdantis | Mistroot Marsh, Spirefern Cathedral, Lumen Glen, Glassleaf Fen, Crescent Lookout | Fog that breathes with the light, plants with windows. Survey for DRY FOOT |
| Nivalith | Mirror Glacier, Amethyst Scar, Aurora Shelf, Shiver Dunes, Thermal Halo | Clear ice, crystals, auroral ovals, hot springs in frost. Survey for COLD LANTERN |

On the last three nothing walks, swims or flies, and there are no ruins. The only things made are the forerunner machines sent from Earth.

A survey is a chain of measurements with real instruments in the hand: drill cores, light meter, sounding line, balloon, stakes, seismic shots. What they show is computed from the world, not written down.

### The Understorey

Below Lyravia one plant has grown for longer than there have been people, and everything under the ground is some part of it. You go down in the lift and drive DORMOUSE. Calm, strange and frightening places lie side by side; several hundred species, missions, letters, and things that hunt.

## 12. WREN

Tab, or View on a gamepad, or Comp on a phone. Six pages.

- **Orders**: every order of the bridge, each with the reason if it cannot be given now.
- **Star chart**: two systems, two suns, four planets. Positions are computed for the present moment; sizes and gaps are not to scale and the chart says so. Every world has its own page.
- **Crew and pods**, **The ship** (with *show me the way to*), **Log**.
- **Library**: every sentence is marked as measured, estimate, this story, or speculation.

## 13. Sound

Everything is made by the game while it runs; there are no recordings and no music from elsewhere. Nine sliders: master, music, effects, engines, animals, alarms, interface, voices, surroundings.

- About fifty small sounds have a place: consoles, relays, pumps that keep time with the heat of the reactor, cranes, a set in the corner with somebody talking on it. They come from their side, get duller with distance and through doors, and ring according to the room: cabin, corridor or hall.
- Outside there is no air and no sound, apart from what comes through your own suit. On the worlds the air carries sound, thinner on Nivalith.
- Each of the four worlds has its own music, and the crossing has a theme of seven notes that climbs when the field closes and comes home when it is let down.

## 14. Room on the server

GitHub Pages is meant for about 1 GB per site. Before this part the whole site held 994 MB, 448 of them this game, the rest other projects that must not be touched. So:

- models in the published copy are packed with Brotli instead of gzip and unpacked by a small decoder; nothing about them changes,
- the flat pictures on surfaces (colour, roughness, light and shade, relief) are published as AVIF instead of WebP, at a quality at which no difference can be seen side by side,
- new worlds share the ground, rock and bark textures that are already there,
- new textures are painted at the size at which they are seen.

## 15. Tests

| Test in the directive | Script |
|---|---|
| A old game | all jobs that were there before the second part |
| B, C two choices after launch; from the seat to the bridge on foot | `trip.js` (walk) |
| D ship outside | pictures from all sides, looked at |
| E, F engine room, by hand and by autopilot | `trip.js` (cross, hand, stop), `pad.js` |
| G 4.24 light-years, clocks | `trip.js` (cross) |
| H hibernation | `trip.js` (sleep) |
| I two suns, four planets | `wren.js` (orders) |
| J Lyravia | `lyra.js` (wild, down, up, jobs) |
| K, L, M | `survey.js` (cinder, verd, verd2, nival, nival2), `pods.js` |
| N, O, P pods | `pods.js` (four worlds, hand, help), `wren.js` (pods, call) |
| Q save on the ground | `pods.js` (save), `trip.js` (save) |
| R faults and rescue | `trip.js` (faults), `pods.js` (help) |
| S sound, phone, gamepad | `hear.js`, `pad.js`, `phone.cjs`, `phone-layout.cjs` |
| T records | `docs/TESTING.md` |

## 16. State of the work

Everything named in this document can be played, from the launch to the way home. Test results are in [TESTING.md](TESTING.md).

**Model sources.** Every model is made by a script. Ship, yard and pods: `solstice.py`, `sol*.py`, `yard*.py`, `lady*.py` in `tools/blender`. Plants, rocks, crystals and ice: `tools/warp`. The six animals and everything in the Understorey: `tools/deep`. The scripts write `raw/*.glb`, and `tools/lit.mjs` and `tools/pack.mjs` turn those into the files the game loads.

**Not done, in the order in which it would help most:**

1. Pictures 04 and 05 (the stern) were never received. The stern follows the directive's words and should be compared with the pictures when they arrive.
2. Nobody has listened to the sound or measured frame rates on a real graphics card or phone.
3. Each planet has one worked-out area of about 3 km with five landing places. The rest of the globe can be seen from the air, not walked on.
4. Berthing SOLSTICE at the yard by hand is possible but has no guide lines like those of the pods.
5. The faces and hands of the people aboard are simpler than the rooms they stand in.
