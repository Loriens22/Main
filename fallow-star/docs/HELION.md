# HELION ARK: the third star system

The plan for the third journey. What is written here is what gets built; what is not built is listed honestly in `TESTING.md`.

**Everything here is an invention of this game**: names, ships, people, animals, buildings, trains, music. The pictures that came with the request are used for their mood, proportions, layering and materials. No logo, face, level, lettering or melody is taken from anywhere.

## 1. The three star systems

| No | Name | Where |
|---|---|---|
| 01 | Solar System | home |
| 02 | Asterion | 4.24 light-years, two red dwarfs, four worlds |
| 03 | **Helion Ark** | 86.0 light-years from Earth by default (`FARS.helion` in `src/space/bodies.ts`), one made star, one made world, two natural worlds |

Thresher and its worlds keep their old place in the lists of PERENNIAL. They belong to the first journey and have no number.

The distance shown before a crossing is worked out from where the ship is, not from Earth.

### Bodies of system 03 (`HELION` in `bodies.ts`, `sys: 'helion'`)

| id | Name | Path | Size | Notes |
|---|---|---|---|---|
| `prime` | HELION PRIME | centre | core 212,000 km, collectors out to 1.9 million km | a fusion core kept burning round a heavy natural remnant of 0.62 solar masses; 0.16 suns of light get out; blue-white, 9,800 K |
| `vespera` | Vespera | 0.31 AU | 6,210 km, 9.2 m/s² | crimson, dangerous |
| `aurelia` | AURELIA SPHERE | 0.40 AU | **5 km radius** | the city |
| `serenara` | Serenara | 0.47 AU | 6,640 km, 9.0 m/s² | ocean on one side, cloud on the other |

Invented and labelled as invented in the ship's encyclopedia: the star, the glass, the field keels, the energy relays, the fold.

## 2. AURELIA SPHERE

### Axes
Habitat axes `H` turn with the city. Origin in the middle, **+Y is the axle and points to the port pole**. A place on the equator at angle θ is `(R cos θ, y, −R sin θ)`; θ grows spinwards. One turn takes 137.5 s (0.436 rpm): 9.6 m/s² on the floor at 4,600 m, truly from turning.

### Shell and structure (pictures 01 and 10)

| Part | Shape |
|---|---|
| Shell | radius 5,000, about 12,000 six-sided panes in frames 1.6 to 4 m deep, a quarter of them closed plates, twelve five-sided nodes. It turns with the city |
| Girdle | the main band: floor radius 4,600, 560 wide, hull below it 120 deep |
| Bough | second band, radius 4,380, 300 wide, half a circle from Arrival (θ 0) to Helix (θ 180), leaning 50° towards the port pole over the side θ 180 … 360 |
| Meridian Arc | the broad white bow of the picture, pole to pole at θ 75, radius 4,860, 380 wide in the middle and pointed at both ends |
| Hoop | thin full circle, radius 4,820, in the plane θ −20 |
| Crescents | four white fins at ±38° latitude |
| Mast | along the axle from −5,000 to +3,900, with nodes |
| Spokes | eight, from the axle to the Girdle and out through the shell to end nodes at 5,350 |
| Knot | the tangle of white platforms round the middle, out to 900 m, with the Axis station |
| Port | at +Y 5,000 … 3,900: outer frames stand still in space, the inner drum turns |
| Outside gear | radiators, thrusters, dishes, power receivers at −Y, inspection drones, small ships |

### Weight
`Field` (`src/helion/field.ts`) answers for any place: which way is down and how hard.
1. Girdle, spokes below 3,000 m, quay: true turning, `ω² × distance from the axle`, outwards.
2. Bough, gardens on spokes, train cabins: *field keels* (invented) turn and top up the pull so that it stands square on the floor. The change from one to the other is spread over at least 60 m, never sudden.
3. Knot: 1.5 m/s², handrails, long jumps.
4. Port drum: none; the ship has her own.

The picture is always drawn standing up: the city is turned round the player (`Ark.stance`), so walking round the band or riding a train that rolls is one smooth movement and "down" never jumps.

### Light
The shell throws the star's light the same way to every street: each place sees the same sun at the same height over its own floor (invented: *despun lattice*). Night is made by closing it. A city day lasts two hours of play by default; the utilities console and the settings can hold any hour. Windows light up by who is at home or at work.

### Ribbons
A ribbon turns street coordinates (`s` along, `n` across, `h` up) into `H` (`src/helion/ribbon.ts`). Everything in the city is placed that way, floors are bent to the true curve, buildings are stiff.

Lanes of the Girdle (n): promenade |n| 262 … 280, blocks −250…−150, −140…−40, 40…140, 150…250, middle −40…40 with park, water and the M1 viaduct (rail at h 16). A cross street every 96.34 m (300 sectors of 1.2°).

## 3. Districts

| | District | Place | Landmark | Rooms that can be entered |
|---|---|---|---|---|
| A | Arrival Commons | Girdle 0 … 5° | the Quay with SOLSTICE in her cradle, terminal with a folded roof | terminal hall, visitor desk, baggage, café *First Cup*, charging bay, station |
| B | Orbital Exchange | Girdle 60° | Exchange Tower with sky bridge, sunken pools (picture 08) | lobby, three office floors, boardroom, sky lounge, restaurant *Long Meridian* |
| C | Prism Galleria | Bough 60° | glass atrium of four levels | twelve shops, food court, tea lounge, cinema of the sky |
| D | Canal Gardens | Girdle 120° | the Long Water, 900 m, round court house (picture 05) | restaurant *Low Water*, boat house, pump house, gallery |
| E | Helix Central | Girdle and Bough 180° | turbine-shaped hall under a fan of blades (pictures 02, 09) | hall, café *Under the Blades*, *Helix Provisions*, information, works, gallery, upper deck, line control, four gardens |
| F | Verdure Terraces | Bough 120° | hexagon terraces with woods and pools | glasshouse, library, school, farm |
| G | Residential Arc | Girdle 240° | courts between tall houses | your own flat, two flats to visit, grocery, clinic, gym, common room |
| H | Civic and Energy Quarter | Girdle 300° | Civic Hall, deck facing the star | hall, control gallery of the power net, museum, robot works |

**Keel Square** (sector 1, picture 08) lies before the bow of SOLSTICE: a round sunken square with planks down into the hull of PATIENCE, the first ship that came here.

**Helix Central as built** (`helion/helix.py`, `helix.json`). Three sectors wide, n within 140 m. Wheel roof of 42 blades round a hub that is open to the sky of the city, eight arms, ring of boards; wall of glass in 42 bays. Ground: hall 156 m across, M1 passes over it. First floor 17.5 m: platforms, galleries, four bridges of 165 m over the plaza to the tops of four terraced gardens. Second floor 35 m: inner and outer deck, platforms for M2 and M3, line control. Four moving stairs and six lifts between the floors. Outside: blue lens pools, sail towers, a double spiral, hexagon terraces (pictures 02 and 09).

Between them the band goes on as real streets with real towers. Their doors say *Residents* or *Staff* and stay shut.

## 4. Aurelia Maglev

| Line | Stops |
|---|---|
| **M1 Equatorial Express**, ring both ways | Arrival Commons, Orbital Exchange, Canal Gardens, Helix Central, Residential Arc, Civic and Energy Quarter |
| **M2 Terrace Connector**, both ways | Arrival Commons, Orchard Walk, Prism Galleria, Verdure Terraces, Helix Central, Weir Row, Residential Arc, then the free span *Skein Bridge* across the inside of the sphere, Prism Galleria, Arrival |
| **M3 Axis Link**, there and back | Civic and Energy Quarter, Energy Observation, Axis, Upper Gardens, Helix Central |

Thirteen stations. Trains of four cars, 24 m each, a hand of clear air under them; top speed 140 m/s on M1, 95 on M2, 60 on M3. Track is a list of curves with true length, a carried frame and a chosen roll; every car sits on it by itself. Speed follows a law with limited jerk. Doors, platform doors, dwell, blocks, countdowns and passengers all read the same train.

## 5. Port (picture 11), landing by itself in 90 to 180 s

SOLSTICE is 166 m long, 72 m across her rings. Mouth: nested octagons 210 × 128 m clear, narrowing to 150 × 104 m.

| s | Step |
|---|---|
| 0 | permission, berth AUR-B07 reserved |
| 4 | warp off, rings locked, bow to the port |
| 34 | corridor of lights, 2,400 m, from 110 to 6 m/s |
| 46 | through the outer frames, two arms with white lamps unfold |
| 56 | soft capture on the four dock points of her cradle beams, never on the rings |
| 64 | carriage takes over, drum turns her with the city |
| 86 | three wash arches: scan, mist, wipe, dry |
| 146 | **the Long Descent**: down the inner rail, through the open middle of the sphere, weight comes slowly |
| 160 | Quay: cradles rise, clamps, power and data |
| 172 | gangway, pressure equal, hatch free |

Going away runs it backwards. A berth belongs to one ship. No warp while anything holds her.

## 6. The 24 collectors (picture 12)
AURELIA GRID 01 … 24: spine 340 m, wheels and dish at one end, stepped cylinder at the other, two twisted fans of 2 × 58 blue slats that fold. They fly on two rings of twelve round the sphere (18 and 26 km), held there by thrusters: a city this light cannot hold anything by gravity, and the console says so. Each has light, angle, shadow, charge, heat, health. What arrives in the city can never be more than what they took in plus what was stored.

## 7. HELION PRIME (picture 13)
White-blue core, three pairs of field arcs, a shell of 40,000 three-sided collectors with torn dark regions, radial booms, thin outer arcs. Ships keep out of 6 million km; the watching orbit is at 9 million.

## 8. People
12,000 citizens, each a number from which name, looks, home, work, habits and the whole day follow (`folk.ts`). Where somebody is at a given moment is worked out, not stored, so nobody has to be simulated far away and nobody changes when looked at twice. Near the player they get bodies: 60 (phone) to 400 (Extreme) at once, drawn in batches with bone textures, three grades of detail. Both numbers are shown in the telemetry.

Seven families of robots: custodian **BRUSH**, porter **MULE**, host **COURTESY**, rigger **ANVIL**, platform **USHER**, aid **LINDEN**, inspector **MOTE**. A task is asked for, given, travelled to, done, checked, finished, and changes something that is really there.

## 9. Vespera (pictures 14, 16 to 18)
Regions: Red Ash Basin (landing), Hollow Field, Ember Galleries, Resonance Vault, Obsidian Throat, Quiet Refuge. Kerathids: Rift Stalker, Sinker, Chorus Warden, Coil Sentinel, Hollow Organism. Nobody is ever shown hurt. Threat can be turned down to nothing.

## 10. Serenara (pictures 15, 19, 20)
Tide side: platform *Halcyon*, research craft *Sandpiper*, Auroral Leviathan. The Stillwater Fold, both ways, no loading picture. Cloud side: Ivory Sea, Rose Horizon, Feather Islands, Luminous Stream, Quiet Haven; Nimbus Hares, Veil Kites, Lumen Puffs.

## 11. The pictures

| Picture | Used for | Script |
|---|---|---|
| 01, 10 | sphere from outside | `helion/shell.py`, `frame.py` |
| 02, 09 | Helix Central, terraces | `helion/helix.py`, `terrace.py` |
| 03 | hull under the bands, towers | `helion/hull.py`, `towers.py` |
| 04 | tubes of the M2 and M3 | `helion/tube.py` |
| 05 | Canal Gardens | `helion/canal.py` |
| 06, 07 | view up to the other side, bridges | `far.ts`, `helion/towers.py` |
| 08 | plaza of the Exchange | `helion/plaza.py` |
| 11 | port | `helion/port.py` |
| 12 | collectors | `helion/grid.py` |
| 13 | made star | `prime.ts`, `helion/prime.py` |
| 14, 15 | globes | `cosmos.ts` |
| 16 to 18 | Vespera | `helion/vesp_*.py` |
| 19, 20 | Serenara | `helion/seren_*.py` |

Picture 10 is described in the request as a repeat of 01 and did not arrive as a file of its own.

## 12. Budgets

| | Extreme | High | Phone |
|---|---|---|---|
| Triangles | 6 M | 3 M | 0.9 M |
| Draw calls | 900 | 600 | 280 |
| People with bodies | 400 | 180 | 60 |
| Robots with bodies | 60 | 36 | 16 |
| Download for the city | 60 MB | 60 MB | 60 MB |
| Citizens in the book | 26,000 | 20,000 | 12,000 |

**Memory.** Pictures nobody has looked at yet are kept as stamps of 32 pixels and come in full at first sight (`assets.ts`, `sweep`). Displays in rooms nobody has entered are not painted. Kits give their lists back as soon as the card has them (`letGoKits`). Under another sun the farm, the base, the ring ship and the yard are put away and fetched again on the way home (`core/attic.ts`): nobody comes out of the field at Earth before they are there. City after jump, page process: 2.4 GB before, 1.5 GB after.

The whole of part three may add 150 MB to the published game. The same amount and more is to be saved on its own older files first. All rules, places, jobs and rides are the same on a phone.

## 13. Order of building
1. System 03 on the chart, star, sphere far away, arrival
2. Sphere outside, collectors
3. Port and landing
4. Frame, weight, light, far city
5. Arrival Commons, Helix Central, M1
6. The other districts, M2, M3
7. Rooms, shops, lifts, stairs that move
8. People, robots
9. Vespera, Kerathids
10. Serenara, Leviathan, Fold, clouds
11. Map, journal, phone, pad, saves, sound
12. Tests T01 to T28, papers, publishing
