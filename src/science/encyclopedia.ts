import { ASTERION, asterionHZ, G_EARTH, type PlanetDef } from '../space/Asterion';
import { ENDURANCE } from '../space/Endurance';
import { MILLER_DILATION } from '../space/Relativity';

/*
 * The science database (Part 2 directive, section 33: "science logs must distinguish directly observed facts,
 * estimates, fictional models and speculative advanced physics"; section 36: "new science encyclopedia, accurate
 * display labels").
 *
 * Every statement carries its basis, shown as a label beside it in the game:
 *   observed     measured in the real world, or physics confirmed by experiment
 *   estimate     a calculation or a best estimate (real-world, or worked out from the game's own numbers)
 *   fiction      invented for this game (the Asterion system, its worlds and animals, the ships)
 *   speculative  proposed in research or theory, never demonstrated (warp fields, field gravity, hibernation)
 *
 * The planets' pages are built from the one data file that defines them (space/Asterion.ts), so a value shown here is
 * the value the game flies with.
 */

export type Basis = 'observed' | 'estimate' | 'fiction' | 'speculative';

export const BASIS: Record<Basis, { label: string; note: string }> = {
  observed: { label: 'Observed', note: 'Measured in the real world, or physics confirmed by experiment.' },
  estimate: { label: 'Estimate', note: 'A calculation or best estimate: from real data, or worked out from the game\'s own numbers.' },
  fiction: { label: 'Fiction', note: 'Invented for this game. Consistent within the game, not a fact about the real universe.' },
  speculative: { label: 'Speculative', note: 'Proposed in research or theory but never demonstrated. No one knows how to build it.' },
};

export interface Claim { b: Basis; t: string }
export interface Article {
  id: string;
  group: string;
  title: string;
  /** one line under the title */
  sub: string;
  /** where the subject is met in the game */
  where: string;
  claims: Claim[];
  /** published sources a reader can look up (no links needed in game) */
  sources?: string[];
}

export const GROUPS: [string, string][] = [
  ['stars', 'Stars and distances'],
  ['worlds', 'The Asterion worlds'],
  ['ships', 'Ships and propulsion'],
  ['aboard', 'Living aboard'],
  ['relativity', 'Gravity, time and the Gargantua system'],
  ['life', 'Life and the survey'],
];

const O = (t: string): Claim => ({ b: 'observed', t });
const E = (t: string): Claim => ({ b: 'estimate', t });
const F = (t: string): Claim => ({ b: 'fiction', t });
const S = (t: string): Claim => ({ b: 'speculative', t });

const LY_KM = 9.4607304725808e12;
/** years to cover the Asterion distance at a steady speed (km/s) */
const yearsAt = (kms: number) => (ASTERION.distanceLy * LY_KM) / kms / (365.25 * 86400);
const round = (x: number, to: number) => Math.round(x / to) * to;
const fmt = (x: number) => x.toLocaleString('en-US').replace(/,/g, ' ');

const [A, B] = ASTERION.stars;
/** the widest the two stars can appear apart in a world's sky (degrees) */
const maxSep = (p: PlanetDef) => (Math.atan(ASTERION.binary.separationAu / p.a) * 180) / Math.PI;
/** the binary's own critical orbit radius, as a multiple of the pair's separation (Holman and Wiegert 1999, equal-ish masses, circular) */
const STABLE_X = 2.4;

/** analogues in the real Solar System and the research, for each world (all real) */
const ANALOGUE: Record<string, Claim[]> = {
  lyravia: [
    O('Saturn\'s north pole carries a six-sided jet stream, the hexagon, seen by Voyager and followed by Cassini for thirteen years. Lyravia\'s octagonal polar vortex is a fictional cousin of it.'),
    O('Rings are not only for giant planets: the dwarf planets Haumea and Quaoar and the small body Chariklo have rings, found from the way they dim stars passing behind them.'),
    O('Galileo, flying past the Earth in 1990, read oxygen and methane together in our air, far out of chemical balance: the pairing astronomers now treat as a strong sign of life.'),
    S('Plants under red-dwarf light might use pigments that absorb in the near-infrared, where such stars are brightest. It is a research proposal; no such plant is known. Lyravia\'s 700-900 nm pigments follow the idea.'),
  ],
  cindervale: [
    O('Venus is wrapped in clouds of sulphuric-acid droplets made from sulphur dioxide by sunlight. Cindervale\'s white sulphate haze is modelled on the same chemistry, thinner.'),
    O('Salts lower the freezing point and raise the boiling point of water: chloride and perchlorate brines are found on Mars and in Antarctic ponds that stay liquid far below 0 °C.'),
    E('A day of 86 hours lets the ground heat and cool much further than on the Earth: the large day-night range of the game follows from that.'),
  ],
  verdantis: [
    O('Titan, Saturn\'s largest moon, has a nitrogen air 1.5 times as dense as the Earth\'s: thick atmospheres on smaller worlds are real.'),
    E('With 2.3 bar of air, 4 % carbon dioxide and humid air, the greenhouse effect warms the surface far above the equilibrium temperature; the game\'s 18-42 °C range is within what such an air could give.'),
    F('A world of plants with no animals at all is a choice of this story: on the Earth, land plants and the first land animals appeared within a few tens of millions of years of each other.'),
  ],
  nivalith: [
    O('Saturn\'s moon Enceladus vents plumes of water ice from warm fractures near its south pole (Cassini, 2005). Nivalith\'s geothermal vents and Thermal Halo borrow from it.'),
    O('Auroras need a magnetic field and charged particles from the star: they are seen on the Earth, Jupiter, Saturn, Uranus and Neptune. Red dwarfs flare often, so a magnetised world near one would have strong auroras.'),
    O('At −160 °C water ice is as hard as rock and glass-like silica keeps its edges for ages: the cold glaciers and black glass fields are physically sound.'),
  ],
};

function planetArticle(p: PlanetDef): Article {
  const gCalc = (G_EARTH * p.mass) / (p.radius * p.radius);
  return {
    id: p.id, group: 'worlds', title: p.name, sub: `Planet ${p.index} of ${ASTERION.planets.length} · ${p.a} AU · ${p.fauna ? p.faunaNote.toLowerCase() : 'no fauna'}`,
    where: 'Helm computer, Asterion page; the orbital survey; the surface (pods from the Halcyon\'s bay)',
    claims: [
      F(`${p.name}, its name, its landscapes and everything on it are invented for this game.`),
      F(`Radius ${p.radius} × the Earth's, mass ${p.mass} × the Earth's; a ${p.period}-day year ${p.a} AU from the pair's centre of mass; a ${p.dayHours}-hour day; axial tilt ${p.tilt}°.`),
      E(`Surface gravity ${p.gravity.toFixed(2)} m/s² (${(p.gravity / G_EARTH).toFixed(2)} g): what that mass and radius give (g = GM/R² works out at ${gCalc.toFixed(2)} m/s²). The game uses it for walking, the pods and the orbits.`),
      E(`Equilibrium temperature about ${p.teq} K (${p.teq - 273} °C) from the two stars' light and a Bond albedo of ${p.albedo}; the air's greenhouse effect sets the surface range ${p.temp[0]} to ${p.temp[1]} °C.`),
      F(`Air: ${p.atmosphere}, ${p.pressure} bar at the surface. ${p.climate}.`),
      F(`Ground: ${p.crust}.`),
      F(`Sky: ${p.sky}.`),
      E(`The two stars are never more than ${maxSep(p).toFixed(0)}° apart in its sky (their separation, ${ASTERION.binary.separationAu} AU, seen from ${p.a} AU).`),
      F(`Magnetic field about ${p.magnetic} µT at the surface; a quiet-star radiation dose of about ${p.radiation} mSv a day, more during flares.`),
      F(p.fauna ? `${p.faunaNote}: original designs for this game (see the field codex).` : `${p.faunaNote}: the survey found no animal life.`),
      F(`Landing zones: ${p.landing.join(', ')}.`),
      ...(ANALOGUE[p.id] ?? []),
    ],
  };
}

export function articles(): Article[] {
  const hz = asterionHZ(), hzInner = hz.inner, hzOuter = hz.outer;
  const ringOmega = (ENDURANCE.spinRpm * 2 * Math.PI) / 60, ringG = ringOmega * ringOmega * ENDURANCE.ringR;
  return [
    {
      id: 'distance', group: 'stars', title: 'Four point two four light-years', sub: 'The distance to the nearest stars, and to Asterion',
      where: 'Platform briefing; helm computer; warp route page',
      claims: [
        O('Proxima Centauri, the nearest star to the Sun, is 4.24 light-years away; Alpha Centauri A and B, the pair it circles, are 4.37 light-years away. Barnard\'s Star is next, at about 6 light-years.'),
        O('A light-year is the distance light travels in a year, about 9.46 million million kilometres. Light from 4.24 light-years away left its star 4.24 years ago, and a radio message takes as long each way.'),
        F(`The Asterion binary system is placed at the same distance, ${ASTERION.distanceLy} light-years, in the southern constellation Ara. No such star is known there: in reality nothing but the Alpha Centauri system lies that close.`),
        E(`At Voyager 1's speed of about 17 km/s the crossing would take about ${fmt(round(yearsAt(17), 100))} years; at the record speed of the Parker Solar Probe near the Sun, about 192 km/s, about ${fmt(round(yearsAt(192), 100))} years.`),
        O('TRAPPIST-1, with its seven Earth-sized planets, is a different, real system about 40 light-years away. It is not Asterion.'),
        O('Nothing has ever been measured to travel faster than light in a vacuum.'),
      ],
      sources: ['NASA Science: "Our nearest celestial neighbor: an exotic 3-star system"', 'NASA Webb science explainer: TRAPPIST-1'],
    },
    {
      id: 'reddwarfs', group: 'stars', title: 'Red dwarfs', sub: 'The commonest stars, and the two suns of Asterion',
      where: 'The system map; every Asterion sky',
      claims: [
        E('Red dwarfs (spectral type M) make up roughly three quarters of the stars in the Milky Way. They are cool, small and faint; none can be seen from the Earth with the naked eye.'),
        O('Red dwarfs flare: Proxima Centauri has been seen to brighten many times over in minutes. The flares bring bursts of ultraviolet light and charged particles.'),
        E('Their habitable zones are close in, a few hundredths to a few tenths of an AU, where the star\'s tides may lock a planet\'s rotation so one face always points at it.'),
        E('A red dwarf burns its fuel so slowly that it should shine for hundreds of billions to trillions of years.'),
        F(`Asterion A (${A.spectral}, ${A.mass} solar masses, ${A.radius} solar radii, ${A.teff} K, ${A.lum} × the Sun's luminosity) and Asterion B (${B.spectral}, ${B.mass} solar masses, ${B.radius} solar radii, ${B.teff} K, ${B.lum} × the Sun's) are invented; their values follow the relations between mass, size and brightness seen in real red dwarfs.`),
        E(`Their combined light puts the pair's habitable zone at about ${hzInner.toFixed(3)} to ${hzOuter.toFixed(3)} AU.`),
        F('The game\'s Asterion worlds rotate in hours to days rather than being tidally locked: a choice of the story.'),
      ],
    },
    {
      id: 'binary', group: 'stars', title: 'Planets of two suns', sub: 'Circumbinary orbits',
      where: 'The system map; the double shadows on the surfaces',
      claims: [
        O('Planets that orbit both stars of a binary are real: Kepler-16b, found in 2011, was the first known; a dozen or so more have been found since.'),
        E(`A planet's orbit round a close pair stays stable only well outside the pair, roughly ${STABLE_X} to 4 times their separation, depending on the masses and the orbit's shape (Holman and Wiegert, 1999).`),
        F(`Asterion A and B are ${ASTERION.binary.separationAu} AU apart and circle each other every ${ASTERION.binary.periodDays} days; all four planets orbit outside ${(STABLE_X * ASTERION.binary.separationAu).toFixed(3)} AU, the innermost at ${Math.min(...ASTERION.planets.map((p) => p.a))} AU.`),
        E('On such a world each star casts its own shadow, of its own colour, and the two shadows swing round each other as the stars do.'),
      ],
    },
    ...ASTERION.planets.map(planetArticle),
    {
      id: 'warp', group: 'ships', title: 'The warp drive', sub: 'An Alcubierre-style field: speculative physics',
      where: 'The Halcyon\'s field rings, engine rooms and helm (Warp field page)',
      claims: [
        S('In 1994 Miguel Alcubierre wrote down a space-time allowed by Einstein\'s equations in which space contracts ahead of a region and expands behind it, carrying that region along faster than light as seen from outside, while the ship inside is at rest in free fall.'),
        S('It needs negative energy density ("exotic matter") in bulk. No known material or field provides it, and no one knows how to make or shape such a field.'),
        O('Quantum physics does allow tiny negative energy densities: the Casimir effect between metal plates a fraction of a micrometre apart has been measured since 1997. It is many, many orders of magnitude too small to matter here.'),
        E('The first energy estimates for a ship-sized bubble exceeded all the mass-energy in the observable universe; later reshaped bubbles lowered them by many orders of magnitude, still far beyond anything that could be built.'),
        S('A faster-than-light bubble raises unsolved problems: travel back in time (causality), a crew unable to signal the front of its own bubble, and radiation piling up at the edges.'),
        O('Einstein\'s general relativity itself is tested to high precision: satellite clocks of the GPS run 38 microseconds a day fast against the ground, gravitational waves were detected in 2015, and starlight bends round the Sun.'),
        F('The Halcyon\'s warp factor scale, the field\'s charge, symmetry and stability, and the effective speeds on the helm are a game model with a consistent envelope, not physics. In this fiction no time dilation separates the ship\'s clock from the Earth\'s during the crossing.'),
        F('Warp is inhibited while berthed, with the dorsal airlock open, with a pod away, close to the platform or low over a world: the game\'s safety rules.'),
      ],
      sources: ['NASA Ames: "interesting fact of the month" on the Alcubierre concept (2023)', 'Alcubierre, M. (1994), Classical and Quantum Gravity 11, L73'],
    },
    {
      id: 'conventional', group: 'ships', title: 'Rockets, the Ranger and the fusion torch', sub: 'Real orbits, fictional engines',
      where: 'The Ranger, the Halcyon\'s transfers between the worlds, the pods',
      claims: [
        O('Every burn in the game obeys the rocket equation: the change of speed equals the exhaust speed times the natural logarithm of the mass before over the mass after.'),
        O('Orbits, transfers, rendezvous and entries are flown as real orbital mechanics, with each world\'s gravity and air.'),
        O('No fusion rocket has flown. Electric thrusters on today\'s spacecraft push with a fraction of a newton.'),
        E('Holding a third of a g for days needs an exhaust speed of the order of a thousand kilometres a second and about 1.5 gigawatts of jet power for every tonne of ship.'),
        F('The Halcyon\'s 0.3 g torch for transfers between the Asterion worlds, and the high-exhaust-speed drives of the Ranger and the pods, are game assumptions that make the trips playable.'),
      ],
    },
    {
      id: 'pods', group: 'ships', title: 'The landing pods', sub: 'Four reusable pods: POD 01 to POD 04',
      where: 'The Halcyon\'s pod bay; the pod computer',
      claims: [
        F('The pods, their cabins, consoles and stations in the bay are designed for this game from the references.'),
        F('A 9.4-tonne pod carries a fictional high-exhaust-speed drive, which is what lets it land on a world of about 1 g and climb back to orbit on 3 tonnes of propellant.'),
        E('The descent (deorbit, belly-first entry, powered braking, touchdown) and the climb back are flown as physics from a low parking orbit; with that drive both fit within two minutes of real time.'),
        F('The exact ten-second countdown, the bay doors and the docking claws are the game\'s procedure.'),
      ],
    },
    {
      id: 'gravity', group: 'aboard', title: 'Gravity aboard', sub: 'Spin on the Endurance, field coils on the Halcyon',
      where: 'The Endurance ring; the Halcyon\'s decks; the dorsal airlock shaft',
      claims: [
        O('A spinning ring pushes its floor against your feet: the acceleration is the spin rate squared times the radius (a = ω²r). It is ordinary mechanics, used in the game for the Endurance.'),
        E(`The Endurance's ring, ${ENDURANCE.ringR} m in radius at ${ENDURANCE.spinRpm} turns a minute, gives about ${ringG.toFixed(1)} m/s² (${(ringG / G_EARTH).toFixed(2)} g) at the outer floor, less nearer the hub.`),
        E('Studies suggest most people can adapt to about four turns a minute; faster spins make turning the head disorienting (Coriolis effects).'),
        O('Weightlessness in orbit is free fall, not an absence of gravity: the ship and the crew fall round the planet together.'),
        S('The Halcyon\'s deck gravity comes from her field coils: the same speculative technology as the drive. Nothing like it is known.'),
      ],
    },
    {
      id: 'cryo', group: 'aboard', title: 'Hypersleep', sub: 'Long sleep in the cryo capsules',
      where: 'The Endurance\'s cryo lab; the Halcyon\'s cryo capsules',
      claims: [
        O('Medicine cools patients a few degrees (therapeutic hypothermia) for hours to days to protect the brain and heart.'),
        O('Some animals hibernate for months: the Arctic ground squirrel lets its body fall below 0 °C.'),
        S('Putting people into torpor for months or years, safely, is a research idea; it has never been done.'),
        F('The capsules, the sleep and the waking in the game are fiction.'),
      ],
    },
    {
      id: 'sound', group: 'aboard', title: 'Sound in a vacuum', sub: 'Why space is silent in the game',
      where: 'Every airless place: the Moon, space walks, Nivalith\'s thin air',
      claims: [
        O('Sound needs something to travel through. In a vacuum there is none, so explosions and engines outside are silent.'),
        O('Sound travels through solids: a suited astronaut hears tools and footsteps through the boots and the suit when touching the structure.'),
        E('In thin air sound is weaker and loses its high notes; on Nivalith (0.08 bar) the wind is a muffled whisper.'),
        F('The game\'s choice: in vacuum it filters everything heard to what reaches your helmet and the structure you touch, with your own breathing and radio clear.'),
      ],
    },
    {
      id: 'dilation', group: 'relativity', title: 'Time dilation', sub: 'Clocks deep in gravity run slow',
      where: 'The mission clocks; the Gargantua system; Miller\'s world',
      claims: [
        O('Clocks deeper in a gravity field run slower: it is measured on the Earth between floors of a building, and GPS satellite clocks have to be corrected for it every day.'),
        E(`Miller's world, where one hour is seven years away from it, needs a slowing of about ${fmt(Math.round(MILLER_DILATION))} times. It is only possible in an orbit close to a black hole spinning almost as fast as allowed, as worked out by Kip Thorne for the film.`),
        F('Gargantua, its disk and its planets come from the film\'s story; the game draws the black hole by tracing light through the curved space-time of a spinning black hole.'),
      ],
    },
    {
      id: 'wormhole', group: 'relativity', title: 'The wormhole', sub: 'A tunnel near Saturn',
      where: 'The Saturn system; the traversal',
      claims: [
        S('General relativity allows space-time tunnels, but one held open for people to pass needs exotic matter, like the warp drive (Morris and Thorne, 1988).'),
        O('No wormhole has ever been detected.'),
        F('The wormhole near Saturn and its placement by unknown builders are the story\'s.'),
      ],
    },
    {
      id: 'life', group: 'life', title: 'Life beyond the Earth', sub: 'What is known, and what the game imagines',
      where: 'The field codex; the scanners; Lyravia\'s six species; the Miller, Mars and Jupiter species',
      claims: [
        O('No life of any kind is known beyond the Earth.'),
        F('Every species in the game is an original design for it. Their masses, sizes and behaviours are design values.'),
        E('Animals evolve to the world they live on: under a heavier gravity or thinner air, bodies, legs and lungs would differ from the Earth\'s. The game\'s designs follow that loosely.'),
        F('The scans, sightings and photographs you record are kept in the field codex and the survey log, and in your saves.'),
      ],
    },
    {
      id: 'survey', group: 'life', title: 'How to read the survey', sub: 'The labels on scans, logs and readouts',
      where: 'The scanner cards; the survey log; the helm and pod computers',
      claims: [
        O('Observed: measured in the real world, or physics confirmed by experiment.'),
        E('Estimate: a calculation or best estimate. In the game, values worked out from its own numbers (a world\'s gravity from its mass and radius) are estimates.'),
        F('Fiction: invented for this game. The Asterion stars, worlds, animals and ships are fiction, kept consistent with each other.'),
        S('Speculative: proposed in research or theory but never demonstrated, like the warp field, the field-coil gravity and long human hibernation.'),
        F('Readings from a scanner in the game (what a rock is made of, how big an animal is) are the game\'s values for its fictional worlds, shown as measurements.'),
      ],
    },
  ];
}
