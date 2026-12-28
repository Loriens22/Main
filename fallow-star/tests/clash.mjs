// Walks through the landing of SOLSTICE in AURELIA in steps of a tenth of a second and looks for anything that touches what it should not.
import * as B from '../src/helion/berth.ts';
const under = []; const hy = Math.hypot, R = Math.PI / 180, bad = new Map(); let least = new Map();
const near = (n, d, s, want = .3) => { if (!least.has(n) || d < least.get(n)[0]) least.set(n, [d, s]); if (d < want) bad.set(n, 1); };
// distance between a bar (two ends, radius) and a point
const seg = (p, a, b) => { const u = b.map((x, i) => x - a[i]), l = u.reduce((q, x) => q + x * x, 0), t = Math.min(1, Math.max(0, u.reduce((q, x, i) => q + x * (p[i] - a[i]), 0) / l)); return hy(...p.map((x, i) => x - a[i] - u[i] * t)); };
const seg2 = (a, b, c, d) => { let m = 1e9; for (let i = 0; i <= 12; i++) m = Math.min(m, seg(a.map((x, k) => x + (b[k] - x) * i / 12), c, d)); return m; };
const D = (a, r, y) => [r * Math.cos(a), y, -r * Math.sin(a)];
for (let q = 0; q < 4; q++) for (let s = 0; s < B.T.drum; s += .1) {
  const y = B.shipY(s), g = B.carriageY(s), f0 = q * Math.PI / 2;
  for (let i = 0; i < 3; i++) for (let j = 0; j < 6; j++) {
    const w = B.washAt(i, j, q, s), a = B.ARMS[j] * R, ya = B.ARCHY[i] + B.WOFF, c = Math.cos(w.tilt), t = Math.sin(w.tilt), at = x => D(a, B.WM - x * c, ya + x * t), S = at(-18), E = at(1.2), W = at(w.e + 1);
    for (const [P, Q, r] of [[S, E, 1.4], [E, W, 1.1], [W, D(a, w.W - 3, ya + w.dw), .9]]) for (let k = 0; k <= 10; k++) { const p = P.map((x, n) => x + (Q[n] - x) * k / 10), z = p[1] - y; near(`washing arm ${i} hull`, hy(p[0], p[2]) - r - B.hullR(z, a - f0 - Math.PI / 2, 1.5), s, 2);
      const rr = hy(p[0], p[2]); for (const h of B.HOOPS) { const dz = Math.abs(p[1] - (y + h)); if (rr > 46.5 - r && rr < 55 + r) near(`washing arm ${i} hoop`, dz - 6 - r, s); const dg = Math.abs(p[1] - (g + h)); if (rr > 54 - r && rr < 61 + r) near(`washing arm ${i} carriage`, dg - 4.5 - r, s); }
      // the eight long bars of the cage while it stands still
      const z0 = p[1] - y; if (z0 > -38 && z0 < 47 && rr > 49 - r && rr < 53 + r) { const an = ((Math.atan2(-p[2], p[0]) - f0 - B.spinK(s) * .8) / R + 3600) % 45; near(`washing arm ${i} long bar`, Math.min(Math.abs(an - 22.5), 45 - Math.abs(an - 22.5)) * R * 51 - 2 - r, s); } }
  }
}
// the capture arms: folded while the rings pass, on the way in and when the cage goes back
for (let d = 260; d > 0; d -= .5) for (const h of B.HOOPS) { const a = B.capA(-5.5 + 0 * d), z = h - d; const w = armR(a); near('folded arm, coming in', w - ringR(z), -d); }
function armR(a) { const q = B.armAt(a), E = [46 + 22 * Math.cos(q.t[0]), 22 * Math.sin(q.t[0]), 0], S = [46, 0, 0], W = q.w, G = [W[0] + 3.4 * Math.cos(q.t[2]), W[1] + 3.4 * Math.sin(q.t[2]), 0]; return Math.min(seg([0, 0, 0], S, E) - 1.6, seg([0, 0, 0], E, W) - 1.3, seg([0, 0, 0], W, G) - 2.6); }
function ringR(z) { let m = 0; for (let b = 0; b < 8; b++) m = Math.max(m, B.hullR(z, b * Math.PI / 4, 4)); return m; }
for (let s = B.T.free; s < B.T.fall + 1; s += .05) for (const h of B.HOOPS) { const z = B.cageY(s) + h - B.shipY(s); const a = B.capA(s); if (a > 1) { const W = B.armAt(a).w; if (a < 1.9) near('pad coming off the hull', hy(W[0], W[1]) - 3.85 - ringR3(z), s, 0); } else near('arm of the cage, going back', armR(a) - ringR2(z), s); }
function ringR3(z) { return Math.max(B.hullR(z, Math.PI / 2, 1), B.hullR(z, -Math.PI / 2, 1)); }
function ringR2(z) { return Math.max(B.hullR(z, Math.PI / 2, 4), B.hullR(z, -Math.PI / 2, 4), B.hullR(z, Math.PI / 4, 4), B.hullR(z, -Math.PI / 4, 4)); }
// contact: the pads sit on the hull and not in it
{ const w = B.armAt(2).w; console.log('pad to hull at contact', (hy(w[0], w[1]) - 3.85 - 9.8).toFixed(3)); }
// from the drum down to the berth: ship against drum, rails, ties, quay
for (let s = B.T.fall; s <= B.END; s += .1) {
  const p = B.ship(s), l = B.lam(s), P = B.path(l);
  for (let z = -80; z <= 86; z += 2) for (let b = 0; b < 8; b++) { const r = B.hullR(z, b * Math.PI / 4), x = r * Math.cos(b * Math.PI / 4), up = r * Math.sin(b * Math.PI / 4), Rr = p.r - up, Y = p.y + z; if (!r) continue;
    if (Rr < 170) { near('drum, closed end', Y - 3975, s); near('drum, outer end', 4296 - Y, s); near('gate', 66 - 8 - Math.abs(x) , s); }
    // the carriage rails stand at the sides; what lies between them under the ship
    const dr = Rr - P.r, dy = Y - P.y, down = dr * P.dr + dy * P.dy; if (down > 0) under[Math.round(l / R)] = Math.max(under[Math.round(l / R)] || 0, down); if (l > 83 * R) near('ties close under the rails', 51.5 - down, s); else if (l > 7 * R) near('low ties', 77.5 - down, s);
    const h = 4600 - hy(Rr, x), n = Y; if (n < 288) { near('floor of the berth', h + 37.5, s); near('walls of the berth', 44.5 - .9 - Math.abs(x), s); } if (n < 330 && n > 270) near('edge of the band', h + 37.5, s); if (n < 72) near('inner wall', n - 70 - 0 + (h > 0 ? 60 : 0), s, .3);
    if (s < B.T.land - 1.2) for (const c of [175 - 37.5, 175 + 46.5]) if (Math.abs(n - c) < 5.5 && Math.abs(x) < 13 && n < 280) near('cradles, folded', h - (B.cradle(s).z[2] + 17.8), s);
  }
}
{ const c = B.cradle(B.END), a = c.a, x = 5.2 + 4.3 * Math.cos(a) - 1.32 * Math.sin(a), z = c.z[2] + 16.4 + 4.3 * Math.sin(a) + 1.32 * Math.cos(a); console.log('cushion to hull', (hy(x, z - 16) - 9.86).toFixed(3), 'lengths left in each other', c.z.map((v, i) => i ? (c.z[i - 1] + 16.4 - v).toFixed(1) : (B.PIT + 13.4 - v).toFixed(1)).join(' ')); }
console.log(Object.entries(B.T).map(([k, v]) => k + ' ' + v.toFixed(1)).join('  '), ' spin', B.SPIN0.toFixed(1), B.SPIN1.toFixed(1));
for (const [n, [d, s]] of [...least].sort((a, b) => a[1][0] - b[1][0])) console.log((bad.has(n) ? 'HIT ' : 'ok  ') + n.padEnd(34), 'least room', d.toFixed(2), 'm at', s.toFixed(1), 's');
if (process.argv[2]) console.log(under.map((x, i) => i % 5 ? '' : i + ':' + x.toFixed(0)).filter(Boolean).join(' '));
process.exitCode = bad.size ? 1 : 0;
