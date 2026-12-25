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

Other places load when you travel there. The whole site is about 450 MB, most of it the animals of the two worlds below; a first dive downloads the region round you and the rest as you go.

Colour and gloss maps are published as AVIF. That needs Chrome 85, Edge 121, Firefox 93 or Safari 16.4, or anything newer.

**Frame rates are not listed because they could not be measured honestly.** The game was built and tested on a machine without a graphics card, where a processor draws every pixel. Treat the presets as starting points for your own hardware.

## If it is slow

1. Pick the next preset down.
2. Lower **Render scale** to 0.7.
3. Turn off light shafts and ambient occlusion.
4. Set **View distance** to 0.7.

## The worlds below

| Preset | Animals awake at once | Skins kept in memory: large animals | small ones |
|---|---|---|---|
| Performance | 10 | 160 MB | 70 MB |
| Medium | 17 | 400 MB | 160 MB |
| High | 27 | 700 MB | 320 MB |
| Ultra | 36 | 1,100 MB | 520 MB |
| Cinematic | 46 | 1,600 MB | 520 MB |

Shoals and swarms come on top. What has not been near you for longest is forgotten first and loaded again when it is needed. Giants and whatever is hunting you are never put to sleep while they can see you.

## How it keeps up

- Objects that would cover less than about two pixels are skipped, and small ones cast no shadow.
- Trees, crops and terrain have several levels of detail. Rooms you cannot see are not drawn.
- Room light is baked, so lamps cost nothing.
- Planets are drawn by one shader each, on only the part of the screen they cover.
