# Леля Гоша и пътешествието към перникУ — design contract

Built from scratch (no code or assets from earlier versions). Runtime: Three.js + Rapier in the browser. Assets: Blender (bpy) + numpy.

## Hard rules (from the master directive)
- Photos are *design references only*. Never ship them, never project them on meshes. Faces are original/fictional;
  wardrobe, hair silhouette, colours, props, cars and buildings follow the references closely.
- Fictional plates and house numbers only. No Street View imagery.
- The Moskvich arrival plays the clip supplied by the project owner (`assets/audio/moskvich_cue.mp3`, third-party recording, see LICENSES.md). The original instrumental `m_montage` is the fallback when the file is missing and an option in Settings; a player can also load their own MP3 locally (IndexedDB).
- Combat = knockouts, never gore. Pregnancy = dialogue only. Danche's dentures = individual magic prop.
- Dialogue text is verbatim from the directive (src/lines.js).

## Conventions
- Metres, Y-up in runtime, characters and vehicles face +Z. Vehicle driver (left) = +X.
- Blender: Z-up, facing -Y (exporter converts).
- Level meshes share array-textured materials from src/materials.js; the texture layer, roughness and metal are stored per vertex, and so is baked light (sky and lamps).
- Marks, doors, lamps and rooms are in the level's `.json`, collision in `.col.bin`, the walkable grid in `.nav.bin`.
- Characters: one skeleton for everybody, rest-pose bone rotations = identity (world aligned), so clips are shared.
- Timers use active gameplay time only.

## Timing constants (src/config.js is authoritative)
convoy respawn 10 s; ambulance loss respawn 8 s; denture poison 8 s; torpedo cloud 22 s; hazard 15 s; war 20 min;
siege rounds 10 min, 500k / 2M / 5M at x100; stomach 20 s; exactly 8 futures; route 45 000 m; crew max 9.
