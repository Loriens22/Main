# Acceptance tests (Part 2 directive, section 35)

This file records how each of the directive's tests A–T was checked, what came out, and what is not covered. Every
result below comes from a run of the game itself; nothing is estimated or copied from a design document.

## How the tests were run

- **Unit tests** (`npm test`, vitest): 117 tests in 15 files, all passing. They cover the simulation without a
  browser: orbital mechanics, guidance, the pods, the warp flight, the worlds' data, saves, sound routing and the
  science database.
- **Browser runs**: scripted sessions of the real game in headless Chromium, driving it through its own input and
  commands (walking with the movement axis, clicking the game's buttons, tapping on a phone-sized screen), logging its
  state and taking screenshots. The machine has **no GPU**: WebGL runs on SwiftShader (software). Frame rates in these
  runs say nothing about real devices and are not reported; draw calls, triangles and memory are.
- **Time**: most scripts step the game's fixed 60 Hz clock themselves, so "seconds" in their logs are game seconds
  (60 steps each); on a device that holds 60 frames a second they are real seconds, and the pods' two-minute limits
  are measured this way. The hibernation and phone runs let the game's own real-time loop run.
- **Screenshots** in `docs/screenshots/` are captures from these runs (1280 × 720, the high preset unless noted), only
  scaled and saved as JPEG.

## Results

| Test | What it asks | Result | Evidence |
| --- | --- | --- | --- |
| A | Part 1 still works: farm, NASA, Endurance, earlier locations | **Pass** | 9 Part 1 scenes load and run with no errors (table below); the full Part 1 unit tests pass |
| B | From NASA, launch Ranger 1 and choose the Endurance route or the platform route; both execute | **Pass** | Browser: both choices flown from free orbit to a hard dock, 165 s and 152 s; the launch itself is Part 1's (unit test `ascent`) |
| C | Auto-berth at the station and walk to the warp ship's bridge without teleporting | **Pass** | Browser: 46 waypoints walked from the Ranger's cabin to the flight deck, 0 teleports, 94.5 s |
| D | Exterior features of IMAGES 01–05 from several angles | **Pass** (visual) | Five exterior views in sunlight |
| E | Reactor room: start the field, machinery, synchronised external light, spatial audio | **Pass** | Browser: start-up to full output, field charge with the rings' light outside, sound sources placed in the rooms |
| F | MANUAL and AUTOPILOT: real control, safety checks, a reliable route to Asterion | **Pass** | Browser: release, reaction control, the field ramp and ENGAGE by hand; full autopilot from the cradle to a Lyravia parking orbit; interlocks unit-tested |
| G | 4.24 ly target, a speculative warp transit, positions and mission time right | **Pass** | Browser: 4.24 ly, 6.0 days in the bubble, parking orbit at Lyravia at mission time 6 d 19 h 07 m |
| H | Enter and wake from hibernation while the ship travels; no desync | **Pass** (after a fix) | Browser: Sleep to arrival in warp, wake in orbit at Lyravia with the clocks in step; this test found a clock bug, fixed |
| I | Both red suns and exactly four planets in the system map | **Pass** | Unit tests (`acceptance`); the helm's Asterion page |
| J | Lyravia's atmosphere, rings, biomes, aurora; all six species animate and behave; Blubs never attack | **Pass** | 11 unit tests (`lyravia_life`); browser: 51 animals of the six species live at LZ1 and LZ2 |
| K | Cindervale: blue from orbit, crimson-lit spires, no fauna | **Pass** | Unit tests (`region_worlds`); browser: no animals, screenshots |
| L | Verdantis: teal globe, misted silent plant world, no fauna | **Pass** | Unit tests (`region_worlds`); browser: no animals, screenshots |
| M | Nivalith: violet-white glacial world, playable terrain, no fauna | **Pass** | Unit tests (`region_worlds`); browser: no animals, screenshots |
| N | Four physical pods, numbered, IMAGES 27–28 geometry, usable interior displays | **Pass** | Browser: walk to station 1, open the hatch, take the seat, use the console; unit tests: exactly four, unique |
| O | Countdown exactly 10 s; hatches seal; landing within 120 s of confirmation | **Pass** | Browser: hatch locked, gate sealed, 10 s countdown, touchdown 81.0 s after confirming; unit tests at all four worlds |
| P | Ship stays in orbit; pod back, docked and disembarked within 120 s of confirmation | **Pass** | Browser: the Halcyon held her 450 km orbit; docked, pressure equal, 78.8 s after confirming; unit tests |
| Q | Save and reload on a planet with a pod landed; same orbit, same pod recoverable | **Pass** | Browser: identical before and after (place, pods, the ship's orbit, survey, codex); unit tests |
| R | Damage or empty tanks: repair, refuel and rescue prevent a dead end, physics docs unchanged | **Pass** | Unit tests (`acceptance`: repair, emergency reserve, RECALL POD, invariants); browser: DISPATCH and RECALL POD at Lyravia |
| S | Spatial audio, silence in vacuum, cockpit and engine sound, phone interface, gamepad, quality presets | **Partial** | Sound, vacuum, categories and the phone runs pass; gamepads and per-preset frame rates not verified (no hardware here) |
| T | Genuine screenshots, scene statistics, logs, unsupported items | **This file** | Below |

## Details

### A · Part 1 still works

Each Part 1 place was loaded from a clean start and run for 300 steps: the farm, the NASA gate and the launch silo,
Earth orbit beside the Endurance, the Endurance's hub, Miller's, Mann's and Edmunds' worlds and the Moon. All nine
loaded and ran with no errors and a finite position; Miller's ocean had its ten species living (96 individuals). The
Part 1 unit tests (ephemerides, transfers, every landing and ascent, the wave ride, the road, the NASA site) pass. The
Part 1 save layout loads into the new save format (unit test `save`).

![The farm](screenshots/a1_farm.jpg) ![The launch silo](screenshots/a3_nasa_silo.jpg)
![The Endurance hub](screenshots/a5_endurance_hub.jpg) ![Miller's planet](screenshots/a6_miller.jpg)
![The NASA gate](screenshots/a2_nasa_gate.jpg) ![Edmunds' planet](screenshots/a8_edmunds.jpg)

### B · Two routes after the launch

Each run starts where a launch ends: Ranger 1 in free flight near the Endurance (1 km behind it for the platform run,
4.2 km out for the Endurance run) with the flight computer's choice on screen; the run presses one of its two buttons.

- **AUTO LAND — ORBITAL PLATFORM**: two rendezvous legs (burn, coast, brake), automatic docking (acquire, approach,
  final), capture, retract, latch, pressure equalised, docked at the platform's berth 165.1 s later, no damage; the
  crew of the platform and the Ranger's crew present (`aoki, vargas, mensah, lindqvist, sato (seated), okafor, ruiz,
  haldane, brandt, navarro`).
- **Autopilot docking with Endurance**: a rendezvous leg (burn, coast, brake), automatic docking (acquire, approach, final), capture, retract, latch, pressure
  equalised, docked at the Endurance 152.2 s later, no damage.

![The choice](screenshots/b_choice.jpg)

### C · Berth to bridge on foot

From the Ranger's cabin at the platform's berth the script walks with the movement axis only (no teleport; the
script counts calls to the teleport function and found 0): weightless through the hatch into the berth vestibule, into
airlock 1 (it cycles), along the access arm and the inspection gallery, to the gangway head, the dorsal airlock opened
with its control, down the zero-g gangway into the Halcyon's dorsal airlock hall, along the spine corridor to the
central hall, up the stairs to the bridge and onto the flight deck. 46 waypoints, every one reached; 94.5 s of
walking.

| Leg | Reached | Seconds | Arrives in |
| --- | --- | ---: | --- |
| Cabin → vestibule | 3/3 | 5.0 | Meridian · berth vestibule (weightless) |
| Into the airlock | 3/3 | 2.8 | Meridian · airlock 1 |
| Access arm | 5/5 | 9.2 | Meridian · access arm |
| Gallery | 3/3 | 17.6 | Meridian · inspection gallery |
| To the collar | 3/3 | 9.3 | Meridian · gangway head |
| Gangway shaft | 5/5 | 9.4 | Halcyon · dorsal airlock hall (weightless) |
| Out of the well | 4/4 | 3.5 | Halcyon · spine corridor |
| Spine | 8/8 | 25.3 | Halcyon · central hall |
| Stairs | 7/7 | 8.8 | Halcyon · bridge |
| Flight deck | 5/5 | 3.6 | Halcyon · bridge |

![The Ranger's cabin](screenshots/c0_ranger_cabin.jpg) ![The gallery](screenshots/c4_gallery.jpg)
![The spine](screenshots/c7_spine.jpg) ![The bridge](screenshots/c10_bridge.jpg)

### D · The exterior

Five views of the berthed Halcyon in sunlight: the two separate field rings with the red stripe and the cyan inner
light, the bow saucer and bridge canopy, the central spine with its side modules, the stern engine, from the bow
quarter, the port side, the stern quarter, above and below. The comparison with IMAGES 01–05 is a visual judgement;
the screenshots are here to make it.

![Bow quarter](screenshots/d1_bow_quarter.jpg) ![Port profile](screenshots/d2_port_profile.jpg)
![Stern quarter](screenshots/d3_stern_quarter.jpg) ![From above](screenshots/d4_dorsal.jpg)
![From below](screenshots/d6_bow_low.jpg)

### E · The engine rooms

Walked from engineering to the reactor's observation gallery, down the catwalks and stairs to the lower level and
round to the field-core chamber (23 waypoints, all reached). The plant has its four coolant pumps, the twelve core
segments, five ring bands, the grille, the windows, the red lights and the shutter. Start-up from cold reaches standby
(38 %), then full output: 100 %, 2,842 MW thermal, core 1,472 K, coolant 1,102 kPa, pumps 3,400 rpm, column charge
100 %, ring sync 99.94 %, shutter open. The guarded emergency shutdown drops it to 67 % in one second, closes the
isolation shutter and reaches cold in six.

Then the field. It is interlocked in the cradle, so the ship is released, the clearing program backs her out of the
cradle (130 s) and the staging program turns the bow onto the route (32 s; the field holds only with the bow on the
route, and charged off it the envelope collapses safely), Stability Assist on, the field ramped from the helm. After
8 s the field stands at 33 %: outside, the light channels of both rings have lit segment by segment to 42 % of their
length and their glow has gone from 1.3 to 2.4; inside, the field core's column is at the same 33 %. At 99 % every
ring segment is lit (glow 4.5) and the core is at 99 %. The reactor's hum, the field core's tone and the pumps are
sound sources placed at the machines (Blender coordinates (0, -55, -1.7), (0, -40, -2.6) and (0, -55, -5.7)), so
they pan and fade as you walk the rooms.

![Gallery, cold](screenshots/e1_gallery_cold.jpg) ![Gallery, full output](screenshots/e2_gallery_on.jpg)
![Field core](screenshots/e3_core_on.jpg) ![Emergency shutdown](screenshots/e4_core_scram.jpg)
![The rings at 33 %](screenshots/e5_rings_charging.jpg) ![The rings at 99 %](screenshots/e6_rings_charged.jpg)
![The field core at 99 %](screenshots/e7_core_charged.jpg)

### F, G · The warp flight, by hand and on autopilot

**Manual.** From the pilot's seat with the helm computer: **Release the cradle** (the clamps open; free flight in
four seconds), then the reaction controls by hand: the ship moves 46.5 m from the cradle at 2.27 m/s with no residual
rotation. The climb program to the staging orbit, the reactor brought to full output from engineering, **Ramp up the
field** on the warp page (charged over 24 s of mission time), the route window opens with the interlocks clear, **Approve
transition · ENGAGE**: in warp, manual mode, warp factor 6. Before that the interlocks refuse the warp while berthed,
with the dorsal airlock open, with a pod away, below the staging altitude or within 500 km of the platform (unit test
`halcyon`, and the warp page's interlock list).

**Full autopilot.** One command from the cradle, with time compression as the flight allows it, logging each change of
phase:

| Mission time | Phase | Status |
| ---: | --- | --- |
| 0 h 30 m | release | CRADLE RELEASE · clamps opening |
| 0 h 30 m | free | FREE FLIGHT · clear of the cradle |
| 0 h 32 m | climb | CLIMB TO STAGING · 400 km, burn one |
| 1 h 28 m | climb | CLIMB TO STAGING · 2,064 km |
| 1 h 30 m | stage | STAGING · field preparation (field charging, then charged) |
| 1 h 31 m | **warp** | WARP · field engaged, then cruise: 4.24 ly at warp factor 6, 6.0 days in the bubble |
| 6 d 01 h 33 m | approach | SUBLIGHT APPROACH · Lyravia (drop-out short of the target) |
| 6 d 19 h 07 m | free | **PARKING ORBIT · Lyravia, 450 km** |

The target distance is recorded as 4.24 ly throughout (helm, warp page, system map). The crossing takes the 6.0 days
the warp factor sets (518,400 s of route time); the stars and planets at arrival are where the ephemeris puts them at
the arrival time; the mission clock and the Earth clock run together in the bubble (the game's fiction: no dilation,
labelled so in the science database). The Earth side is kept as it was: the Endurance and the platform stay on their
Earth orbit while the zone's frame leaves with the ship, and a save made at Asterion carries both (test Q). Berthing
in the cradle on the way home is unit-tested from 25 km out.

![Manual flight](screenshots/f1_manual.jpg) ![The warp page](screenshots/f2_warp_page.jpg)
![The climb](screenshots/g1_climb.jpg) ![Field charged](screenshots/g2_field_charged.jpg)
![ENGAGE](screenshots/g3_engage.jpg) ![In the bubble](screenshots/g4_cruise.jpg)
![Parking orbit at Lyravia](screenshots/g5_arrived.jpg)

### H · Hibernation during the crossing

In warp (1.2 h into the 6-day route, 4.204 ly to go) the commander goes to the capsules amidships and chooses
**Sleep to arrival** on the capsule's panel. The capsule's sequence runs (lid, climbing in, the film, the lid), the
sleep display runs the crossing down, the ship drops out, flies the approach and enters orbit, and the panel reads
REVIVAL COMPLETE; **Wake up** opens the capsule and the commander stands beside it.

| | Before the sleep | After waking |
| --- | --- | --- |
| Ship | warp, 4.204 ly to go | free flight, Lyravia parking orbit, 450 km |
| Mission clock | 2 h 45 m (9,897 s) | 6 d 19 h 06 m (587,196 s) |
| Earth clock | the same as the mission clock | the same as the mission clock |
| Commander | in the capsule bay | on foot beside the capsule |

**A bug this test found, now fixed.** The first run showed the ship skipping the 6-day route while the mission clock
moved only 68 seconds, and on this slow machine the display stopped before the approach. The skip now moves the ship
and the mission clock together (one function in the orbital zone does the route, the drop-out and the approach, and
advances the clocks by exactly the time skipped), and the display waits longer for the arrival on a slow device. The
run above is after the fix: 6 d 19 h on waking, against 6 d 19 h 07 m for the same trip flown awake on autopilot.

![The capsule's panel](screenshots/h1_capsule.jpg) ![Revival complete](screenshots/h2_sleep_arrived.jpg)

### I · The system map

The helm computer's Asterion page draws the ASTERION BINARY SYSTEM from the ephemeris: Asterion A (M3.5 V, 3,350 K)
and Asterion B (M5 V, 3,050 K) at their current places 0.02 AU apart on their 1.49-day orbit, the binary's stability
limit, and exactly four worlds (Lyravia, Cindervale, Verdantis, Nivalith) on their orbits with their data, the flare
and magnetospheric activity, and the distance to the Earth, 4.24 light-years. The unit tests check both stars (spectral
class, temperature, moving bodies) and exactly four planet entries, each with radius, mass, gravity, air,
temperatures, at least two landing zones and four points of interest, kept apart from the Solar System's bodies.

![The Asterion page](screenshots/i_system_map.jpg)

The science database (section 33) labels every statement as observed, estimate, fiction or speculative; the warp
drive's page is all speculation and fiction apart from the measured facts it cites (unit test `science`).

![The science database: the warp drive](screenshots/t_science_warp.jpg)

### J · Lyravia and its six species

The two landing zones loaded with all six species living: 14 Bloomback Grazers, 18 Azure Blubs, 4 Antlered
Choristers, 6 Lumen Monoliths, 3 Veilwalkers and 6 Cerulean Slabbers (51 individuals; 18 near enough to be drawn at
LZ1). The unit tests run each species alone for ten minutes and check that it shows several behaviours; that a Blub
crowded, chased and pressed for minutes only leaps away and chirps; and that every defensive reaction (a Bloomback's
shove, a Chorister's display, a Monolith's flicker, a Veilwalker's lash or discharge, a Slabber's spray) comes after its
warning and only when provoked. The haze, rings, biomes and aurora were verified against IMAGES 09–14 in Part 8.

![Lyravia, Meadow Basin](screenshots/j_lyravia_lz1.jpg) ![Lyravia, Teal Forest Edge](screenshots/j_lyravia_lz2.jpg)

### K, L, M · Cindervale, Verdantis, Nivalith

Each loaded with no animals of any kind (no species registered, no animal survey subjects; the unit tests check the
same from the data) and its landscape around the landing zone. The unit tests also check the certified landing zones
are flat and dry, the ground is finite everywhere, the landmarks can be walked to, and every survey target, liquid,
objective, sound and footstep resolves.

![Cindervale](screenshots/k_cindervale.jpg) ![Verdantis](screenshots/l_verdantis.jpg)
![Nivalith](screenshots/m_nivalith.jpg)

### N, O, P · The pods: landing and return

With the Halcyon holding a 450 km parking orbit at Lyravia, the run starts on the walkway at station 1 (the gate is
open; the run was placed there, not walked down from deck 1: the stair down was found unusable in Part 11 and
rebuilt, see Part 11 below), opens the hatch from the bridge ("Open the hatch · POD 01"), walks in, takes the pilot
seat ("Take the pilot seat · POD 01"), opens the pod computer's AUTO LAND page, picks LZ1 and presses **AUTOMATIC
PLANETARY LANDING · CONFIRM**. Then it only lets the game run, logging every change of the pod's state:

- **Countdown**: the hatch locks, the bridge retracts and the gate seals; the countdown runs ten seconds exactly (the
  display reads T-10 … T-0 one per second, and the voice counts down from ten); the well vents to vacuum, the doors
  open, the claws release and the pod drops out under the hull 14.1 s after the confirmation.
- **Descent**: deorbit burn, coast, belly-first entry (7.70 km/s at the interface, up to 11.9 kPa dynamic pressure),
  powered descent from about 11 km, terminal descent and touchdown at LZ1: **81.0 s after the confirmation.**
  The long quiet waits (for the deorbit window, the coast down) run under the program's time compression and are
  flown by the same physics; the burns and the last metres run in near real time. The page says so.
- **On the ground**: the hatch opens, the commander steps out (3.1 m from the pod), boards again, takes the seat.
- **Return**: AUTOMATIC RETURN: lift-off, the climb, orbit insertion, closing on the Halcyon, matching velocity,
  the capture approach up through the open bay doors, claws, doors, pressure, bridge, gate: **docked in station 1
  78.8 s after the confirmation**, hatch closed and pressure equal.
- **Throughout**: the pod registry's invariants held (no violations); the Halcyon stayed in free flight on her
  450 km parking orbit while the pod was away; POD 02–04 stayed in their stations.

The four pods are the same Blender model numbered 01–04 in their own stations, with the IMAGES 27–28 hull (orange
core, spoked window, white side tubes, rear hatch, five legs) and the touchscreen console with its thirteen pages. The
unit tests fly the same automatic landing and return at all four worlds, from orbits lined up with the site and 2.5°
off it, each leg within two minutes, and check exactly four pods with unique identities and stations.

![On the walkway](screenshots/n_walkway.jpg) ![The AUTO LAND page](screenshots/n_autoland.jpg)
![T-6](screenshots/o_countdown.jpg) ![Separation](screenshots/o_separation.jpg)
![Entry](screenshots/o_entry.jpg) ![Landed, outside](screenshots/o_outside.jpg)
![The climb](screenshots/p_climb.jpg) ![Capture approach](screenshots/p_capture.jpg)
![Docked](screenshots/p_docked.jpg)

### Q · Save and reload on a planet

On Cindervale at LZ2, with POD 01 landed there, the Halcyon away and holding orbit, a survey sample logged and a codex
record, the run saves into slot 1 (the save carries a picture of the view) and loads it, which restarts the page and
rebuilds the moment from a clean start. Before and after:

| | Before | After |
| --- | --- | --- |
| Place | Cindervale · Twinflare Escarpment (LZ-2) | the same |
| Commander | (31, 0.02, 22), facing 2.0 rad, on foot | the same |
| Pods | POD 01 landed at Cindervale LZ2; POD 02–04 in their stations | the same; POD 01 is again the commander's craft, ready for AUTOMATIC RETURN |
| Halcyon | away from Earth, free flight, orbit a = 6,388,740 m, e = 0 (400 km circular) | the same orbit, the clock 1.2 s on |
| Survey log, codex | 3 samples, 7 sightings | the same |

The unit tests add: the save format and its slots, migration of a Part 1 save, refusal of files that are not saves
or come from a newer build, a pod saved mid-launch or mid-capture resumed safely in its station, and the survey log and
the living worlds' memory carried through. The phone run below saves and loads by touch.

![Before](screenshots/q_before.jpg) ![After the reload](screenshots/q_after.jpg)

### R · No dead ends

In the pod computer's repair page: **REPAIR NOW** services a pod in its station (hull, propellant, battery) and in the
field only with Creative Mode's automatic repair: the physics mode documented in the README does not mend hulls on a
planet. **RETURN TO STARSHIP** launches from the surface and, when the tanks are too low for the climb, draws on the
pod's sealed reserve (brought to 60 %, enough for the ascent and the capture). **RECOVER POD** flies a pod home from
wherever it is in orbit; **RESTORE SAFE ORBIT** puts the Halcyon into station-keeping. On the bridge, **RECALL POD**
brings an unmanned landed pod home and **REPAIR SYSTEMS** services the pods in their stations. The unit tests check
each of these, and that the invariants (exactly four pods, unique identities and stations, no hatch open in flight,
propellant in range, the ship's orbit held while a pod is away) hold.

In the browser at Lyravia: DISPATCH POD 01 readied the pod for LZ1 (landing zone set, hatch open; the gate opens as
you walk up), and RECALL POD brought an unmanned POD 03 home from the surface: on its way at once (docks in 94 s),
received in station 3 with 63 % propellant, no pod away, no invariant broken, the Halcyon holding her orbit
throughout.

![DISPATCH POD 01 at Lyravia](screenshots/i_bridge_commands.jpg)

### S · Sound, phones, gamepads, quality presets

- **Sound**: all 103 sound recipes render to non-silent, finite audio; the looped voices (engine, rocket, pumps,
  reactor, field core, fans, radio static, tyres) build. On the Moon, on foot and suited, the world is heard through
  the suit: the soundscape reports vacuum, no wind, helmet acoustics; the world filter sits at 240 Hz with the helmet
  reverberation. The category sliders are independent (engines set to 0 left creatures at 0.3 and effects at 0.8 as
  set). The reactor and field-core sounds are placed at the machines in the engine rooms (test E). The browser's
  speech synthesis is present for the spoken alerts (the pods' countdown from ten).
- **Phones**: on a Pixel 7–sized screen held sideways with touch input: the pause menu, Save game (with its picture),
  Load game, the audio settings, Return to main menu, then **Continue** back to the same place on Nivalith; touch
  controls on from the start; the science database (a drop-down list of articles on small screens); the helm's bridge
  commands by touch (the tab strip intact, refusals shown above the panel).
- **Gamepads**: walking, flying and the helm read a standard gamepad (the input layer maps sticks and buttons), but no
  physical gamepad was available here, so this is **not verified**.
- **Quality presets**: low to cinematic presets exist (resolution scale, shadows, reflections, ambient occlusion,
  volumetrics, atmosphere, water, view distance, vegetation, anti-aliasing, post effects); every run here used them
  (high for the screenshots, medium or low for long flights). Frame rates per preset on real hardware are **not
  measured** (no GPU here).

![Pause menu on a phone: save](screenshots/s_phone_save.jpg) ![Load](screenshots/s_phone_load.jpg)
![Audio settings](screenshots/s_phone_audio.jpg) ![Continue: back on Nivalith](screenshots/s_phone_continued.jpg)
![Bridge commands on a phone](screenshots/s_phone_helm.jpg) ![Science database on a phone](screenshots/s_phone_science.jpg)

## Scene statistics (test T)

Each scene was loaded fresh and run for 300 fixed steps on the high preset at 1280 × 720. "Load" is the time to a
playable scene on this software-rendered machine, including downloading and compiling; it is far shorter on a real
GPU. Draw calls and triangles are for one frame, including the shadow passes. Animals: individuals the world tracks
(species), with those near enough to be drawn in brackets.

| Scene | Load (s) | Draw calls | Triangles | Geometries | Textures | Shader programs | JS heap (MB) | Animals (species; near) | Errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Earth · the farm | 43 | 803 | 1.79 M | 429 | 121 | 36 | 242 | none | 0 |
| Earth · NASA gate | 46 | 873 | 0.80 M | 810 | 403 | 45 | 242 | none | 0 |
| Earth · launch silo | 37 | 593 | 0.68 M | 564 | 332 | 41 | 228 | none | 0 |
| Earth orbit · Ranger near the Endurance | 12 | 547 | 1.35 M | 244 | 114 | 38 | 141 | none | 0 |
| Endurance · hub | 22 | 589 | 1.43 M | 493 | 151 | 47 | 215 | none | 0 |
| Miller's planet | 21 | 189 | 0.52 M | 170 | 115 | 46 | 228 | 96 (10; 3) | 0 |
| Mann's planet | 17 | 230 | 0.21 M | 194 | 132 | 39 | 215 | none | 0 |
| Edmunds' planet | 18 | 212 | 0.20 M | 186 | 113 | 37 | 215 | none | 0 |
| The Moon | 14 | 160 | 0.22 M | 154 | 87 | 34 | 228 | none | 0 |
| Lyravia · Meadow Basin (LZ1) | 15 | 617 | 4.72 M | 202 | 185 | 47 | 257 | 51 (6; 18) | 0 |
| Lyravia · Teal Forest Edge (LZ2) | 15 | 469 | 5.04 M | 198 | 98 | 49 | 215 | 51 (6; 6) | 0 |
| Cindervale · Needle Sea Shelf (LZ1) | 18 | 175 | 0.68 M | 143 | 58 | 35 | 215 | none | 0 |
| Verdantis · Mistroot Marsh (LZ1) | 17 | 191 | 5.74 M | 286 | 93 | 50 | 228 | none | 0 |
| Nivalith · Mirror Glacier (LZ1) | 16 | 207 | 0.33 M | 285 | 91 | 43 | 242 | none | 0 |

The Verdantis figure is after this part's change to the far Spirefern (before it: 8.54 M triangles). The Halcyon's
bridge, with the ship, the platform and the Earth in view, drew 1,638 calls and 1.63 M triangles (test C's run).

**Memory over time.** An 8.5-minute real-time session at the platform (the Ranger at its berth, the Halcyon in her
cradle, 1280 × 720) held steady: JS heap 173 →
177 MB, 229 geometries, 226 textures and 37 shader programs throughout.

## Unit tests

| File | Tests | What they check |
| --- | ---: | --- |
| `space.test.ts` | 12 | Julian dates, planet positions against published values, moons, two-body propagation, Lambert transfers, Miller's time dilation, voyage planning and the flown path |
| `orbit.test.ts` | 4 | Relative motion (Clohessy–Wiltshire against exact two-body motion), two-impulse targeting |
| `ascent.test.ts` | 1 | The launch stack reaches a near-circular parking orbit |
| `descent.test.ts` | 24 | Deorbit to every landing site in the Solar System and the Gargantua system, and back up to the Endurance |
| `waveride.test.ts` | 1 | Miller's wave lifts, carries and sets down the Ranger |
| `earthmap.test.ts` | 3 | The farm-to-NASA road: length, gradient, no crops on it |
| `nasa_site.test.ts` | 2 | Rock cover over the halls, the silo cap |
| `halcyon.test.ts` | 10 | The warp ship at rest, the climb to staging orbit (also under heavy time compression), the return to the cradle, the 4.24-ly crossing, transfers between the Asterion worlds, flares, the warp interlocks |
| `pods.test.ts` | 12 | Exactly four pods with unique identities and stations, safety flags, recovery to a free station, saves, automatic landing and return at all four worlds within two minutes each |
| `lyravia_life.test.ts` | 11 | The six species: models, scans, codex; ten minutes of life each; the Blub never attacks; each defensive reaction comes after its warning; feeding; habitats |
| `region_worlds.test.ts` | 21 | Cindervale, Verdantis, Nivalith: landing zones, finite ground, walkable routes, survey targets, no fauna, objectives, what makes each distinct |
| `save.test.ts` | 5 | Save format and slots, migration of a Part 1 save, refusal of bad files, pods never resumed mid-flight, the survey log and the worlds' memory |
| `audio.test.ts` | 2 | Sound categories, the sounds section 31 names |
| `science.test.ts` | 3 | Every statement labelled, all four kinds used, warp kept speculative, the four worlds' pages consistent |
| `acceptance.test.ts` | 6 | Test I (system map), test R (repair, emergency reserve, RECALL POD), the section 30 invariants |

## Part 11 · Details, the warp field, the Asterion worlds

The Part 11 request: fix the visual bugs in the details (invisible or missing walls, pipes through walls or doors,
badly placed signs), animate the warp bubble and the bending of space-time, and make the new system's planets far
more realistic and detailed, all made in Blender. The unit tests still pass (117 in 15 files) and the type check is
clean.

### Interiors: walls, floors, pipes, doors and signs

Three checks, then every finding looked at in the game, and the fixes checked again by the same means.

- **Placement audit** (Blender: `blender/lib/fac_audit.py`, run an interior's script with `IBE_AUDIT=1`). The
  interior builder records every pipe, duct, cable tray, handrail, stair, sign, screen and wall (with its openings)
  as it places them; after the build the audit checks them against the finished meshes: services or rails crossing
  a doorway below its lintel, passing through a stair or running inside a wall slab; signs with nothing behind them,
  over a door or buried in other geometry; screens facing into a surface or with nothing behind them; signs and
  screens overlapping each other.
- **Ray audit** (browser, the Halcyon and her engine rooms): a second physics world is filled with every visible
  mesh, and rays at several body heights from walkable floor spots compare what you see with what stops you:
  invisible walls (something stops you, nothing is drawn), see-through walls (the back of a one-sided face), walls
  you can walk through (drawn, no collision) and holes into space.
- **Down rays** over the floors the ray audit cannot judge (its rays are level): what is drawn underfoot against
  what holds you up.

**Found and fixed**

| Where | Problem | Fix |
| --- | --- | --- |
| Halcyon, spine corridor and neck | Handrails and floor light strips inside the 0.24 m wall slabs; the spine's handrails ran across doorways and archways | Rails 7 cm off the wall faces, broken at every opening; strips just inside the faces |
| Halcyon, life support, hibernation, stores, Lab A | Three room signs inside the corridor wall; three screens facing into their wall | Signs on the corridor face; screens on the room face, facing the room |
| Halcyon, bridge | The rear bulkhead behind the dais was drawn but had no collision: you could walk off the back through it | Collision added |
| Halcyon, bridge flight deck | Beside the dais, on both sides, a wedge of the flight deck (about 2 m by 1 m) had no floor: the deck started 1 m under the dais's centre, and where the dais curves away toward the walls nothing filled the space. The hull's outer skin showed through, dark, just below deck level, so it looked like floor, but stepping on it dropped you 6 m into the hall below. Along the same stretch the wall's foot stood up to 0.85 m above the deck (each section of the canopy's lining sits on the saucer's height at the centreline, and beside the dais the deck is lower), a slot onto the hull | The flight deck now starts where the dais meets the wall, and the lining is carried down to the floor all along. Down rays across both corners now land on the deck; no ray from the bridge sees the hull any more |
| Halcyon, bridge (Blender toolkit) | The window band's reveals, the rear bulkhead and the closure under the nose were meant to be two-sided, given as the same face twice, once reversed. Blender's mesh builder refuses a second face over the same vertices, so the back was silently dropped and each panel was see-through from one side | The toolkit gives the reversed face its own vertices, so every two-sided panel built this way has both sides |
| Halcyon, bridge (exterior model) | The window band's lower frame rail ran along the starboard side, then straight across the bridge to the port side: a dark bar across the flight deck at shin height, with no collision. The upper rail did the same above head height | One rail per side; the lower rail now follows the windscreen's foot round to the nose |
| Halcyon, bridge | The captain's chair's two arm consoles had no collision. On all six bridge seats the headrest floated 15 cm behind the top of the backrest (it was placed upright while the back is tilted) | Collision added; the headrests mounted on the backrests |
| Halcyon, medical bay | The scanner arch over the examination table is a half ring: its ends stopped in mid-air at the table's height, beside it, and it had no collision | The arch stands on two legs, solid |
| Halcyon, hall to bridge stairwell | The upper flight's starboard side was open (a 1.3 m drop beside the steps), the stairwell had no lid, one light floated in the air, and seen from the dais the exterior hull's top plate covered the stairwell's head like a black slab | Stairwell walls closed to the ceiling, lid, ceiling strips and wall lamps; the plate cut out of the hull model. Walked up and down; stepping off the side is refused |
| Halcyon, pod-bay access and the bay walkway | The stair down to the pod bay could not be used. Its head stood 0.28 m from the frame-30 bulkhead (the player is 0.6 m wide), behind a safety gate that was drawn but had no collision; the stairwell's other end was an unguarded 3.6 m drop; and below, the stair's foot sat across the walkway in front of pod 4's gate, so the stair itself cut the walkway in two. Test N's run had been placed straight onto the walkway, so this was never seen | The stairwell moved aft and turned round: its head opens onto a landing in front of the frame-44 bulkhead, with railing on the other three sides and the gate latched open beside the head; its foot lands on the walkway aft of pod 4's gate, so all four gates are reached. The stairwell is lined between the decks, the bay's aft wall notched where the stair passes over it, pod launch control moved to the forward bulkhead. Walked down and back up under physics |
| Halcyon engine rooms, reactor hall | The catwalks' sixteen support posts down to the lower level, and the coolant pipe that runs at waist height beside the machine, had no collision: you walked through them | Collision added; the way from the lower level to the catwalk stairs goes between the pumps |
| Meridian platform, vestibule, gallery, access corridor | Handrails inside the walls (in the gallery, in the windows' plane); two pipes and a cable tray ran into the junction's doorway | Rails off the faces; the services stop short of the doorway and turn into the wall |
| Endurance, command module | The flight screens and switch panels were tilted to face the desk, not the crew | Turned back toward the seats |
| NASA, pathology lab | The BIOHAZARD sign hung across the top of the doorway | Raised above the door head |
| Heads-up display | Seated by a script (or loaded into a seat), the location and gravity readout kept showing where the body had been, not the seat | It follows the seat |

Not bugs, on inspection: the orange pipe in the reactor hall that seemed to run through the stairs passes 28 cm in
front of them; most ray-audit candidates were railings, tanks, crew members and thin details seen edge-on.

**Result.** The placement audit of the five rebuilt interiors reports **no issues**:

| Interior | Services | Rails | Stairs | Signs | Screens | Walls | Issues |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Halcyon | 113 | 22 | 3 | 21 | 62 | 43 | 0 |
| Halcyon engine rooms | 120 | 34 | 4 | 5 | 6 | 15 | 0 |
| Meridian platform | 42 | 2 | 0 | 11 | 14 | 19 | 0 |
| Endurance | 233 | 0 | 0 | 0 | 29 | 0 | 0 |
| NASA complex | 23 | 0 | 0 | 35 | 46 | 55 | 0 |

**Ray audit of the Halcyon and her engine rooms**, the same audit before and after (twelve directions at 0.35, 1.0
and 1.65 m from every floor spot reachable on foot on a 0.7 m grid; the counts are 0.6 m cells with at least one
finding):

| | Rays | Floor spots | Invisible wall | See-through | Walk-through | Hole into space |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Before Part 11 | 92,196 | 2,561 | 690 | 180 | 242 | 1 |
| After | 91,656 | 2,546 | 675 | 47 | 107 | 0 |

What is left, looked at one by one:

- **Invisible** (675): by design. Railings are drawn as thin posts and tubes but stop you with a solid panel; tanks,
  consoles' knee spaces and the reactor's cage collide as plain cylinders and boxes. The collision added in this part
  (posts, the coolant pipe, the arch's legs) is a box round a round or bevelled shape, so it adds a few.
- **See-through** (47): every one starts at a floor spot within a few centimetres of a wall, a frame or a wall-side
  cabinet in the hibernation bay, the spine and engineering, where a 0.6 m-wide body cannot stand, so the ray begins
  inside the object and sees its inside. Six more come from a desk top in engineering that the audit's flood fill
  climbed onto (it allows 0.55 m steps; the player's is 0.38 m).
- **Walk-through** (107): small things a body brushes rather than walks into: the reactor face's trim seen edge-on
  from the inspection platform, the domes of engineering's pump tanks and the crown of the medical arch above their
  collision, the gallery's shutter (it moves), screens hung 30 cm off the bridge's rear bulkhead, and the same
  spots against walls as above.

The down rays over both corners of the bridge's flight deck land on the deck, drawn and solid, where before the
fix they fell through to the hall 6 m below.

![The Halcyon's bridge from the dais: the stairwell from the hall, walled, lit and railed](screenshots/p11_bridge_stair.jpg)
![The flight deck from the nose: no bar across it](screenshots/p11_bridge_deck.jpg)
![Beside the dais, starboard: the corner that had no floor, now deck and wall; the seat's headrest on its back](screenshots/p11_bridge_corner.jpg)
![Medical bay: the scanner arch on its legs](screenshots/p11_medical_arch.jpg)
![Reactor hall, lower level: the coolant pipe, the pumps and the catwalk stairs](screenshots/p11_reactor_lower.jpg)
![The pod-bay stair's head: the landing in front of the frame-44 bulkhead, the gate latched open](screenshots/p11_pod_stair.jpg)
![The bay walkway from the stair's foot: all four gates reached](screenshots/p11_pod_walkway.jpg)
![NASA pathology lab: the BIOHAZARD sign above the door](screenshots/p11_nasa_sign.jpg)

### The warp bubble and the bending of space-time

`blender/assets/warp_field.py` builds two meshes with shape keys: the bubble's shell (seed, cruise, two ripple
phases; 25 k triangles) and a sheet of space-time under the ship (York-time warp, sag, two wave phases; 45 k
triangles). The sheet's profile follows the Alcubierre metric's York time θ = v·(x/r)·df/dr with the shape function
f(r) = [tanh(σ(r + R)) − tanh(σ(r − R))] / (2 tanh(σR)): space contracts ahead of the ship and expands behind it.
The game blends the keys with the field's state and draws the stars behind the bubble through its wall as a lens.

**Result** (browser: the warp flight from the staging orbit, chase camera, one frame per game second through each
phase; values are the field state the game reported for the frame):

| Phase | What is seen | Field state |
| --- | --- | --- |
| Charge | The ring emitters lit, the sheet still flat | field 0.7, bubble 0 |
| Engage (13 s) | A flash as the bubble seeds, then the shell swells round the ship; the sheet sinks under the ship and folds into a ridge ahead and a trough behind | bubble 0.19 → 0.94; flash 3.17 → 0 |
| Cruise | Bubble whole, the sheet's waves travelling outward; from the stern and the bridge, the stars behind bent through the bubble wall | bubble 1.0 |
| Drop-out (6 s) | After 6.0 days in the bubble (4.24 ly), 3.0 million km from Lyravia: a second, smaller flash, the shell thins and lets go, the sheet relaxes; the ship coasts on to orbit (17.6 h) | bubble 0.70 → 0.11; flash 2.72 → 1.22 |

No errors in the console (only the software renderer's ReadPixels notices).

![Charge: the ring emitters lit](screenshots/p11_warp_charge.jpg)
![Engage: the bubble seeds](screenshots/p11_warp_engage.jpg)
![End of engage: the bubble round the ship, the sheet folded under it](screenshots/p11_warp_bubble.jpg)
![Cruise: the ring emitters inside the bubble](screenshots/p11_warp_rings.jpg)
![Drop-out at Lyravia](screenshots/p11_warp_dropout.jpg)

### The Asterion worlds from space

`blender/assets/asterion_maps.py` builds one shader-node material per world (Lyravia 797 nodes, Cindervale 433,
Verdantis 670, Nivalith 1,326) and Cycles bakes it into colour (alpha = gloss), cloud deck (alpha = cover) and
relief maps, 4096 × 2048 (loaded when a world fills the view) and 2048 × 1024. While reworking Verdantis this run
found a bug in the node toolkit: it cached vector splits by the Python id of a socket wrapper, and once a wrapper was
garbage-collected its id could be reused, so one field silently read another's components (straight-edged patches
appeared in Verdantis's clouds). The cache is now keyed by the socket's own address and all four worlds were
re-baked.

**Result** (browser: the Halcyon flown round all four worlds by the in-system transfer, looking at each from orbit):

| Transfer | Time | Arrived |
| --- | ---: | --- |
| Nivalith → Lyravia | 63.8 h | 450 km orbit |
| Lyravia → Cindervale | 53.7 h | 400 km orbit |
| Cindervale → Verdantis | 46.2 h | 500 km orbit |
| Verdantis → Nivalith | 71.4 h | 350 km orbit |

No errors. Each world was seen from far off, from close in (the 4096 maps loaded) and from the ship's chase view.

![Lyravia: banded cloud belts, its rings](screenshots/p11_lyravia.jpg)
![Cindervale: storm eddies in the cloud deck over the dark lowlands](screenshots/p11_cindervale.jpg)
![Verdantis: continents, seas, cloud](screenshots/p11_verdantis.jpg)
![Nivalith: ice crossed by fracture lines, a long dark rift](screenshots/p11_nivalith.jpg)

## Not covered, or covered only in part

- **Frame rates on real devices.** No GPU was available; every run used software rendering. Frame rates on phones,
  tablets and desktop graphics cards, and how each quality preset performs on them, have not been measured.
- **Gamepads.** The input layer reads a standard gamepad for walking, flying and the helm, but no physical gamepad was
  connected here, so gamepad play is untested. The pod console, the field actions and the bridge commands are mouse
  and touch only.
- **Real-time limits.** The pods' two-minute limits are measured in game time at 60 steps a second. On a device that
  cannot hold 60 frames a second the game slows down rather than skipping, so the same flight takes longer in wall time.
- **One pod in flight at a time.** The registry, the bay and the saves handle four pods in any state, but only one pod
  flight is simulated at once. The crew stay aboard the ship: MONITOR SURFACE CREW shows the pods' occupants (the
  commander). RECALL POD flies an unmanned pod's return unseen, docking about 95 seconds later.
- **Saves at rest only.** No save during a launch, a flight, a warp crossing or a pod sortie (the game says why), and
  loading restarts the page.
- **Comparison with the reference images** (tests D, J, K, L, N) is a visual judgement made from the screenshots; there
  is no automated image comparison.
- **Sound** is synthesised in the browser (no recordings); the spoken alerts use the browser's speech voice, which
  differs by device. Whether the mix sounds right is a matter of listening, which a headless run cannot do; the runs
  check that every sound renders, the routing, the vacuum filtering and the category volumes.
- **Two crashed runs.** The headless renderer process crashed twice: once after 22 minutes of continuous software
  rendering (test H's run, after its results were logged) and once when two browsers ran at the same time and the
  container ran out of memory (the system reported the kill). The memory probe above found no growth, so no leak is
  known; a long session on a real device has not been tried.

