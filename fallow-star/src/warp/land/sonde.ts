/** The air over the marsh as the balloon finds it. `top`: where the mist ends, metres over the water; `day` 0 at night, 1 at noon */
export const airAt = (h: number, top: number, day: number) => {
  const s = (a: number, b: number) => { const k = Math.min(1, Math.max(0, (h - a) / (b - a))); return k * k * (3 - 2 * k); }, lid = 4.2 + 1.6 * day;
  return { t: 23.4 + 1.6 * day - .011 * Math.min(h, top) + lid * s(top - 4, top + 26) - .0077 * Math.max(0, h - top - 26) + .22 * Math.sin(h / 9.3) * s(top, top + 60), w: 99 - 38 * s(top - 3, top + 30) - 9 * s(140, 420) + 1.6 * Math.sin(h / 17) * s(top, top + 60) };
};
export const TOP = 410;
/** both curves over height, drawn up to `upto` */
export function profile(x: CanvasRenderingContext2D, X: number, Y: number, w: number, h: number, top: number, day: number, upto: number, c: { a: string; b: string; g: string; m: string; f: number }) {
  x.fillStyle = c.m; const ym = Y + h - top / TOP * h; x.fillRect(X, ym, w, Y + h - ym); x.strokeStyle = c.g; x.lineWidth = 1; x.fillStyle = c.g; x.font = `500 ${c.f}px "Saira Condensed"`; for (let i = 0; i <= 4; i++) { const y = Y + h - i * 100 / TOP * h; x.beginPath(); x.moveTo(X, y); x.lineTo(X + w, y); x.stroke(); if (i) x.fillText(`${i * 100} m`, X + 3, y - 3); }
  x.lineWidth = 2; for (const k of [0, 1]) { x.strokeStyle = k ? c.b : c.a; x.beginPath(); for (let q = 0; q <= upto; q += 4) { const v = airAt(q, top, day), u = k ? (Math.min(v.w, 100) - 45) / 57 : (v.t - 20) / 12, px = X + w * Math.min(1, Math.max(0, u)), py = Y + h - q / TOP * h; if (q) x.lineTo(px, py); else x.moveTo(px, py); } x.stroke(); }
}
