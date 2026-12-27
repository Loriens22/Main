# FALLOW STAR

A first-person space-exploration simulator that runs in the browser. Six blighted harvests in a row, a hidden launch site under the county grain store, a ring ship waiting in orbit, and a wormhole near Saturn. In the second part, a ship that folds space, a double star 4.24 light-years away, and four worlds to walk on.

![PERENNIAL over a dawn coastline](docs/screens/05-perennial-dawn.jpg)

**This is an original game.** Its title, ships, people, worlds, story, look and music were all made for it. It is hard science fiction in the tradition of the great space films, but it is not a recreation of, or affiliated with, any of them.

## Play

**https://loriens22.github.io/Main/fallow-star/**

Or run it yourself:

```bash
cd fallow-star
npm install
npm run dev        # http://localhost:5180
```

A production copy:

```bash
npm run build      # writes dist/
npm run preview    # http://localhost:4180
```

`dist/` is a plain static site with relative paths, so any web server or subfolder works. Opening `index.html` straight from disk does not: browsers block modules and models on `file://`.

**You need** a browser with WebGL2 (current Chrome, Edge, Firefox or Safari; so far it has been tested in Chromium only). A desktop with a separate graphics card is best. Phones and tablets work with touch controls on the Performance preset. The first visit downloads about 35 MB on a phone or 65 MB on a computer, and each new place adds a little. If it runs slowly, choose a lower preset in **Settings, Graphics**, or leave **Adaptive resolution** on.

## What is in it

| | |
|---|---|
| ![Harrow End](docs/screens/01-harrow-end.jpg) | **Harrow End.** A farm with an enterable house, neighbours with daily routines, dust storms, and tractors and combines that take orders. A pickup, a GPS pin and six kilometres of county road. |
| ![Silo](docs/screens/04-silo-kestrel-on-ploughman.jpg) | **Longacre.** The base under the grain store: mission control, laboratory, greenhouse, workshop, suit room, and a silo with the shuttle KESTREL on its booster, PLOUGHMAN. Stay and research the blight, or begin the mission. No timer. |
| ![Saturn](docs/screens/06-saturn-from-enceladus.jpg) | **PERENNIAL.** A 64 m ring ship you can walk all the way round. Change the spin and your weight changes. Two shuttles and two landers, all flyable by hand or autopilot. |
| ![The Furrow](docs/screens/07-furrow.jpg) | **The Furrow.** A traversable wormhole near Saturn, drawn by bending the light of the real sky behind it. |
| ![Thresher](docs/screens/13-thresher.jpg) | **Thresher.** The black hole on the far side. Its disc and shadow are ray-traced through curved space, every frame. |

Twenty worlds to land on, sixteen of them in the first part:

- **Solar System:** Mercury, Venus, Earth, the Moon, Mars, Io, Europa, Enceladus, Titan and Triton have ground to walk on. Jupiter, Saturn, Uranus and Neptune have no surface in reality, so there you land on a floating aerostat station in the clouds.
- **Beyond the Furrow:** Tarn, a shallow ocean with a kilometre-long wave, where one hour costs four years at home. Rime, blue ice and geysers. Loam, dry highlands with breathable air.

| Tarn | Rime | Loam |
|---|---|---|
| ![](docs/screens/08-tarn.jpg) | ![](docs/screens/09-rime.jpg) | ![](docs/screens/10-loam.jpg) |

### Three worlds underneath

| | |
|---|---|
| ![Tarn, below](docs/screens/14-tarn-below.jpg) | **The Low Field**, under the water of Tarn. A drowned farm for somebody enormous, 3.5 km deep, with 25 regions. You go down in COOT, a two-seat submarine, from the hoist at the station. 57 missions, 15 giants and more than 1,100 other species, each with a name and a page in the register. |
| ![Mars, below](docs/screens/15-mars-below.jpg) | **The House Underneath**, under Ares Terrace on Mars. Lava tubes that turn out to be a house, seen from the height of a mouse: library, nursery, icebox, hearth, back garden. You drive BADGER, a six-wheeled rover with jump jets, from the pit-head. 59 missions, 12 giants and more than 1,000 other species. |
| ![Jupiter, below](docs/screens/16-jupiter-below.jpg) | **The Washing Line**, in the open sky under the aerostat on Jupiter. Somebody has hung out their washing, and it is two hundred times too large. You are dropped off a hook in SWIFT, a linen flyer. The nine animals of Jupiter live here, and a pair of gloves that takes the washing in when it looks like rain. 34 missions. |

The deeper you go, the stranger it gets, and some of what lives at the bottom can swallow you, vehicle and all. If that happens you wake up at the surface. Missions pay for stronger hulls, lamps, sonar and seven tools, each made for a different kind of animal. More in [The deep worlds](docs/DEEP.md).

## Part two: the Solstice expedition

After launch from Longacre the shuttle asks where to go: PERENNIAL, as before, or HIGH YARD, the orbital yard where the new ship is being finished. The first part stays exactly as it was, and old saves load.

| | |
|---|---|
| ![SOLSTICE in her berth](docs/screens/17-high-yard.jpg) | **HIGH YARD.** The shuttle berths by itself, and from the seat you go all the way on foot: hatch, tunnel, lock, corridor, inspection gallery, gangway, ship. |
| ![SOLSTICE](docs/screens/18-solstice.jpg) | **SOLSTICE, DRV-01.** 166 m long, two separate field rings, a saucer bow. Fifteen compartments, all of them walkable: bridge, astrometry, mess, cabins, medical, hibernation, laboratories, growing room, stores, pod bay, engine control and more. |
| ![Engine room](docs/screens/19-engine-room.jpg) | **Engine room and field core.** Two machines with their own start-up, light and sound. The drive is started step by step, by hand or by the autopilot. |
| ![The crossing](docs/screens/20-crossing.jpg) | **The crossing.** 4.24 light-years, awake, awake with a faster clock, or asleep in a hibernation capsule. |
| ![LADYBIRD](docs/screens/21-ladybird.jpg) | **Four landing pods, LADYBIRD 01 to 04.** Ten seconds of countdown, then at most two minutes from your confirmation to the ground, and the same for the way back. SOLSTICE stays in orbit. By hand if you like. |

**The Asterion system:** two red dwarf stars and four planets.

| | |
|---|---|
| ![Lyravia](docs/screens/22-lyravia.jpg) | **Lyravia.** Rings, pink and teal meadows, glowing woods, floating islands, auroras. Six kinds of animal with bands, moods, voices and memory; the blue Blubs are friends for life. |
| ![The Understorey](docs/screens/23-understorey.jpg) | **The Understorey**, below Lyravia. One plant a mile deep, seen from the car DORMOUSE. Beautiful, restful, disturbing and dangerous places side by side, with several hundred species, missions and letters. |
| ![Cindervale](docs/screens/24-cindervale.jpg) | **Cindervale.** Always evening: black glass, needles of rock, brine under two red suns. |
| ![Verdantis](docs/screens/25-verdantis.jpg) | **Verdantis.** A teal globe, fog that breathes with the light, plants with windows. |
| ![Nivalith](docs/screens/26-nivalith.jpg) | **Nivalith.** Clear ice, crystals, polar light, warm springs in the frost. |

On the last three nothing moves but wind, water and light. There you work with real instruments: drill, light meter, sounding line, balloon, seismic shots.

**What is real and what is not.** Orbits, gravity, masses, distances and the silence of space are real physics. The warp drive is speculation: it would need a kind of matter nobody has ever seen, and the ship's library says so. The Asterion system, its planets and all its life are invented. The library marks every sentence as measured, estimate, this story, or speculation. More in [The Solstice expedition](docs/WARP.md).

**Creative mode** (main menu, PLAY, CREATIVE MODE) opens everything at once: jump to any place, set the clock and weather, break and mend ship systems, fly a free camera.

## Controls

All keys can be changed in **Settings, Key bindings**. Escape opens the game menu.

| On foot | | Hovering | | Orbital flight | |
|---|---|---|---|---|---|
| Move | W A S D | Forward, back | W S | Pitch, yaw | W S, A D |
| Look | Mouse | Turn | A D | Roll | Q E |
| Interact, talk | E | Slide | Q E | Throttle | Shift, Ctrl |
| Run, jump, crouch | Shift, Space, C | Climb, sink | Shift, Ctrl | Cut engines | X |
| Suit, light | H, F | Orbital flight | Space | Thrusters | I J K L U O |
| Crew orders | R | Landing gear | G | Attitude hold | T |
| Mission computer | Tab | Autopilot | B | Autopilot | B |
| Third person | V | Camera | V | Leave the seat | F |

Driving: W S A D, Space for the handbrake, F to get out (the truck brakes first), R to be put back on the road. **F8** toggles the free camera anywhere.

**Below ground and under water:** W S A D to drive, Space and C for up and down in COOT, jets and brake in BADGER, Shift to hurry, left mouse for the tool in hand, right mouse to scan, Q sonar, R next tool, E arm and hatches, F lamps, P photograph, V camera, Tab chart, jobs and field guide.

**SOLSTICE and her worlds**

| Helm | | Landing pod | | Outdoors | |
|---|---|---|---|---|---|
| Next step | Space | Press a switch | Look at it, left mouse or E | Scan | Right mouse |
| Helm panel | B | Pod panel | B | Photograph | P |
| Ship's computer | Tab | Skip the ride | Space | Notebook | Q |
| Take or give back the stick | T | Stand up | F | Light meter, or offer food | G |
| Stand up | F | Views | V | Wipe the visor | X |

**Touch:** the left thumb moves, the right thumb looks, and the buttons change with what you are doing.
**Gamepad:** left stick moves, right stick looks. A jump, B crouch, X interact, Y camera, LB RB roll, View computer, Menu pause, d-pad for gear, autopilot, crew orders and light. In a craft the triggers are the engines and the right stick is the thrusters; with B held the triggers push ahead and back. In panels the d-pad moves, A presses, LB and RB turn the page.

The full lists for keyboard, gamepad and touch are in the game under **Menu, Controls**.

## Documentation

- [Mission guide](docs/MISSION.md): the story path, crew orders, what each world asks of you
- [Vehicles and physics](docs/VEHICLES.md): ships, autopilots, fuel, and which parts are real physics
- [The deep worlds](docs/DEEP.md): Tarn below, Mars below, Jupiter below, animals, missions, engine
- [The Solstice expedition](docs/WARP.md): second part, ship plan, star system, pods, four worlds, what is speculation, state of the work
- [Performance](docs/PERFORMANCE.md): presets and measurements
- [Assets](docs/ASSETS.md): the Blender and texture pipeline
- [Testing](docs/TESTING.md): what was tested, what was not, known limits
- [Design notes](docs/DESIGN.md)

## Project layout

```
src/core      renderer, sky, terrain, collision, input, sound
src/world     Earth: farm, road, vehicles, underground base
src/space     orbits, flight, ring ship, planets, wormhole, black hole
src/game      story, people, dialogue, interface, saves
src/deep      the worlds under Tarn, Mars, Jupiter and Lyravia: terrain, light, animals, missions, vehicles
src/warp      second part: yard, ship, drive, pods, ship's computer
src/warp/land the four worlds of Asterion
tools         Blender scripts, texture and planet generators, model packer
tools/deep    Blender scripts for animals, giants, rooms and vehicles below
tools/warp    Blender scripts for rock, plants, crystals and ice of the four worlds
public        packed models, textures, baked light
tests         physics checks and automated playthroughs (npm test)
```

## Credits

- Earth colour, elevation and night lights: NASA Visible Earth (Blue Marble, public domain), taken from the `three-globe` package.
- Coastlines: Natural Earth (public domain), through `world-atlas`.
- [three.js](https://threejs.org), [three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh), [meshoptimizer](https://github.com/zeux/meshoptimizer) (MIT).
- Fonts: Saira Condensed, IBM Plex Mono, Cormorant (SIL Open Font License).

Every model, all other textures, the score and the sound were made for this game, by the scripts in this repository.
