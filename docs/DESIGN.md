# Леля Гоша и пътешествието към перникУ — design contract

Built from scratch (no code or assets from earlier versions). Runtime: Three.js + Rapier in the browser. Assets: Blender (bpy) + numpy.

## Hard rules (from the master directive)
- Photos are *design references only*. Never ship them, never project them on meshes. Faces are original/fictional;
  wardrobe, hair silhouette, colours, props, cars and buildings follow the references closely.
- Fictional plates and house numbers only. No Street View imagery.
- Public build uses an ORIGINAL instrumental cue for the Moskvich scene; player can load their own MP3 locally (IndexedDB).
- Combat = knockouts, never gore. Pregnancy = dialogue only. Danche's dentures = individual magic prop.
- Dialogue text is verbatim from the directive (src/dialogue.js).

## Conventions
- Metres, Y-up in runtime, characters and vehicles face +Z. Vehicle driver (left) = +X.
- Blender: Z-up, facing -Y (exporter converts).
- Material names in GLBs start with `M_` and are resolved by src/materials.js (tileable KTX2 sets). Lightmaps = 2nd UV.
- Empties: `mk_*` markers. Meshes `COL_*` = collision only. `HG_*` = hinged node (origin at hinge).
- Characters: one skeleton for everybody, rest-pose bone rotations = identity (world aligned), so clips are shared.
- Timers use active gameplay time only.

## Timing constants (src/config.js is authoritative)
convoy respawn 10 s; ambulance loss respawn 8 s; denture poison 8 s; torpedo cloud 22 s; hazard 15 s; war 20 min;
siege rounds 10 min, 500k / 2M / 5M at x100; stomach 20 s; exactly 8 futures; route 45 000 m; crew max 9.
