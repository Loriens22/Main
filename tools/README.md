# Asset pipeline

Everything in `assets/` comes from these scripts. They need Python 3.13 with Blender 5.3 as the `bpy` module, numpy, scipy, opencv, shapely, Pillow and fontTools, plus Node 20+ and the `ktx` tool. Set `NM` to a `node_modules` folder with the packages from the main README, and `KTX` to the `ktx` binary.

| Step | Script | Makes |
| --- | --- | --- |
| 1 | `textures.py`, `pack_textures.py` | tileable materials, packed as KTX2 arrays |
| 2 | `blender/chars.py OUT name...` | people: body and face shape, clothes, hair, skeleton. `cast.py` describes who wears what |
| 3 | `anim/build.py` | motion clips |
| 4 | `blender/vehicles.py`, `blender/creatures.py` | cars, outhouse creatures |
| 5 | `blender/level_street.py`, `level_pernik.py`, `level_kit.py`, `title.py`, `gfont.py` | both places, road pieces and props, title lettering |
| 6 | `nav.py` | walkable grid from the collision mesh |
| 7 | `audio.py`, `voices.py` | sounds, music, speech with mouth shapes |
| 8 | `pack_glb.py`, `pack_final.mjs`, `pack_all.sh` | compressed `hi`, `lo`, `far` and shadow meshes |
| 9 | `build.mjs` | `build/game.js` and `build/style.css` |

`play.mjs` runs the game headless: `node tools/play.mjs "manual&tier=balanced&stage=war" script.mjs 1280 720`.
