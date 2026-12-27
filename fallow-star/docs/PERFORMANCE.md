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

These are counts from the running game, taken with `node tests/bench.cjs`. "Logic" is what one step of the game takes on the test machine's processor without drawing.

**High**

| Place | Triangles, million | Draw calls | Textures, MB | Geometry, MB | Logic, ms |
|---|---|---|---|---|---|
| Farm yard | 2.4 | 1,010 | 730 | 45 | 5 |
| High Yard, landing deck | 2.5 | 1,150 | 1,210 | 105 | 11 |
| SOLSTICE, bridge | 2.7 | 1,210 | 1,270 | 113 | 13 |
| Orbit over Lyravia | 1.4 | 730 | 990 | 64 | 9 |
| Lyravia | 2.8 | 770 | 1,080 | 79 | 9 |
| Cindervale | 1.4 | 690 | 840 | 67 | 7 |
| Verdantis | 1.5 | 950 | 980 | 93 | 5 |
| Nivalith | 2.4 | 730 | 870 | 63 | 7 |

**Performance**, which phones start with

| Place | Triangles, million | Draw calls | Textures, MB | Geometry, MB | Logic, ms | Loaded so far, MB |
|---|---|---|---|---|---|---|
| Farm yard | 1.5 | 870 | 265 | 29 | 4 | 19 |
| High Yard, landing deck | 2.1 | 1,010 | 480 | 87 | 6 | 54 |
| SOLSTICE, bridge | 1.8 | 990 | 530 | 83 | 8 | 54 |
| Orbit over Lyravia | 0.7 | 580 | 390 | 41 | 8 | 59 |
| Lyravia | 1.2 | 580 | 420 | 53 | 6 | 30 |
| Cindervale | 0.7 | 540 | 310 | 41 | 4 | 30 |
| Verdantis | 0.6 | 760 | 370 | 63 | 6 | 32 |
| Nivalith | 0.7 | 570 | 340 | 41 | 5 | 34 |

So the four new worlds cost a phone about as much as the farm yard. The High Yard and the ship cost the most, because both stand in view of each other.

The page used to keep its own copy of every mesh after the graphics card had it. For the yard, the ship and the ground textures it no longer does: buffers fell from 390 to 305 MB at the High Yard and from 139 to 108 MB on the farm (Performance).

Other places load when you travel there. The whole site is about 500 MB, most of it the animals of the worlds below; a first dive downloads the region round you and the rest as you go.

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
