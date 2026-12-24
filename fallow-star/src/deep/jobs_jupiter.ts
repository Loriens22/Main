import type { World } from './jobtypes';
/** Washing day over Jupiter. Nan Fairweather forecasts lying down; at two and a half times her weight there is no other way to do it */
const K = (y: number) => 165 * Math.pow(.62 * Math.exp(-y / 1450), .31) - 273;
export const JUPITER_WORLD: World = {
  id: 'jupiter', title: 'The Washing Line', craft: 'swift', craftName: 'SWIFT', guide: 'Nan', who: 'Nan Fairweather', coin: 'buttons', ratings: [2.4, 4.2, 7.6, 13, 24], strain: 'pressure', base: 'the gangway', tapeName: 'Forecasts', scrap: 70, bits: ['button', 3, 'Buttons'],
  fmt: v => `${v.toFixed(1)} bar`, gauge: (v, r, y) => [v.toFixed(1), `bar of ${r}, ${Math.round(K(y))} °C`],
  fates: { mangle: 'Mangled', boil: 'Boiled', iron: 'Ironed', bolt: 'Struck', glove: 'Folded', rock: 'Wrecked' },
  odds: [['Fell out of a pocket', 'Three crates.'], ['Look again', 'Both of these.'], ['Two ears', 'Two instruments.']],
  tools: { flash: ['Flashbulb', 'x'], thumper: ['Carpet beater', 'x'], arc: ['Static rod', 'x'], spike: ['Darning needle', 'x'], lance: ['Steam', 'x'], decoy: ['Clothes moth', 'x'], last: ['Starch', 'x'] },
  ups: [{ k: 'cell', name: 'Battery', what: ['100 units', '150 units, charges faster', '220 units, charges faster still'], cost: [0, 110, 260] }, { k: 'screw', name: 'Fans', what: ['Linen', 'Doped linen, a fifth quicker', 'Silk: quicker, and much quieter'], cost: [0, 120, 280] }, { k: 'lamp', name: 'Lamps', what: ['Two landing lamps', 'Brighter, a wider cone', 'You can see rain in it before it is rain'], cost: [0, 90, 220] }, { k: 'sonar', name: 'Sounder', what: ['To 140 m', 'To 240 m, and shows what is alive', 'To 360 m, and shows what is awake'], cost: [0, 100, 240] }, { k: 'plate', name: 'Canvas', what: ['Patched', 'Blows cost a quarter less', 'Blows cost half'], cost: [0, 130, 320] }, { k: 'arm', name: 'Arm', what: ['One careful claw', 'Darns the canvas on the way, slowly', 'Darns faster and never drops a sample'], cost: [0, 90, 200] }],
  lines: { hurt: ['That was canvas.'], strain: ['Too deep.'], eaten: ['x'], crushed: ['x'], low: ['Charge.'], calm: ['It has lost interest.'], dock: ['Mind the step.'], wx1: ['It looks like rain.'], wx3: ['Rain.'], wx4: ['Clearing.'], boil: ['That is hot.'], iron: ['That is an iron.'], struck: ['That was lightning.'] },
  tapes: [], jobs: [],
};
