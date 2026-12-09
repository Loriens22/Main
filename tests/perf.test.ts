import { describe, expect, it } from 'vitest';
import * as THREE from 'three';
import { Governor, GOV_LEVELS } from '../src/render/Governor';
import { frameBasis, frameDir, frameOf, IMP_FRAMES } from '../src/world/region/Impostor';

/** feed a governor `n` frames of `ms` milliseconds */
function run(g: Governor, ms: number, n: number, cap = 0) {
  for (let i = 0; i < n; i++) g.frame(ms / 1000, cap);
}

describe('adaptive quality (frame-rate governor)', () => {
  it('stays at full quality while frames keep up', () => {
    const g = new Governor();
    run(g, 16.7, 2000);
    expect(g.level).toBe(0);
  });

  it('steps down when frames are slow, and further when far slower', () => {
    const g = new Governor();
    run(g, 24, 80);
    expect(g.level).toBe(1);
    const h = new Governor();
    run(h, 45, 40);
    expect(h.level).toBe(2);
  });

  it('climbs back after a stretch at the target, and backs off after a failed try', () => {
    const g = new Governor();
    run(g, 24, 80);
    expect(g.level).toBe(1);
    // fast enough now: after about 6 s it tries the level above
    run(g, 16.7, 400);
    expect(g.level).toBe(0);
    // that level is slow again: down, and the next try waits twice as long
    run(g, 24, 80);
    expect(g.level).toBe(1);
    run(g, 16.7, 500);
    expect(g.level).toBe(1);
    run(g, 16.7, 400);
    expect(g.level).toBe(0);
  });

  it('does not sink to the bottom when the limit is not the GPU (a browser held at 30 fps)', () => {
    const g = new Governor();
    run(g, 33.4, 2000);
    // two steps down brought no gain: back up, and 30 fps taken as the target
    expect(g.level).toBeLessThanOrEqual(1);
    const lv = g.level;
    run(g, 33.4, 2000);
    expect(g.level).toBe(lv);
  });

  it('takes a frame-rate cap as its target', () => {
    const g = new Governor();
    run(g, 33.3, 2000, 30);
    expect(g.level).toBe(0);
  });

  it('ignores long hitches (loading, a background tab)', () => {
    const g = new Governor();
    for (let i = 0; i < 50; i++) { run(g, 16.7, 30); g.frame(0.6, 0); }
    expect(g.level).toBe(0);
  });

  it('levels lower resolution and plant detail monotonically', () => {
    for (let i = 1; i < GOV_LEVELS.length; i++) {
      expect(GOV_LEVELS[i].res).toBeLessThan(GOV_LEVELS[i - 1].res);
      expect(GOV_LEVELS[i].lod).toBeLessThanOrEqual(GOV_LEVELS[i - 1].lod);
    }
    expect(GOV_LEVELS[GOV_LEVELS.length - 1].res).toBeGreaterThanOrEqual(0.5);
  });
});

describe('impostor frames', () => {
  it('every frame direction maps back to its own frame', () => {
    const d = new THREE.Vector3();
    for (let j = 0; j < IMP_FRAMES; j++) for (let i = 0; i < IMP_FRAMES; i++) {
      frameDir(i, j, IMP_FRAMES, d);
      expect(d.y).toBeGreaterThanOrEqual(0);
      expect(d.length()).toBeCloseTo(1, 6);
      expect(frameOf(d)).toEqual([i, j]);
    }
  });

  it('the edge frames look along the horizon, all round', () => {
    const d = new THREE.Vector3();
    const yaws: number[] = [];
    for (let j = 0; j < IMP_FRAMES; j++) for (let i = 0; i < IMP_FRAMES; i++) {
      if (i !== 0 && j !== 0 && i !== IMP_FRAMES - 1 && j !== IMP_FRAMES - 1) continue;
      frameDir(i, j, IMP_FRAMES, d);
      expect(d.y).toBeCloseTo(0, 6);
      yaws.push(Math.atan2(d.x, d.z));
    }
    yaws.sort((a, b) => a - b);
    let gap = yaws[0] + 2 * Math.PI - yaws[yaws.length - 1];
    for (let k = 1; k < yaws.length; k++) gap = Math.max(gap, yaws[k] - yaws[k - 1]);
    // 28 distinct directions round the horizon; the widest gap is between atan(3/4) and atan(4/3): 16.26 degrees
    expect(new Set(yaws.map((y) => y.toFixed(4))).size).toBe(4 * (IMP_FRAMES - 1));
    expect(gap).toBeLessThan((16.5 * Math.PI) / 180);
  });

  it('a view from below the plant\'s centre takes a horizon frame, and the nearest frame is within 18 degrees', () => {
    const d = new THREE.Vector3(), f = new THREE.Vector3();
    for (let k = 0; k < 500; k++) {
      const yaw = (k * 2.399) % (2 * Math.PI), el = ((k * 0.618) % 1) * 1.5 - 0.2;
      d.set(Math.sin(yaw) * Math.cos(el), Math.sin(el), Math.cos(yaw) * Math.cos(el));
      const [i, j] = frameOf(d);
      frameDir(i, j, IMP_FRAMES, f);
      if (el < 0) expect(f.y).toBeCloseTo(0, 6);
      const ang = Math.acos(Math.min(1, f.dot(new THREE.Vector3(d.x, Math.max(0, d.y), d.z).normalize())));
      expect(ang).toBeLessThan((18 * Math.PI) / 180);
    }
  });

  it('frame bases are right-handed and orthonormal (top view included)', () => {
    const d = new THREE.Vector3(), x = new THREE.Vector3(), y = new THREE.Vector3();
    for (const [i, j] of [[0, 0], [3, 4], [7, 7], [4, 3], [IMP_FRAMES - 1, 0]]) {
      frameDir(i, j, IMP_FRAMES, d);
      frameBasis(d, x, y);
      expect(x.length()).toBeCloseTo(1, 6);
      expect(y.length()).toBeCloseTo(1, 6);
      expect(x.dot(y)).toBeCloseTo(0, 6);
      expect(new THREE.Vector3().crossVectors(x, y).dot(d)).toBeCloseTo(1, 6);
    }
    frameBasis(new THREE.Vector3(0, 1, 0), x, y);
    expect(new THREE.Vector3().crossVectors(x, y).y).toBeCloseTo(1, 6);
  });
});
