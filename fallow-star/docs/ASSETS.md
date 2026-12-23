# Assets

Nothing here was bought or downloaded except the public-domain Earth maps named in the README.

## Models

Every model is built by a Blender 5.3 Python script in `tools/blender/`, so the script is the source file. `kit.py` holds the shared modelling tools; `arch.py`, `vehlib.py`, `craftlib.py` and `human.py` hold parts for buildings, vehicles, craft and people.

```bash
pip install bpy numpy scipy pillow   # Blender 5.3 as a Python module
python tools/blender/perennial.py    # builds raw/perennial.glb, bakes light with Cycles
node tools/lit.mjs perennial         # repairs baked light at seams
node tools/pack.mjs perennial        # compresses into public/models/perennial.glb
```

- Interiors carry light baked by Cycles in two passes, daylight and lamps. The game mixes them, so rooms change with the hour and the switches.
- `tools/blender/lmfix.py MODEL LIGHTMAP PASS` cleans noise and bleeding in a lightmap. `tools/remat.mjs MODEL old=new` renames a material.
- `outposts.py` takes `tarn`, `rime`, `loam`, `aero` or `rocks`; `people.py` takes a person's name or `suit`.
- A model and its lightmap must come from the same bake.
- Naming: `COL*` is collision only, `A_*` moves, `P_*` marks a place, `SCR_*` is a live screen. Materials are named for the texture set they use (`steel`, `hull#cfcabb`), and the game supplies the shader.

## Textures

`tools/textures/gen.py NAME` paints a set: colour, normal and roughness. `lo.py` makes the half-size versions in `public/tex/lo`, used by the Performance and Medium presets. `macro.py` makes the kilometre-scale rock maps. `tools/planets/gen.py` paints the planets.

## Sound

There are no audio files. `src/core/audio.ts` synthesises the score, engines, wind and interface in the browser. Dialogue uses the browser's own speech voices when it has any.
