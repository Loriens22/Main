# Interstellar: Beyond Endurance

An unofficial, fan-made 3D space-exploration game inspired by *Interstellar* (2014), playable in the browser on
desktop, tablet and phone. Built with TypeScript, Three.js, Rapier physics and Preact; every model (farm, NASA
complex, Ranger, Endurance, stations, bases, creatures) is generated in Blender from the scripts in `blender/`.

## Play in the browser

**https://loriens22.github.io/Beyound-Endurance-New-2/**

Desktop (keyboard and mouse, or a gamepad), tablet or phone (touch). Use a current Chrome, Edge, Firefox or Safari
with hardware acceleration on (models and textures, about 190 MB in all, load world by world as you travel). On the main menu choose
Play → Creative Mode.

To leave Earth straight away, open the mission computer (M, or Computer on a touch screen) and choose **Start the
mission now**: the crew boards Ranger 1 with you and the launch computer runs the checklist and the count. Or walk to
the crew access arm in the launch cavern and board there.

## What is in it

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
- **Warp expansion (in progress)**: NASA's Meridian orbital platform holds the warp starship WSV-1 Halcyon (two
  60 m field rings, bow saucer and bridge, spine with side modules, stern engine; original markings) in an exterior
  cradle 1.6 km ahead of the Endurance. In orbit after the launch the flight computer offers two destinations:
  (A) autopilot docking with the Endurance, unchanged, or (B) **AUTO LAND — ORBITAL PLATFORM**: rendezvous and a hard
  dock on the landing deck's berth, with restraints. The mission computer can launch straight to either. From the
  berth you walk aboard without a cut: Ranger cabin and berth vestibule (weightless), airlock 1 (interlocked doors,
  pressure cycle), the station corridor, operations with the engineers, the glazed inspection gallery between the
  rings, the gangway head, and the zero-g gangway down to the Halcyon's dorsal hatch. Transfers between the Endurance
  and the platform are one button in the flight computer. The dorsal airlock opens into the Halcyon itself: the
  bridge inside the canopy (command dais, flight deck, panoramic window and windscreen, sit-able seats, live
  displays), astrometry with the 4.24-ly star map, warp-field operations, science labs, medical, life support and
  hydroponics, crew cabins, mess and galley, hibernation with four new hinged-canopy capsules (the same sleep cycle
  as the Endurance pods), stores, the four-station pod bay, field-ring access, engineering and its crew. Aft of
  engineering are the two engine rooms: the reactor hall (the long horizontal reactor with its orange-lit grilles,
  observation gallery with a control desk and isolation shutter, paired catwalks, stairs to the maintenance level,
  light tubes and the slatted light wall) and, under engineering, the field-core chamber (the segmented luminous
  column rising through engineering's deck, the ring drum, the white-to-magenta emitter, the red-railed pit). The
  reactor is run from the gallery, the core console or engineering: start-up, full output, controlled shutdown and
  the guarded emergency shutdown, with the glow, pumps, displays and hum following its output. **The warp flight**:
  from the bridge's pilot or co-pilot seat (Use) the Halcyon is flown by hand (attitude, reaction control, main
  engine, Stability Assist) or by the helm computer (M or Y, Computer on a phone): release from the cradle, clear the
  platform, the two-burn climb to the staging orbit, wait for the route window, charge the field at full reactor
  output, ENGAGE, the 4.24-ly crossing to the binary star Asterion (about six days, the sky ahead compressed and
  tinted through the bubble's lens), the drop-out and the sub-light approach into a parking orbit at Lyravia; FULL
  AUTOPILOT flies the whole trip, and the same computer brings the ship home and berths it in the cradle. The
  cameras (V) show the bridge, chase, flank and ring views; the crew can sleep through the crossing in the
  hibernation capsules (to arrival, to the half-way waypoint or for an interval of your choosing). Settings →
  Comfort softens the lens and removes the engagement and exit flashes. **The Asterion binary system**: two red
  dwarfs (Asterion A and B, a day and a half round each other) drawn as limb-darkened, spotted red-orange discs
  that flare a few times a day (radiation alerts; Nivalith's auroras brighten a day later), each lighting the
  worlds and the ship with its own direction and colour. Four worlds on stable circumbinary orbits, seen from
  orbit as in the references: Lyravia (IMAGE 09: marbled pastel bands under a high haze, an octagonal polar
  vortex, slender pink-violet ringlets that shadow the globe), Cindervale (IMAGE 23: navy crust under white
  sulphate haze), Verdantis (IMAGE 25: turquoise seas, mottled green land, a green upper atmosphere, two small
  moons) and the original Nivalith (silver-violet ice, indigo terrain, black glass fractures, storm belts,
  auroral ovals). The helm computer's Asterion page shows the live system map, each world's data, transfers
  between the worlds on the conventional drive (accelerate, turn over, brake into the parking orbit, bent clear
  of the binary) and an orbital survey that files scan results. **The four landing pods** (IMAGES 27–28: an
  orange core with the big spoked front window, white side tubes with their own wheel windows, a hatch at the back,
  four rugged wheel legs and the nose leg, a cabin for a pilot and two passengers with a touchscreen console): they
  hang in four stations along the keel, each on its docking column in the latch claws, behind a glass pressure wall
  with a gate onto the crew walkway and an access bridge to the hatch. Walk aboard, close the hatch, take the pilot
  seat (Use) and the pod computer opens (M or Y, Computer on a phone; thirteen pages: mission, navigation with the
  landing zones and their hazards, auto land, manual descent, terrain radar, systems, environment, fuel and energy,
  comms, autopilot, docking, repair and creative assist). **AUTOMATIC PLANETARY LANDING**: the hatch locks, the
  checks run, the bridge retracts and the gate seals, an exact ten-second countdown (the launch well vents and the
  ventral doors part), the claws release and the pod drops out under the hull, then deorbit, a belly-first entry,
  powered descent and touchdown on the chosen zone, all within two minutes of real time. On the ground the hatch
  opens and you step out. **AUTOMATIC RETURN / DOCK WITH WARP STARSHIP** climbs to a rendezvous behind the
  Halcyon, flies the capture approach up through the open bay doors into the station, and the claws, doors,
  pressure, bridge and gate cycle back (again within two minutes). The Halcyon holds her orbit while any pod is
  away; RECOVER POD, RESTORE SAFE ORBIT and RETURN TO STARSHIP are the fail-safes. The pods' identities, stations,
  propellant, condition and whereabouts are kept in the save. **Lyravia's surface** (IMAGES 10–14): one piece of
  country holding every biome of the references within walking distance of its three landing clearings: the pink
  meadow valley terraced in low ledges and walled by white-crowned, teal-trunked woods (LZ1), the crimson canopy of
  giant red-brown stalks with cyan crowns, neon undergrowth and red rock towers beyond, the two-tone hills, the
  turquoise mineral flats with the shallow Glowmere pools (LZ2), and the basin of the still, iridescent lake under
  the floating isles (LZ3); a turquoise day under two red suns, violet nights with airglow and auroras, drifting
  motes, mineral seeps in the meadows. **Its six native species** (IMAGES 15–22, original designs modelled and
  rigged in Blender): the Bloomback Grazer (herds in the meadows, a living mat and yellow blossoms on its back that
  close at night, a long pink tongue for minerals and dew), the Azure Blub (small hopping families round the
  seeps and pools; it never attacks, it inspects a still astronaut's boot and leaps away when cornered), the
  Antlered Chorister (tall, wary, walking between the groves; long melodic calls answered from far off, warning
  calls that send the small animals to cover, a hum that calms them), the Lumen Monolith (slow mineral walkers of
  the crystal ground whose cubes pulse in step; they answer a rhythm tapped on the ground), the Veilwalker (hovering
  over the dim groves on long glowing tendrils) and the Cerulean Slabber (squat shell-backed grazer of the wet
  margins). Each has its own behaviour, sounds, herd or family life and reactions to the others, to engine blasts
  and to electromagnetic activity. Field work is the heart of a visit: look at an animal and its field actions
  appear (1 observe, 2 photograph, 3 offer food / feed safely / record calls / tap the ground, R scan, Z wipe the
  visor); the scanner's card gives the scientific and common name, survey reference, observed behaviour,
  estimated mass, niche, hazard rating and research confidence, and the field codex (J) keeps photographs,
  recordings and every behaviour seen. Defensive reactions always come after readable body language and never
  injure: a shove, a stamp, a Monolith's warning hum then a flicker and grounded pulse, a Veilwalker's raised
  antennae and lit tendril tips then a lash or a discharge that jams the suit sensors for a few seconds, a
  Slabber's mucus that clouds the visor until wiped (Creative Mode's damage protection turns them all off).
  **Cindervale, Verdantis and Nivalith** (no animals on any of them): each is one piece of country round its two
  landing zones, with its rock, plants and set pieces modelled in Blender. *Cindervale* (IMAGES 23–24): the Needle
  Sea's hundreds of eroded black spires standing out of dark wet flats and brine pools under a giant red star in
  heavy rose dust (LZ1 on a tabular shelf at its edge), the red-orange glaze of Redglass Basin, the white
  precipitates, mirror pools and fumaroles of the Rift of Mirrors, the Twinflare Escarpment (LZ2) whose glassy cliff
  facings glow when both stars light them, the Faint Horizon Station survey beacon, huge spires on the horizon;
  dust gusts sweep through and drop the visibility to tens of metres. *Verdantis* (IMAGES 25–26): turquoise mist over
  black water and root mats in the Mistroot Marsh (LZ1), the giant thorned spirefern towers of the Spirefern
  Cathedral whose spined limbs look like open jaws from afar (plants: they only flex in the wind), the glowing
  sporebeds of Lumen Glen, the dripping transparent leaves of Glassleaf Fen and the Crescent Lookout ridge (LZ2) with
  the moons Ostra and Pell; quiet, wet, banks of thicker mist drifting through. *Nivalith* (an original world): the
  smooth glossy Mirror Glacier (LZ1) cut by sharp blue fractures, the Aurora Shelf (LZ2) 52 m up behind a brittle ice
  cliff (a long ramp climbs it), the purple-black stepped canyon of the Amethyst Scar with violet crystal on its
  floor, the thin sharp ridges of the Shiver Dunes, the steaming vents and warm pools of the Thermal Halo, the glazed
  Salt Mirror; wind-shaped crystal pinnacles and storm-carved glass ridges, a deep violet-blue thin-air sky, blue-green
  auroral curtains after dark, ice glitter and snow gusts. **Field survey** on all three: look at a formation, a plant,
  the ground, a liquid or a piece of equipment and the actions appear (1 survey: a three-second measurement logged as a
  field note, 2 photograph, 3 sample / fluorescence test on a glowing plant / read a station's logs, R scan for the
  instrument card); look at the two stars to compare them with the spectrometer, at the aurora to record it; with
  nothing in view, 1 takes a weather reading (an air sample on Verdantis) and 3 drops an emergency beacon (eight in the
  kit; walk into one to pick it up). The HUD reads radiation, wind and visibility; in a gust the pod's bearing and its
  beacon light come up. Each world has its objectives (scan mineral layers, collect samples, survey the spires, compare
  the two stars, map a marsh route, run fluorescence experiments, measure the vents, record the aurora, reach every
  landmark…), kept in the survey pages of the codex (J). Each has its own sound: mineral wind, settling gravel and
  distant crackle; water drops, peat bubbles and creaking fronds; a thin hiss, crunching ice, tinkling crystal and
  far-off ice groans.
- **Lazarus worlds**: Miller's wave world (wreck and beacon), Mann's ice world (shelter and robot), Edmunds'
  desert (base and old lander).
- **Speculative life** (switchable to a conservative science mode in the settings): animals in Miller's ocean
  and rift (with a submersible), in a Martian cave system, and in Jupiter's air round the station. A field codex
  (J) and scanner (R) record what you find.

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
| Halcyon helm (pilot seat) | W S · A D · Q E pitch · yaw · roll, I K J L U O translation, Shift / Ctrl throttle, Z max, X cut, R Stability Assist, V camera, M or Y helm computer | | stick, Roll L/R, Thr +/-, Max, Cut, RCS pad, SAS, Camera, Computer |
| Landing pod (seated) | M or Y pod computer (AUTO LAND, AUTOMATIC RETURN, recovery aids), F stand up (locked from the countdown until touchdown), V camera in flight | | Computer, Stand, Use; in flight the flying controls |
| Skip the farm–NASA drive (in the pickup, Creative fast travel) | K, or the pause menu | | Skip drive (top strip), or Menu |
| Pause menu | Esc | Start | Menu |

On phones and tablets the touch controls appear at the first touch. Turn the device sideways; the Full screen
button (where the browser allows it) hides the browser bars. Touch devices get the same graphics preset as a
desktop; Settings → Graphics lowers it if a device needs more frame rate.

## Development

```
npm install
npm run dev        # http://localhost:5173
npm run build      # type-check and production build into dist/
npm test           # orbital mechanics, landing, wave and site tests
```

Assets: `npm run assets:textures` (procedural textures), `npm run assets:models` (Blender, needs the `bpy`
module), `node tools/optimize_glb.mjs` and `node tools/optimize_creatures.mjs` (compression). Design notes are in
`docs/`.

Pushes to `main` or the development branch build and publish the game with GitHub Actions
(`.github/workflows/pages.yml`).

*Interstellar* is a trademark of its owners; this project is unofficial and non-commercial, with original models,
characters and designs.
