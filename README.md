# Interstellar: Beyond Endurance

An unofficial, fan-made 3D space-exploration game inspired by *Interstellar* (2014), playable in the browser on
desktop, tablet and phone. Built with TypeScript, Three.js, Rapier physics and Preact; every model (farm, NASA
complex, Ranger, Endurance, the Meridian platform, the warp starship Halcyon, its pods, stations, bases, plants and
creatures) is generated in Blender from the scripts in `blender/`.

## Play in the browser

**https://loriens22.github.io/Beyound-Endurance-New-2/**

Desktop (keyboard and mouse, or a gamepad), tablet or phone (touch). Use a current Chrome, Edge, Firefox or Safari
with hardware acceleration on (models and textures, about 240 MB in all, load world by world as you travel). On the
main menu choose **New game** (or **Continue** / **Load game** once you have a save) → Creative Mode.

To leave Earth straight away, open the mission computer (M, or Computer on a touch screen) and choose **Start the
mission now**: the crew boards Ranger 1 with you and the launch computer runs the checklist and the count. Or walk to
the crew access arm in the launch cavern and board there. In orbit the flight computer offers the Endurance or the
Meridian platform, where the warp starship waits.

To run it on your own computer instead (Node 20 or newer):

```
npm install
npm run dev        # then open http://localhost:5173
```

## What is in it

### Part 1: the Endurance mission

- **Earth**: the farm in the dust storms, six kilometres of county road, the concealed NASA facility with its
  launch silo; the launch to orbit.
- **The Endurance**: walkable ring of twelve modules, hub and spoke lift, spin gravity, docking of the Rangers.
- **The Solar System and Gargantua**: real ephemerides, Lambert transfers, time compression, Saturn, the wormhole,
  the black hole with its time dilation.
- **Hypersleep**: four pods in the Endurance's cryo-lab. Use one during a voyage (or just to rest): its lid slides
  open, you climb in and lie down, the plastic film closes round you, the lid closes, and you wake in orbit at the
  destination as the pod opens again. The crew sleeps in the pods beside you.
- **Landings**: every solid body has a landing site; the gas and ice giants have floating stations at 1 bar
  (reached by descent and left with an ascent booster). From Ranger 1 docked to the Endurance, the flight computer
  (Y, or Computer) lands with one button: at a giant the Endurance first takes the Ranger down to the survey orbit,
  then the Ranger undocks, backs away and flies the descent.
- **Lazarus worlds**: Miller's wave world (wreck and beacon), Mann's ice world (shelter and robot), Edmunds'
  desert (base and old lander).
- **Speculative life** (switchable to a conservative science mode in the settings): animals in Miller's ocean
  and rift (with a submersible), in a Martian cave system, and in Jupiter's air round the station. A field codex
  (J) and scanner (R) record what you find.

### Part 2: the warp expansion

**The Meridian platform and the Halcyon.** NASA's Meridian orbital platform holds the warp starship WSV-1 Halcyon
(two 60 m field rings with the red stripe and cyan inner light, bow saucer and bridge, spine with side modules, stern
engine; original markings) in an exterior cradle 1.6 km ahead of the Endurance. In orbit after the launch the flight
computer offers two destinations: (A) autopilot docking with the Endurance, unchanged, or (B) **AUTO LAND — ORBITAL
PLATFORM**: rendezvous and a hard dock on the landing deck's berth, with restraints. The mission computer can launch
straight to either. From the berth you walk aboard without a cut: Ranger cabin and berth vestibule (weightless),
airlock 1 (interlocked doors, pressure cycle), the station corridor, operations with the engineers, the glazed
inspection gallery between the rings, the gangway head, and the zero-g gangway down to the Halcyon's dorsal hatch.
Transfers between the Endurance and the platform are one button in the flight computer. The dorsal airlock opens
into the Halcyon itself: the bridge inside the canopy (command dais, flight deck, panoramic window and windscreen,
sit-able seats, live displays), astrometry with the 4.24-ly star map, warp-field operations, science labs, medical,
life support and hydroponics, crew cabins, mess and galley, hibernation with four hinged-canopy capsules (the same
sleep cycle as the Endurance pods), stores, the four-station pod bay, field-ring access, engineering and its crew.

**The engine rooms.** Aft of engineering: the reactor hall (the long horizontal reactor with its orange-lit
grilles, observation gallery with a control desk and isolation shutter, paired catwalks, stairs to the maintenance
level, light tubes and the slatted light wall) and, under engineering, the field-core chamber (the segmented luminous
column rising through engineering's deck, the ring drum, the white-to-magenta emitter, the red-railed pit). The
reactor is run from the gallery, the core console or engineering: start-up, full output, controlled shutdown and the
guarded emergency shutdown, with the glow, pumps, displays and hum following its output; as the field charges, the
field core's column and the light channels of the two rings outside light segment by segment together.

**The warp flight.** From the bridge's pilot or co-pilot seat (Use) the Halcyon is flown by hand (attitude, reaction
control, main engine, Stability Assist) or by the helm computer (M or Y, Computer on a phone). Its first page lists
the bridge commands: DEPART PLATFORM, SET TARGET SYSTEM, ENGAGE WARP PREPARATION, MANUAL WARP CONTROL, FULL
AUTOPILOT, SLEEP TO ARRIVAL, ENTER PLANETARY ORBIT, OPEN POD BAY, DISPATCH POD 01/02/03/04, MONITOR SURFACE CREW,
RECALL POD, REPAIR SYSTEMS and RETURN TO EARTH. The flight: release from the cradle, clear the platform, the two-burn
climb to the staging orbit, wait for the route window, charge the field at full reactor output, ENGAGE, the 4.24-ly
crossing to the binary star Asterion (about six days), the drop-out and the sub-light approach into a parking orbit at Lyravia; FULL AUTOPILOT flies the whole trip, and the
same computer brings the ship home and berths it in the cradle. The cameras (V) show the bridge, chase, flank and
ring views; the crew can sleep through the crossing in the hibernation capsules (to arrival, to the half-way waypoint
or for an interval of your choosing). Settings → Comfort softens the lens and removes the engagement and exit
flashes.

**The warp bubble and the bending of space-time.** Two Blender models drive the warp's look
(`blender/assets/warp_field.py`): the bubble, a prolate shell round the ship whose shape keys swell it from the rings'
glow to its cruising size and ripple its wall, and a sheet of space-time below the ship whose shape keys follow the
Alcubierre metric's York time (space contracted ahead of the ship, stretched behind it), the sag under the field's
energy and a travelling ring wave. While the field charges, the wall shimmers in and the sheet's grid begins to sag;
at ENGAGE the bubble inflates with a ringing overshoot, a bright wavefront runs out across the sheet and the stars
seen through the wall bend and smear (the space behind the ship is re-drawn through the bubble as a refracting lens);
in cruise the wall breathes and the sheet's contraction and expansion stay locked to the ship; at the drop-out (or an
abort) the bubble collapses, rings down and releases a last wave. The chase, ring and stern cameras (V) show it best;
the comfort settings calm the ripples and cap the glow.

**The Asterion binary system.** Two red dwarfs (Asterion A and B, a day and a half round each other) drawn as
limb-darkened, spotted red-orange discs that flare a few times a day (radiation alerts; Nivalith's auroras brighten a
day later), each lighting the worlds and the ship with its own direction and colour. Four worlds on stable
circumbinary orbits, seen from orbit as in the references: Lyravia (IMAGE 09: marbled pastel bands under a high haze,
an octagonal polar vortex, slender pink-violet ringlets that shadow the globe), Cindervale (IMAGE 23: navy crust
under white sulphate haze), Verdantis (IMAGE 25: turquoise seas, mottled green land, a green upper atmosphere, two
small moons) and the original Nivalith (silver-violet ice, indigo terrain, black glass fractures, storm belts,
auroral ovals). Their maps are made in Blender (`blender/assets/asterion_maps.py`): each world is a shader-node
material evaluated on the sphere and baked by Cycles into colour, cloud-deck and relief maps 4096 pixels round, loaded
when a world fills the view (2048 otherwise). Lyravia's bands are combed into fine flow lines that roll up into eddies
and festoons at their edges, with white storm ovals and a softly ringed octagonal vortex at the pole; Cindervale's
sulphate haze curls in swirls and filaments over lobate lava plains, a few great shield volcanoes with fingered aprons
and calderas, cratered steel-blue highlands, glossy mineral flats, the Redglass Basin and the Rift of Mirrors;
Verdantis has climate belts (rain forest, savanna and dry country, boreal forest, tundra), long mountain chains with
forested valleys and snow down their crests, sand seas, salt pans and wadis in the dry belts, a boreal lake district,
turquoise shelves with sediment and plankton swirls, polar ice and broken pack ice, and weather: cyclones that turn
the right way in each hemisphere, broad frontal bands, the equatorial thunderstorm clusters, honeycomb stratocumulus
and trade cumulus over the subtropical seas, cirrus; Nivalith's ice sheets are lined by the wind and scoured blue,
with crevasse fields, indigo ranges of dark rock crests and snow-filled valleys, long double-ridged fracture lines
and wider pull-apart bands across the plains, salt mirrors cracked into polygons, en-echelon graben of black glass
and the Amethyst Scar, a great rift with scalloped, layered violet walls, a chaotic block floor and tributary
canyons. Cloud tops shade themselves where the cover thickens toward the light and stay lit a little past the
ground's terminator. The helm computer's Asterion page shows the live system map, each world's data, transfers between the
worlds on the conventional drive (accelerate, turn over, brake into the parking orbit, bent clear of the binary) and
an orbital survey that files scan results.

**The four landing pods** (IMAGES 27–28: an orange core with the big spoked front window, white side tubes with
their own wheel windows, a hatch at the back, four rugged wheel legs and the nose leg, a cabin for a pilot and two
passengers with a touchscreen console). They hang in four stations along the keel, each on its docking column in the
latch claws, behind a glass pressure wall with a gate onto the crew walkway and an access bridge to the hatch. Walk
aboard, close the hatch, take the pilot seat (Use) and the pod computer opens (M or Y, Computer on a phone; thirteen
pages: mission, navigation with the landing zones and their hazards, auto land, manual descent, terrain radar,
systems, environment, fuel and energy, comms, autopilot, docking, repair and creative assist). **AUTOMATIC PLANETARY
LANDING**: the hatch locks, the checks run, the bridge retracts and the gate seals, an exact ten-second countdown
spoken by the ship's computer (the launch well vents and the ventral doors part), the claws release and the pod drops
out under the hull, then deorbit, a belly-first entry, powered descent and touchdown on the chosen zone, all within
two minutes. On the ground the hatch opens and you step out. **AUTOMATIC RETURN / DOCK WITH WARP STARSHIP** climbs to
a rendezvous behind the Halcyon, flies the capture approach up through the open bay doors into the station, and the
claws, doors, pressure, bridge and gate cycle back (again within two minutes). The Halcyon holds her orbit while any
pod is away; RECOVER POD, RESTORE SAFE ORBIT, REPAIR NOW and RETURN TO STARSHIP are the fail-safes in the pod, and
RECALL POD brings an unmanned pod home from the bridge.

**Lyravia's surface** (IMAGES 10–14): one piece of country holding every biome of the references within walking
distance of its three landing clearings: the pink meadow valley terraced in low ledges and walled by white-crowned,
teal-trunked woods (LZ1), the crimson canopy of giant red-brown stalks with cyan crowns, neon undergrowth and red rock
towers beyond, the two-tone hills, the turquoise mineral flats with the shallow Glowmere pools (LZ2), and the basin of
the still, iridescent lake under the floating isles (LZ3); a turquoise day under two red suns, violet nights with
airglow and auroras, drifting motes, mineral seeps in the meadows. **Its six native species** (IMAGES 15–22, original
designs modelled and rigged in Blender): the Bloomback Grazer (herds in the meadows, a living mat and yellow blossoms
on its back that close at night, a long pink tongue for minerals and dew), the Azure Blub (small hopping families
round the seeps and pools; it never attacks, it inspects a still astronaut's boot and leaps away when cornered), the
Antlered Chorister (tall, wary, walking between the groves; long melodic calls answered from far off, warning calls
that send the small animals to cover, a hum that calms them), the Lumen Monolith (slow mineral walkers of the crystal
ground whose cubes pulse in step; they answer a rhythm tapped on the ground), the Veilwalker (hovering over the dim
groves on long glowing tendrils) and the Cerulean Slabber (squat shell-backed grazer of the wet margins). Each has its
own behaviour, sounds, herd or family life and reactions to the others, to engine blasts and to electromagnetic
activity. Field work is the heart of a visit: look at an animal and its field actions appear (1 observe, 2
photograph, 3 offer food / feed safely / record calls / tap the ground, R scan, Z wipe the visor); the scanner's card
gives the scientific and common name, survey reference, observed behaviour, estimated mass, niche, hazard rating and
research confidence, and the field codex (J) keeps photographs, recordings and every behaviour seen. Defensive
reactions always come after readable body language and never injure: a shove, a stamp, a Monolith's warning hum then
a flicker and grounded pulse, a Veilwalker's raised antennae and lit tendril tips then a lash or a discharge that jams
the suit sensors for a few seconds, a Slabber's mucus that clouds the visor until wiped (Creative Mode's damage
protection turns them all off).

**Cindervale, Verdantis and Nivalith** (no animals on any of them): each is one piece of country round its two
landing zones, with its rock, plants and set pieces modelled in Blender. *Cindervale* (IMAGES 23–24): the Needle Sea's
hundreds of eroded black spires standing out of dark wet flats and brine pools under a giant red star in heavy rose
dust (LZ1 on a tabular shelf at its edge), the red-orange glaze of Redglass Basin, the white precipitates, mirror
pools and fumaroles of the Rift of Mirrors, the Twinflare Escarpment (LZ2) whose glassy cliff facings glow when both
stars light them, the Faint Horizon Station survey beacon, huge spires on the horizon; dust gusts sweep through and
drop the visibility to tens of metres. *Verdantis* (IMAGES 25–26): turquoise mist over black water and root mats in
the Mistroot Marsh (LZ1), the giant thorned spirefern towers of the Spirefern Cathedral whose spined limbs look like
open jaws from afar (plants: they only flex in the wind), the glowing sporebeds of Lumen Glen, the dripping
transparent leaves of Glassleaf Fen and the Crescent Lookout ridge (LZ2) with the moons Ostra and Pell; quiet, wet,
banks of thicker mist drifting through. *Nivalith* (an original world): the smooth glossy Mirror Glacier (LZ1) cut by
sharp blue fractures, the Aurora Shelf (LZ2) 52 m up behind a brittle ice cliff (a long ramp climbs it), the
purple-black stepped canyon of the Amethyst Scar with violet crystal on its floor, the thin sharp ridges of the
Shiver Dunes, the steaming vents and warm pools of the Thermal Halo, the glazed Salt Mirror; wind-shaped crystal
pinnacles and storm-carved glass ridges, a deep violet-blue thin-air sky, blue-green auroral curtains after dark, ice
glitter and snow gusts. **Field survey** on all three: look at a formation, a plant, the ground, a liquid or a piece
of equipment and the actions appear (1 survey: a three-second measurement logged as a field note, 2 photograph, 3
sample / fluorescence test on a glowing plant / read a station's logs, R scan for the instrument card); look at the
two stars to compare them with the spectrometer, at the aurora to record it; with nothing in view, 1 takes a weather
reading (an air sample on Verdantis) and 3 drops an emergency beacon (eight in the kit; walk into one to pick it up).
The HUD reads radiation, wind and visibility; in a gust the pod's bearing and its beacon light come up. Each world has
its objectives, kept in the survey pages of the codex (J).

**How the four surfaces are made** (Part 12). The ground is built from 23 texture sets made in Blender: each is a
patch of real geometry at full size (pebbles, salt polygons and brine crust, leaf litter, moss cushions, frost
feathers, red glass blades, scree, bark), sculpted and scattered by script, then baked by Cycles into tileable colour,
normal and occlusion-roughness-height maps at 2048 px. The terrain blends five of them by their baked heights (sand
settles between the stones, moss tops rise over the mud), mixes in a second copy of each turned by 126° so the tiles
do not repeat, adds the main layer again at 3.7 times the frequency within a few metres so the ground keeps its grain
underfoot, and projects the rock on three axes on steep ground. Round the feet lies a ground cover of modelled
patches that follows the slope and fades out at its edge: Lyravia's feather-grass mat and rose pebbles, Cindervale's
basalt gravel, wind-cut stones, salt and red glass blades, Verdantis's moss cushions and litter, Nivalith's clear ice
shards, hoarfrost and scree. Trees, spires and pinnacles gain a close-range level of detail. Within 40–95 m of the
viewer:

- the white trees' crowns carry about 5,000 single leaves and hanging leafy vines, and the cyan clumps about 2,000
  leaves;
- Cindervale's spires are carved by joints, steps and bedding;
- Nivalith's pinnacles are chamfered and striated, with rime feathers on the windward side;
- Verdantis's spireferns and jaw trees are hung with beard lichen and moss cushions.

Thin leaves let the sun through when it is behind them. A coat settles on the upward faces of the rock, following its
relief: rose dust on Cindervale's basalt, rime on Nivalith's dark stone, moss on Verdantis's and Lyravia's. Ice and crystal refract what is behind them and take on more colour the thicker they are, as real ice
does; frosted ice lets part of the light through and shows its facets (on high texture quality, while a crystal is
within about 30 m: beyond that they are drawn see-through, which spares the renderer a second pass over the scene). The sun's shadows cover the ground ahead of the camera. The six Lyravia species were re-textured at
2048 px.

### Frame rate

The worlds' far trees are drawn as impostors: when you land, each tree's full model is photographed from 64
directions on your own GPU, and beyond 70–140 m (and always beyond the reach of the sun's shadows) a tree is a single
card showing the picture taken from the nearest direction, lit by both stars, the sky and the fog from the normals
stored with it. Plants and animals outside the view are not drawn, the close-up trees cast their shadows with their
lighter near model, and the ground cover thins out piece by piece with distance. On the high preset a frame on the
Asterion surfaces draws 0.7–3.7 million triangles where it drew 1.4–16 million (the views measured in
[docs/TESTS.md](docs/TESTS.md), Part 13).

**Adaptive quality** (Settings → Graphics, on by default) watches the frame rate: when frames run slower than 55 a
second (or the frame-rate cap) it lowers the drawing resolution in steps down to half, then pulls in the plants'
detail, and climbs back once there is headroom. A device held at 30 frames a second by its display or battery saver
is recognised and left at full quality.

**Benchmark**: add `?bench=1` to the game's address
([loriens22.github.io/Beyound-Endurance-New-2/?bench=1](https://loriens22.github.io/Beyound-Endurance-New-2/?bench=1)).
It visits the five Asterion landing sites, turns the camera through a full circle at each for 15 seconds, and shows
the average frame rate, the slowest 1 % of frames, frame times, draw calls and triangles per site, with your GPU's
name and a Copy button. `&preset=medium` measures another preset, `&bsec=30` measures for longer.

### Saved games

Pause (Esc, Start, or Menu on a touch screen) → **Save game** (three slots) or **Load game**; the main menu's
**Continue** loads the latest. The game also autosaves every two minutes, after each milestone (arrival at a world,
a mission phase, a pod landing or docking), when the page is hidden and when you return to the main menu. A save
keeps where you stand (on foot on the Earth, on a world's surface, aboard the platform, the Halcyon or the
Endurance), the mission clock and the ships' orbits, the warp ship's flight state, the four pods (which is in its
bay, which is landed where, propellant and condition), the Ranger at its port, the crew who flew up with you, the
story and the mission log, the field codex **with its photographs**, the **survey log** and what each living world
remembers of its animals. Saves are made at rest: during a launch, a flight, a warp transit or a pod sortie the game
says why it cannot save yet and the autosave waits for the next quiet moment. Saves live in the browser (IndexedDB,
with a local-storage fallback that drops photographs if space runs out) and older saves are migrated when loaded
(the Part 1 layout becomes the current one: no warp ship, four pods in their bays).

### Sound

Every sound is synthesised in the browser (Web Audio): no recorded audio. Each place has its own soundscape: the
farm's wind and machinery, NASA's halls, the Ranger's and the Halcyon's cockpits, the platform's airlock relays and
hydraulics, the engine rooms (the reactor's hum and the field core's tone, placed where the machines are), the warp
motif on engagement and drop-out, the pods' seals, gear and hatch, each Asterion world's wind, water, ice or crystal,
and the calls of each species. Sound is placed in 3-D; corridors and halls get their own reverberation; on an airless
world or in space everything outside reaches you only through your suit and the structure you touch (filtered to a
dull thud), with your breathing and the radio clear. Settings → Audio has a slider for each category: master, music,
ambience, engines and machinery, creature sounds, sound effects, warnings and alarms, dialogue and voice alerts,
interface and accessibility cues; **Voice alerts** turns the ship's spoken alerts on or off (the pods' spoken
countdown from ten, orbit insertion, warp and navigation alerts, read by the browser's speech synthesis).

### Science database

Pause menu → **Science database** (also linked from the helm, the platform briefing and the codex): seventeen
articles (the distance to the nearest stars, red dwarfs, planets of two suns, each Asterion world, the warp drive,
rockets and the fusion torch, the pods, gravity aboard, hypersleep, sound in a vacuum, time dilation, the wormhole,
life beyond the Earth, how to read the survey). Every statement carries its label: **Observed** (measured, or
physics confirmed by experiment), **Estimate** (worked out from data or from the game's own numbers), **Fiction**
(invented for the game) or **Speculative** (proposed but never demonstrated); a filter shows one kind at a time.

## Physics and fiction

The game is cinematic and imaginative, but it keeps track of what is real:

| Real physics, as flown | Game models built on real physics | Fiction | Speculative (never demonstrated) |
| --- | --- | --- | --- |
| Orbits, transfers, rendezvous, docking, entries and landings (two-body mechanics, Lambert transfers, guidance with each world's gravity and air); the Solar System's ephemerides; the rocket equation; spin gravity on the Endurance (a = ω²r); gravitational time dilation; sound only through solids in a vacuum | Surface gravity of the Asterion worlds from their mass and radius; their equilibrium temperatures from the stars' light; the habitable zone; the binary's stability limit; the flares' timing | The Asterion system (no such stars at 4.24 ly: only the Alpha Centauri system lies that close), its four worlds and their animals and plants; the Halcyon, the platform and the pods; the high-exhaust-speed drives of the Ranger and the pods and the Halcyon's 0.3 g fusion torch; the warp factor scale and its field model; the wormhole near Saturn and Gargantua (from the film) | The warp drive (an Alcubierre-style field needs negative energy density in bulk); the Halcyon's field-coil deck gravity; months-long human hibernation; traversable wormholes |

In the warp bubble the game keeps the ship's clock and the Earth's together (no time dilation), a choice of the
fiction. Time compression and the hibernation skip are game conveniences. Creative Mode's aids (automatic repair,
unlimited resources, damage protection) are labelled as such and never change what the documentation says the
physics does.

## Models

All models are made by Python scripts run in Blender (`blender/assets/*.py`, run by `blender/build_all.py`), exported
to glTF and compressed (`tools/optimize_glb.mjs`, meshopt). Textures are procedural (`tools/textures/`); the Asterion
worlds' ground and bark textures are baked by Cycles from modelled geometry (`asterion_ground.py`).

| Model (runtime file) | Script | What it is | Triangles | Size |
| --- | --- | --- | ---: | ---: |
| Warp starship WSV-1 Halcyon (`warpship.glb`) | `warpship.py` | Exterior after IMAGES 01–05: two field rings (red stripe, cyan inner light), bow saucer and bridge canopy, spine with side modules, stern engine, ventral pod doors | 125 k | 2.5 MB |
| Halcyon interior (`halcyon_int.glb`) | `halcyon_int.py` | Fifteen compartments from the bridge to engineering, with seats, consoles, doors and markers for the game | 161 k | 4.6 MB |
| Halcyon engine rooms (`halcyon_eng.glb`) | `halcyon_eng.py` | Reactor hall and field-core chamber after IMAGES 06–08 | 101 k | 2.5 MB |
| Warp field (`warp_field.glb`, `warp_fabric.glb`) | `warp_field.py` | The bubble's shell (4 shape keys: seed, cruise, two ripple phases) and the sheet of space-time (4 shape keys: York-time warp, sag, two wave phases) | 25 k + 45 k | 1.7 + 1.7 MB |
| Asterion planet maps (`planet_<world>_{albedo,clouds,normal}[_hi].webp`) | `asterion_maps.py` | Node materials baked by Cycles: colour (alpha = gloss), cloud deck (alpha = cover), relief; 4096 and 2048 px | — | 3–6 MB per world (4096), 1–1.8 MB (2048) |
| Hibernation capsule (`halcyon_pod.glb`) | `halcyon_pod.py` | Hinged-canopy capsule, animated canopy | 10 k | 0.2 MB |
| Landing pod (`landing_pod.glb`) | `landing_pod.py` | IMAGES 27–28: orange core, spoked window, side tubes, rear hatch, five legs, cabin with console; one model, four numbered pods | 96 k | 2.4 MB |
| Pod station (`pod_station.glb`) | `pod_station.py` | Docking column, claws, access bridge, ventral doors of one bay station | 7 k | 0.1 MB |
| Meridian platform (`platform.glb`, `platform_int.glb`) | `meridian.py` | The orbital yard: cradle, landing deck and berth, arms, gallery; walkable vestibule, airlock, corridor, operations | 125 k + 46 k | 3.4 + 1.3 MB |
| Lyravia's plants and set (`lyravia_flora.glb`) | `lyravia_flora.py` | Meadow and teal woods (close-range trees with about 5,000 single leaves and hanging vines), crimson canopy stalks with gilled caps, rock towers, crystals, seeps, pools, floating isles; three levels of detail | 192 k (close-range tree 43–49 k, near 6 k, far 0.3 k) | 7.9 MB |
| Lyravia's six species (`creatures/lyravia/*.glb`) | `creatures_lyravia.py` | Bloomback, Blub, Chorister, Monolith, Veilwalker, Slabber: rigged, original designs after IMAGES 15–22, textures baked at 2048 px | 5–37 k each | 0.5–2.1 MB |
| Cindervale set (`cindervale_set.glb`) | `cindervale_set.py` | Needle spires (close-range versions carved by joints, steps and bedding), brine flats, glaze, precipitates, the Faint Horizon beacon | 43 k | 1.2 MB |
| Verdantis plants (`verdantis_flora.glb`) | `verdantis_flora.py` | Spirefern towers with furrowed bark (beard lichen and moss cushions close up; a light far stand-in), jaw trees, root mats, sporebeds, glassleaf, marsh plants | 73 k | 1.9 MB |
| Nivalith set (`nivalith_set.glb`) | `nivalith_set.py` | Glacier slabs, crystal pinnacles (close-range versions chamfered and striated with windward rime feathers), glass ridges, ice blocks, vents, salt crusts | 51 k | 1.3 MB |
| Asterion ground cover (`asterion_cover.glb`) | `asterion_cover.py` | Thirteen patches laid round the viewer's feet on the four worlds: feather-grass mat, pebbles, basalt grit, salt, red glass blades, moss cushions, litter, ice shards with hoarfrost, scree | 27 k | 1.0 MB |
| Asterion ground textures (`{ly,cv,vd,nv}_*_{albedo,normal,orm}.webp`) | `asterion_ground.py` | 23 tileable sets baked by Cycles from real geometry (colour, normal, occlusion-roughness-height), 2048 px | — | 0.6–3.9 MB per set (45 MB in all) |
| Field beacon (`field_beacon.glb`) | `field_beacon.py` | The emergency beacon dropped on the surfaces | 3 k | 0.1 MB |
| Endurance (`endurance.glb`, `endurance_int.glb`) | `endurance.py`, `endurance_int.py` | The ring of twelve modules, hub and spokes; walkable interiors after references 11–16 | 361 k + 547 k | 10 + 17 MB |
| Ranger 1 (`ranger.glb`) | `ranger.py` | Exterior and cockpit after references 3–7 | 97 k | 2.7 MB |
| NASA facility (`nasa_complex.glb`, `nasa_launch.glb`, `nasa_gate.glb`) | `nasa.py` | Concealed entrance, halls, mission control, launch silo and stack | 201 k + 128 k + 12 k | 5.8 + 3.3 + 0.4 MB |
| Farm (`farmhouse.glb`, `farm_shed.glb`, `farm_props.glb`, `corn.glb`, machines, `pickup.glb`) | `farmhouse.py`, `farm_*.py`, `corn.py`, `pickup.py` | The farmhouse and yard, sheds, tractor, combine, grain cart, the pickup | 1.6–272 k | 0.1–8 MB |
| Hypersleep pod (`cryo_pod.glb`) | `cryopod.py` | The Endurance's cryo pods, animated lid | 21 k | 1.4 MB |
| Lazarus sites, stations, Miller habitat and submersible, Mars cave, characters | `lazarus.py`, `station.py`, `miller_env.py`, `mars_cave.py`, `characters.py` | Part 1 sets and the crew | 2–161 k | 0.1–2.7 MB |
| Miller, Mars and Jupiter species (`creatures/*/`) | `creatures_miller.py`, `creatures_mars.py`, `creatures_jupiter.py` | Twenty-eight rigged speculative species | 0.6–104 k | 0.02–5.7 MB |

## Controls

| Action | Keyboard / mouse | Gamepad | Touch |
| --- | --- | --- | --- |
| Move / look | W A S D, mouse | left / right stick | left half: floating stick; right half: drag to look |
| Jump / crouch / run | Space / C / Shift | A / B / L3 | Jump, Crouch, Run buttons |
| Use (prompt) | E | X | Use button, or tap the prompt |
| Leave seat / vehicle | F | Y | Stand / Exit / Leave seat |
| Helmet lamp, scanner, codex | L, R, J | | Lamp, Scan, Codex (top strip) |
| Field work with an animal in view (Lyravia) | 1 observe, 2 photograph, 3 offer food / feed safely / record calls / tap the ground, R scan, Z wipe the visor | | tap the actions under the crosshair (Wipe visor appears there when needed) |
| Field survey (Cindervale, Verdantis, Nivalith) | look at it: 1 survey, 2 photograph, 3 sample / UV test / read data, R scan; the stars or the aurora: 1 measure; nothing in view: 1 weather or air sample, 3 drop a beacon | | tap the actions under the crosshair |
| Crew, mission computer, creative options | G, M, P (the same key closes it) | D-pad, Back | Crew, Computer (top strip) |
| Driving | W A S D, Space brake, H lights, V camera | | stick, Brake, Lights, Cam |
| Submersible | W S A D, Space / C up / down, Shift boost, L lamps | | stick, Up, Down, Boost, Lamps |
| Flying | stick or W S A D pitch / yaw, Q E roll, Shift / Ctrl throttle, Z max, X cut, I J K L U O translation, R SAS, N gear, Y autopilot | | stick, Roll L/R, Thr +/-, Max, Cut, RCS pad, SAS, Auto, VTOL; Gear, Lights, Camera in the top strip |
| Halcyon helm (pilot seat) | W S · A D · Q E pitch · yaw · roll, I K J L U O translation, Shift / Ctrl throttle, Z max, X cut, R Stability Assist, V camera, M or Y helm computer (bridge commands on its first page) | | stick, Roll L/R, Thr +/-, Max, Cut, RCS pad, SAS, Camera, Computer |
| Landing pod (seated) | M or Y pod computer (AUTO LAND, AUTOMATIC RETURN, recovery aids), F stand up (locked from the countdown until touchdown), V camera in flight | | Computer, Stand, Use; in flight the flying controls |
| Skip the farm–NASA drive (in the pickup, Creative fast travel) | K, or the pause menu | | Skip drive (top strip), or Menu |
| Pause menu: save, load, settings, science database | Esc | Start | Menu |

On phones and tablets the touch controls appear from the start. Turn the device sideways; the Full screen button
(where the browser allows it) hides the browser bars. The pause menu, saves, settings and the science database fit a
phone held sideways (each column scrolls). Touch devices get the same graphics preset as a desktop; adaptive quality
lowers the resolution and the plants' detail by itself if a device cannot keep up, and Settings → Graphics sets the
preset by hand.

## Tests

`npm test` runs 128 unit tests in 16 files (all passing at the time of writing): orbital mechanics and the
ephemerides, every landing site's descent and ascent guidance, the Halcyon's climb, berthing, warp crossing and
transfers between the Asterion worlds, the four pods' automatic landing and return at every world within two minutes,
Lyravia's six species and their behaviour, the three other worlds (landing zones, terrain, survey, no fauna), saves
and their migration, the sound categories, the science database's labels, the directive's acceptance checks
(the system map, the fail-safe aids, the mission invariants), and the adaptive-quality governor and the impostors'
view directions. The acceptance tests A–T of the Part 2 directive, with
the browser runs behind them, their logs, scene statistics and screenshots, are in
[`docs/TESTS.md`](docs/TESTS.md): tests A–R pass (D and the reference comparisons by eye), S passes in part
(gamepads and frame rates on real hardware were not available to test), and test H found a bug in hibernation during
the warp crossing (the mission clock did not follow the ship), fixed in Part 10. Part 11's checks are in the same file:
a placement audit of five interiors in Blender (services, rails, stairs, signs, screens and walls against the finished
meshes: no issues), a ray audit of the Halcyon comparing what is drawn with what you collide with, down rays over the
floors, walks up and down the rebuilt stairs, the warp field frame by frame, and the four Asterion worlds from orbit.
Part 12's checks are there too: the five landing sites re-measured against their earlier scene statistics, close
views of each world's new plants, rocks and ice with draw calls and triangles per frame, before-and-after
screenshots, and the bugs the work turned up (among them dark flecks from the occlusion bake, and crystals that made
the renderer draw a whole scene twice). Part 13's are the frame cost: where each world's triangles went, the same
close views before and after on three presets, adaptive quality driven in the running game, a full benchmark run,
and the impostors next to the models they replace.

## Remaining work (by priority)

1. **Frame rates on real devices.** Every browser check here ran in a headless browser with software rendering, so
   frame rates on actual phones, tablets and desktop GPUs are still unmeasured. Part 13 cut the Asterion surfaces to
   0.7–3.7 million triangles a frame on the high preset (from up to 16 million), added adaptive quality, and added a
   benchmark: open the game with `?bench=1` on a device and it measures the five landing sites in about three
   minutes. Results from real devices would show whether the defaults (phones start on high) need tuning.
2. **Gamepads on the new stations.** Walking, flying and the Halcyon's helm read a gamepad, but no physical gamepad
   was available to test them; the pod console, the field actions and the bridge commands are mouse and touch only.
3. **One pod flies at a time.** The registry, the bay and the saves handle four pods in any state, but only one
   flight is simulated at once; the crew stay aboard (MONITOR SURFACE CREW shows the pods' occupants) and RECALL POD
   flies its return unseen.
4. **Saves at rest only.** A save cannot be made during a launch, a flight, a warp crossing or a pod sortie, and
   loading restarts the page.
5. **Recorded voice and sound.** All sound is synthesised and the spoken alerts use the browser's speech voice
   (different on each device); there is no recorded dialogue.
6. **First-visit download.** About 300 MB of models and textures stream in as you travel; an offline cache would
   make repeat visits faster.

## Development

```
npm install
npm run dev        # http://localhost:5173
npm run build      # type-check and production build into dist/
npm test           # unit tests (vitest)
```

Assets: `npm run assets:textures` (procedural textures), `npm run assets:models` (Blender, needs the `bpy`
module), `node tools/optimize_glb.mjs` and `node tools/optimize_creatures.mjs` (compression). Design notes are in
`docs/`; the acceptance tests and their evidence in `docs/TESTS.md`.

Pushes to `main` or the development branch build and publish the game with GitHub Actions
(`.github/workflows/pages.yml`).

*Interstellar* is a trademark of its owners; this project is unofficial and non-commercial, with original models,
characters and designs.
