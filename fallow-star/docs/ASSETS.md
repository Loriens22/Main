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
- `tools/remat.mjs MODEL old=new` renames a material.
- `outposts.py` takes `tarn`, `rime`, `loam`, `aero` or `rocks`; `people.py` takes a person's name or `suit`.
- A model and its lightmap must come from the same bake.
- Light for rooms cut into many small panels: `bake_lit(..., surf=True)`. It also bakes where every texel lies in the room, and `calm()` then evens the light out along the real surface. A picture filter alone cannot: it stops at the edge of each little island of the map and leaves stains. `SPP` and `VSPP` set the samples for maps and corners.
- `PY=/path/to/python-with-bpy tools/warp/hull.sh` takes SOLSTICE's hull the whole way from Blender to the game, in the right order: near and middle grade, even light on the rings (`ringlit.mjs`), and `solstice_far` (37,000 triangles, `far.mjs`).
- `carve.py`: `carve(object, boxes)` cuts whatever part of a hull stands in a room. SOLSTICE's saucer and the yard's cladding need it.
- `python holes.py MODEL[,MODEL] ROOMS.json` sends rays out of every room and lists where they reach open space without passing glass. With `OWN=1` it leaves the neighbouring rooms out, as the game does when their doors are shut. Run it after building or changing rooms.
- Naming: `COL*` is collision only, `A_*` moves, `A_m_<room>_<name>` is machinery that runs by itself, `P_*` marks a place, `SCR_*` is a live screen, `R_` and `F_` are a room's shell and its furniture. Materials are named for the texture set they use (`steel`, `hull#cfcabb`), and the game supplies the shader. A plain material ending in `_live` gets no dust.

### Which script makes what

| Script | Makes |
|---|---|
| `kit.py` | Modelling tools. `p.look(point)` makes faces show their front to that point; use it for room shells and thin sheets, because the automatic guess (`orient_all`) can be wrong. `carve()` cuts hull parts out of rooms. |
| `arch.py`, `props.py`, `lively.py` | Rooms with doors and lit exit signs; furniture; machinery (fans, clocks, tape drives, hoist, lathe, centrifuge, pendulum clock). `src/world/machines.ts` drives what `lively.py` makes. |
| `base.py`, `rocket.py`, `yard.py`, `farmhouse.py`, `outposts.py` | Longacre, silo and booster, barn yard, house, outposts and rocks |
| `kestrel.py`, `drover.py`, `perennial.py` | The craft, with the flight strip, hatch gear and spoke lifts |
| `dockkit.py` | The folding instrument that comes out for docking and landing |
| `pod.py` | The hypersleep pod: measured from photographs, one unit is .61 m. `podcolor.py` and `podpaint.py` paint its atlas (scratches, tape, stencils), `podlight.py` bakes the light, `film.py` drapes the plastic film over the sleeper as cloth under vacuum, `filmskin.py` paints it. See *The hypersleep pod* below. |
| `human.py`, `sculpt.py`, `people.py`, `arms.py`, `figure.py` | People, suits, and the hands you see in first person |
| `stool.py`, `crow.py` | The dressing stool, the crows |

### The hypersleep pod

1. `pod.py` builds the pod in nodes the game can move: `HULL`, `INNER`, `LID` with `LIDIN`, the four `ROT` handwheels and four `PAD` latches, `BAR` (carries the film), `KNOB`, `VALVE`, `LCD0` to `LCD5`.
2. `podlight.py` bakes occlusion and lamp light. The bar is baked where it works, at the head, not where it is parked, and the collision box must stay hidden or the inside comes out black.
3. `film.py` lets a sheet of cloth fall over the sleeper and draws the air out from under it. `node tools/podbody.cjs body.json` writes the sleeper as the game poses them, and `BODY=body.json` hands that to the script; the frames go to `public/anim/film.bin`, which `src/space/pods.ts` plays.
4. `filmskin.py` paints milkiness, beads and creases. New textures need their half-size copy in `public/tex/lo` (`tools/textures/lo.py`), or phones get none.

`src/game/sleep.ts` holds the order of events: handwheels, lid, climb in, film, vacuum, lid, sleep, and back.

### The deep worlds (`tools/deep/`)

| Script | Makes |
|---|---|
| `bigkit.py`, `roomkit.py` | Tools for landmarks and household things at fifty times their size; `finish()` bakes occlusion and exports |
| `beast.py`, `limbs.py`, `heads.py`, `giants/giantkit.py` | Tools for animals: sculpting with smooth distance fields, bones, painting, baking |
| `species/NAME.py`, `giants/NAME.py` | The pictured animals and inventions; the colossi |
| `brood/PLAN.py` with `kin.py`, `dry.py` | Body plans of the census, with sliders for proportions |
| `flora.py`, `grass.py` | Plants of `tarn`, `mars`, `house` and their distant versions |
| `tarnland.py`, `fields1–4.py`, `marsland.py`, `rooms1–5.py`, `gnaw.py`, `draft.py`, `acre.py`, `mole.py`, `party.py` | Landmarks, furniture, and the props of particular giants and missions |
| `coot.py`, `badger.py`, `hoist.py`, `lodge.py`, `pithead.py` | The two vehicles and their stations |
| `deepkit.py`, `tarnkit.py`, `marskit.py`, `marskit2.py` | Small things that missions ask you to carry |

`node tools/deep/pack.mjs NAME` compresses a model from here into `public/models/`.

### Colliders

`tools/solid.mjs` runs inside `pack.mjs`. Hand-made boxes (`colbox`, or `col=True` on a box) come first. Every other drawn piece that is not already inside such a box gets its own exact collision mesh. Pieces under 14 cm and very thin ones are skipped. Moving parts get a mesh that moves with them. Loose boulders on other worlds are made solid at run time around whoever is near (`Boulders` in `src/world/scatter.ts`).

### Repairs after a bake

- `lmfix.py MODEL LIGHTMAP PASS` cleans noise and bleeding.
- `metalfix.py MODEL` lights polished metals that the bake left black.
- `tests/audit.js` walks (or floats) through a space on a grid and looks round from every place. It lists faces seen from behind, openings to nowhere, surfaces without a collider, and colliders without a surface.

## Textures

`tools/textures/gen.py NAME` paints a set: colour, normal and roughness. `lo.py` makes the half-size versions in `public/tex/lo`, used by the Performance and Medium presets. `macro.py` makes the kilometre-scale rock maps. `tools/planets/gen.py` paints the planets.

## The published copy

`node tools/slim.mjs OUT [CACHE]` writes a leaner copy of `dist/`: models have their numbers packed as integers (`tools/lean.mjs`, within a quarter of a millimetre) and are gzipped, colours, gloss and ground maps become AVIF, relief maps a smaller WebP. A `<meta name="pictures">` in its `index.html` tells the game which names to ask for. AVIF needs Chrome 85, Firefox 93, Safari 16.4 or Edge 121, or later.

## Sound

There are no audio files. `src/core/audio.ts` synthesises the score, engines, wind and interface in the browser. Dialogue uses the browser's own speech voices when it has any.
