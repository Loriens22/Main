# Performance

Change everything in **Settings, Graphics**. Quality sets the group; each item below it can be changed alone. Most changes apply at once; texture detail needs a reload.

| Preset | Render scale | Anti-aliasing | Shadow map | Occlusion samples | Cloud steps | Foliage | Textures | Terrain grid |
|---|---|---|---|---|---|---|---|---|
| Performance | 0.80 | edge filter | 1024 | off | 16 | 25 % | half | 24 |
| Medium | 0.85 | 2× | 1536 | 6 | 24 | 50 % | half | 32 |
| High | 1.00 | 4× | 2048 | 10 | 32 | 80 % | full | 40 |
| Ultra | 1.00 | 4× | 4096 | 14 | 44 | 100 % | full | 48 |
| Cinematic | 1.25 | 4× | 4096 | 20 | 64 | 135 % | full | 56 |

High is the default on a computer, Performance on a phone or tablet. **Adaptive resolution** is on by default. It lowers the resolution by itself, down to half in each direction, when frames take too long, and raises it again when there is room. **Frame rate limit** saves battery.

## Measured

These are counts from the running game, in the farm yard, which is the heaviest place.

| | Performance | High |
|---|---|---|
| Triangles per frame | 1.17 million | 1.94 million |
| Draw calls | 580 to 720 | about 850 |
| Textures in memory | 193 MB | 674 MB |
| Geometry in memory | 77 MB | 108 MB |
| Script memory | 188 MB | 225 MB |
| First download | 34 MB | 64 MB |

Other places load when you travel there. The whole site is about 125 MB.

**Frame rates are not listed because they could not be measured honestly.** The game was built and tested on a machine without a graphics card, where a processor draws every pixel. Treat the presets as starting points for your own hardware.

## If it is slow

1. Pick the next preset down.
2. Lower **Render scale** to 0.7.
3. Turn off light shafts and ambient occlusion.
4. Set **View distance** to 0.7.

## How it keeps up

- Objects that would cover less than about two pixels are skipped, and small ones cast no shadow.
- Trees, crops and terrain have several levels of detail. Rooms you cannot see are not drawn.
- Room light is baked, so lamps cost nothing.
- Planets are drawn by one shader each, on only the part of the screen they cover.
