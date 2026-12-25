# Testing

```bash
npm run build
npm test                 # everything, about 30 minutes on four cores
npm test p3 unit         # some of it
BASE=https://… npm test visit    # against a running copy
```

The runner needs Playwright with Chromium (`npx playwright install chromium`). It serves `dist/` itself and reports any file the game asks for that does not exist.

Most playthroughs drive the real game with drawing switched off, so minutes of play take seconds. They press the game's own controls and buttons. `visit`, `phone` and `phone-layout` draw everything and use real clicks, keys and touches.

**Last full run: all 82 passed**, in three parts. The game code was the same for all of them; only the paint of the hypersleep pods changed in between, and the pod tests, the phone tests and the visits were run after that. The pod voyage and both phone runs were also made on the compressed copy that is published.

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
| Everything aboard that can be used, used one after the other in orbit, during a burn, under way and at the wormhole; after each the player can walk again | `aboard` |
| Long legs: crew, third person, jumping, crouching, stopping the wheel, saving and loading on the way | `way` |
| Nobody walks through anybody; the lamps outside the ship light nobody inside it | `people` |
| Hypersleep: a voyage, short sleeps, skipping at any moment, in a suit, the sealed pod; and by touch, both ways up | `pod`, `phone-pod` |
| Tarn below: going down in the submarine, tools, being chased, being swallowed and coming back up, missions, docking | `deep1` |
| Tarn's Census: more than a thousand kinds, each with a name, a note and a home; the far regions; letters | `deep2` |
| Mars below: the same for the house underneath, a wedged rover getting loose, the dumbwaiter, one of the giants, letters | `deep3` |
| Jupiter below: along the gangway and not off it, dropped off the hook, hands off and she stays, the first errand flown by hand, everybody at home, the giants, a round of weather, lost and put back on deck | `deep4` |

Also covered: landing, walking and return on all twelve other Solar System sites (`p5`), docking by hand with thrusters only (`p7a`), recovery after a crash (`p7b`), launching by hand (`p7c`), key rebinding, gamepad input and free camera (`p8`), the abandoned lander flying itself home (`p9`), recovery when every fourth download fails (`flaky`), and the orbit and flight mathematics (`unit`).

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
- **How it sounds.** The sound code runs without errors, but nobody has listened to it. Levels may need adjusting in Settings, Audio.

## Known limits

- Each world has one detailed landing area. You cannot set down anywhere on the globe.
- The four giant planets have no surface in reality, so their sites are floating stations.
- Voices come from your browser. Without any, dialogue is text only.
- The first drawing of a new place can pause for a moment while its shaders compile.
- Saves live in one browser on one device.
- People are good at walking pace and in conversation; close up, their faces are simpler than a studio game's.
