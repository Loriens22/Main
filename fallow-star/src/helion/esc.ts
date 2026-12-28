const A30 = Math.PI / 6;
/** the line of the steps of a moving stair: s along the floor, height */
export function escPath(rise: number) { const fl = 1.3, r = 1.8, n = 4, lo: number[][] = []; for (let i = 0; i <= n; i++) { const x = A30 * i / n; lo.push([fl + r * Math.sin(x), r * (1 - Math.cos(x))]); } const run = 2 * fl + 2 * r * Math.sin(A30) + (rise - 2 * r * (1 - Math.cos(A30))) / Math.tan(A30); return { P: [[0, 0], ...lo, ...lo.map(([s, z]) => [run - s, rise - z]).reverse(), [run, rise]], run }; }
