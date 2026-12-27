# Testing

```bash
npm run build
npm test                 # everything, about an hour and a half on four cores
npm test p3 unit         # some of it
BASE=https://… npm test visit    # against a running copy
```

The runner needs Playwright with Chromium (`npx playwright install chromium`). It serves `dist/` itself and reports any file the game asks for that does not exist.

Most playthroughs drive the real game with drawing switched off, so minutes of play take seconds. They press the game's own controls and buttons. `visit`, `phone` and `phone-layout` draw everything and use real clicks, keys and touches.

**Last full run: all 112 passed**, in one go, on the compressed copy that is published. The run before it had one failure (`way:x1000`: a crew member leapt several metres into bed); the cause was found and repaired, and `bunk` now guards it. After publishing, every file is fetched back and compared, and a selection of the playthroughs is made again on the published address.

## The fourteen acceptance paths

| | Path | Result | Test |
|---|---|---|---|
| 1 | Opening film, menu, Creative Mode, walk about the farm | Pass | `visit` |
| 2 | Enter the farmhouse, doors, order an autonomous tractor and watch it work | Pass | `p1`, `fm1` to `fm3` |
| 3 | Drive the 6.0 km road, enter the base, mission control and silo | Pass, 4.8 min at the wheel | `p10`, `p2` |
| 4 | Board, prepare, launch on autopilot, reach orbit | Pass | `p2` |
| 5 | Automatic docking within 60 s, open the hatch, float through | Pass | `p2`, `unit:dock` |
| 6 | Walk the ring, stop the wheel and lose your weight, start it again | Pass | `p3` |
| 7 | Set course, cryosleep, wake on arrival with the right clocks | Pass | `p3`, `p4a` |
| 8 | Cross the wormhole to the black hole's system | Pass, 75 s | `p4a` |
| 9 | Land on the tidal world, find the scientist, wave, time dilation | Pass | `p4a`, `p4b` |
| 10 | Bring the ice world's scientist aboard, sabotage, detection, repair | Pass | `p4c`, `p4e` |
| 11 | The empty station, its log, the abandoned lander inspected and repaired | Pass | `p4d`, `p9` |
| 12 | Lander: undock, land, return and dock within the time limits | Pass, 104 s down, 110 s back | `t1`, `p5`, `p9` |
| 13 | Save, restart, load | Pass | `p6`, `reload` |
| 14 | Phone-sized screen with touch, both ways up, nothing overlapping | Pass, emulated | `phone`, `phone-layout` |

More, added after the first release:

| What | Test |
|---|---|
| Every door of the base walked through while it moves; no gaps to fall into; leaves that do not shake | `b1`, `b2`, `b3` |
| The craft's own hatches, ramps and side doors: shut stops you, open lets you pass, both ways | `d1`, `d2` |
| Putting on and taking off the suit, step by step | `s2` |
| Truck: steadiness of the view at the wheel; jump, getting out while moving, back on the road | `s1`, `v1` |
| Spoke lift of the ring ship, and the crew who use it | `l1` |
| Machinery in the base: fans, clocks, hoist, tape drives | `m1` |
| On foot all the way round the ring and back, in orbit, coasting, and with the clock at 1000x; every place aboard reached on foot | `ring` |
| The bunks of the ring ship: the crew walk to bed, get in, draw the blanket over and sleep; woken by an order, called back half way, spoken to in bed; nobody moves faster than a body can | `bunk` |
| Everything aboard that can be used, used one after the other in orbit, during a burn, under way and at the wormhole; after each the player can walk again | `aboard` |
| Long legs: crew, third person, jumping, crouching, stopping the wheel, saving and loading on the way | `way` |
| Nobody walks through anybody; the lamps outside the ship light nobody inside it | `people` |
| Hypersleep: a voyage, short sleeps, skipping at any moment, in a suit, the sealed pod; and by touch, both ways up | `pod`, `phone-pod` |
| Tarn below: going down in the submarine, tools, being chased, being swallowed and coming back up, missions, docking | `deep1` |
| Tarn's Census: more than a thousand kinds, each with a name, a note and a home; the far regions; letters | `deep2` |
| Mars below: the same for the house underneath, a wedged rover getting loose, the dumbwaiter, one of the giants, letters | `deep3` |
| Downloads that fail for a long time are asked for again until they come; nothing stays grey | `lost` |
| Gamepad only, from the menu to the helm and the pods | `pad` |
| Jupiter below: along the gangway and not off it, dropped off the hook, hands off and she stays, the first errand flown by hand, everybody at home, the giants, a round of weather, lost and put back on deck | `deep4` |

Also covered: landing, walking and return on all twelve other Solar System sites (`p5`), docking by hand with thrusters only (`p7a`), recovery after a crash (`p7b`), launching by hand (`p7c`), key rebinding, gamepad input and free camera (`p8`), the abandoned lander flying itself home (`p9`), recovery when every fourth download fails (`flaky`), and the orbit and flight mathematics (`unit`).

## The second part: tests A to T

The letters are those of the directive the second part was built from. "Play" means a script pressed the game's own controls from start to end and checked what happened. "Looked at" means somebody looked at pictures of the running game.

| | What | Result | How |
|---|---|---|---|
| A | Everything of the first part still works | Pass | all older jobs, on the same build |
| B | After launch: PERENNIAL or HIGH YARD | Pass | `trip:walk`, `p2` |
| C | The shuttle berths by itself; from the seat to the bridge on foot, no teleporting | Pass | `trip:walk` |
| D | Two separate rings, red stripe, cyan inner light, saucer bow, spine, stern engine | Looked at, from ten sides | pictures 04 and 05 of the directive never arrived, so the stern follows its text |
| E | Engine room and field core start up; machines, light and sound follow | Pass, looked at | `trip:cross`, `trip:stop`, `hear` |
| F | By hand and by autopilot, with safety checks | Pass | `trip:hand`, `trip:moor` (the ship into her cradle), `trip:deck` (the shuttle onto the deck), `trip:cross`, `trip:faults` |
| G | 4.24 light-years, positions, elapsed time, the state of things on Earth kept | Pass | `trip:cross`, `trip:save` |
| H | To bed and up again while she travels, clocks stay together | Pass | `trip:sleep` |
| I | Both red suns and exactly four planets on the chart | Pass | `wren:orders` |
| J | Lyravia: rings, regions, auroras, six kinds of animal; the Blubs never attack | Pass, looked at | `lyra`, `pods:lyravia` |
| K | Cindervale: blue from orbit, crimson spires, no animals | Pass, looked at | `survey:cinder`, `pods:cindervale` |
| L | Verdantis: teal globe, mist, plants, no animals | Pass, looked at | `survey:verd`, `survey:verd2`, `pods:verdantis` |
| M | Nivalith: violet and white, playable, no animals | Pass, looked at | `survey:nival`, `survey:nival2`, `pods:nivalith` |
| N | Four real pods with their own numbers, insides and screens | Pass, looked at | `pods`, `wren:pods` |
| O | Ten seconds of countdown; on the ground within 120 seconds of confirming | Pass, 85 to 104 s on Lyravia, 107 on Cindervale, 104 on Verdantis and Nivalith | `pods:lyravia` and the three others |
| P | The ship stays in orbit; back aboard within 120 seconds of confirming | Pass, 90 s from every world | the same |
| Q | Save on a planet, reload: ship in orbit, the same pod waiting | Pass | `pods:save`, `trip:save` |
| R | Damage and empty tanks in Creative Mode: repair, refuel, rescue | Pass | `trip:faults`, `pods:help` |
| S | Sound with a place, silence outside, phone, gamepad, presets | Pass by numbers, not by ear | `hear`, `pad`, `phone`, `phone-layout` |
| T | Pictures, counts, records, what is missing | this page, `docs/screens`, [Performance](PERFORMANCE.md), section 16 of [WARP.md](WARP.md) | `tests/bench.cjs` |

## The worlds below: checks by hand

These need a running copy of the workshop pages (`deep.html`, `dive.html`) and are not part of `npm test`.

- Every main mission of Tarn below (57) and Mars below (59) was played to the end by a script that goes where the marker points and does what the step asks. It does not fight, read or explore, so it says nothing about how hard or how enjoyable a mission is.
- Each of the 27 giants ran for some minutes near the player without errors.
- 24 seconds in each room of Mars and 14 places of Tarn, tools firing: no errors, and no animal at a position that is not a number. In the Stair on Tarn two of the large animals were briefly inside the rock.
- Of the 2,186 Census kinds, each was built, drawn once and counted for faults by a program. People have looked closely at only some of them.

## Not tested

- **Speed on a real graphics card.** The test machine has none.
- **Real phones, tablets and gamepads.** Touch and gamepad were simulated in desktop Chromium.
- **Safari and Firefox.**
- **How it sounds.** Which sound plays, where it comes from and how loud it is are checked by numbers, but nobody has listened to it. Levels may need adjusting in Settings, Audio.
- **How long the way is.** Nobody has yet played the second part from launch to homecoming in one sitting; scripts have, in pieces.

## Known limits

- Each world has one detailed landing area, on the Asterion planets with five landing places each. You cannot set down anywhere on the globe.
- The four giant planets have no surface in reality, so their sites are floating stations.
- Voices come from your browser. Without any, dialogue is text only.
- The first drawing of a new place can pause for a moment while its shaders compile.
- Saves live in one browser on one device.
- People are good at walking pace and in conversation; close up, their faces are simpler than a studio game's.
