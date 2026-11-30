import { describe, expect, it } from 'vitest';
import { sfxCategory } from '../src/audio/Audio';
import { SFX } from '../src/audio/sfx';

/*
 * Test S (part): the directive's independently adjustable sound categories, and the sounds section 31 asks for. The
 * browser check (every recipe rendered offline, vacuum muffling on an airless world) is in docs/TESTS.md.
 */
describe('sound categories and the directive\'s sounds', () => {
  it('routes engines, creatures and warnings to their own categories', () => {
    for (const id of ['engine_start', 'engine_stop', 'rcs', 'warp_build', 'warp_engage', 'warp_exit', 'warp_abort', 'servo', 'hydraulic', 'gear']) expect(sfxCategory(id), id).toBe('engines');
    for (const id of ['blub_chirp', 'bloom_bleat', 'chor_call', 'mono_hum', 'veil_moan', 'slab_croak']) expect(sfxCategory(id), id).toBe('creatures');
    for (const id of ['alarm', 'alarm_soft', 'caution', 'siren']) expect(sfxCategory(id), id).toBe('warnings');
    for (const id of ['door_open', 'step_ice', 'clamp', 'shutter', 'geo_crackle', 'water_drop']) expect(sfxCategory(id), id).toBe('effects');
  });

  it('has the sounds section 31 names for the platform, the bridge, the engine rooms, warp travel and the pods', () => {
    const need = [
      'airlock', 'relay', 'hydraulic', 'clamp', 'comm',            // platform: equalisation, relays, gangway, latches, radio
      'switch', 'button', 'beep', 'servo',                          // bridge: switches, computer tones, helm servo, chair motor
      'engine_start', 'engine_stop', 'alarm',                       // engine / core: ramps, shutdown tails, warning relays
      'warp_build', 'warp_engage', 'warp_exit', 'warp_motif_in', 'warp_motif_out', // warp: field ramp, transition motif
      'buckle', 'hatch', 'hiss', 'blast', 'gear', 'land',           // pods: harness, door motors, pressure check, bay doors, gear, touchdown
    ];
    for (const id of need) expect(SFX[id], id).toBeTruthy();
    // no animal voices on the three lifeless worlds' ambience lists is covered by tests/region_worlds.test.ts
  });
});
