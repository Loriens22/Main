import { vnoise } from '../../core/math';

/** ridged multifractal noise 0..1 (sharp crests) */
export function ridged(x: number, y: number, oct = 5) {
  let s = 0, a = 0.5, f = 1, n = 0, w = 1;
  for (let i = 0; i < oct; i++) {
    let v = 1 - Math.abs(vnoise(x * f + i * 31.7, y * f - i * 17.3) * 2 - 1);
    v *= v * w;
    w = Math.min(1, v * 2);
    s += v * a; n += a;
    a *= 0.5; f *= 2.03;
  }
  return s / n;
}

/** parallel bands 0..1 (fractures, channels, dune crests): a line every `spacing` m at `angle`, warped */
export function bands(x: number, z: number, spacing: number, angle: number, width: number, warp: number, seed: number, warpNoise: (x: number, y: number) => number) {
  const u = x * Math.cos(angle) + z * Math.sin(angle) + (warpNoise(x / (spacing * 6) + seed, z / (spacing * 6)) - 0.5) * warp;
  const f = u / spacing - Math.floor(u / spacing);
  return Math.exp(-((f - 0.5) ** 2) / (2 * width * width));
}
