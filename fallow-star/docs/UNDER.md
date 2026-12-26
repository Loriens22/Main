# THE UNDERSTOREY — design (Lyravia below ground)

One plant. Everything that grows on Lyravia is a tip of it. Below Lantern Deep it is a mile deep, and it has rooms. Engine: `src/deep/` (see DEEP.md). Own names, own animals, own ideas.

| | |
|---|---|
| Craft | **DORMOUSE**, a six-wheeled round car that JUNIPER left asleep under the moss (`tools/deep/dormouse.py`). Same physics as BADGER |
| Size | 3.6 km × 3.6 km, 110 to 1 450 m down |
| Time | A beat every 41 seconds. Everything that lives here stops for it. So may you |
| Who | JUNIPER, forerunner crawler, day 367 and after (her tapes); WREN on the radio; Ines Calloway, botanist, by post |

The Low Field was somebody's field, the House their house, the Washing Line their washing. This is not theirs. This one is nobody's but its own, and it has never met anyone before.

## What it does
- **It copies.** Whatever stands still long enough is taken a cutting of. Chairs, doors, lamps, JUNIPER.
- **It listens.** Sound opens some things and shuts others. Light feeds some and hurts others.
- **It tidies.** The Gardener goes from room to room and takes out what did not grow here.
- **It keeps.** Nothing is thrown away. It goes to the Compost, and then it is something else.

## Rooms (y of the floor)
Calm: **Taproot** -118 (the way in, the car, the kettle) · **Rootway** -125 to -190 (one long nave of roots) · **Lamp Orchard** -238 (trees growing down, fruit that glows and falls slowly) · **The Quilt** -262 (hills of moss that breathe) · **Lily Water** -352 (a lake; pads that carry a car; the Tea House) · **Bathhouse** -742 (a flower full of warm water, and attendants).
Strange: **The Gills** -432 (under one mushroom, 520 m across; it snows upwards) · **The Choir** -505 (hollow stems 120 m high) · **Herbarium** -560 (drawers. Somebody pressed everything once) · **The Vein** -835 (a river of amber sap, with falls) · **Seed Vault** -1 120 (seeds as big as houses, asleep) · **Blind Meadow** -948 (white grass that has never seen light and turns to look at you).
Bad: **The Bottles** -520 (pitchers; the walls are slippery and what is in them is not finished) · **The Bramble** -640 (a maze that grows shut) · **The Loom** -585 (silk, and what it draws) · **The Cuttings** -712 (it practises people) · **Sundew Flats** -770 (dew that does not let go) · **The Theatre** -880 (nine hundred pods, one stage) · **The Compost** -1 040 (hot; hands) .
Last: **The Heart** -1 400 (a seed 120 m high. It beats every 41 seconds, because somebody is hitting it).

## Animals
Calm: *Wick* (a snail with a lit flower for a house), *Sapling* (walks behind you in a row, plants itself when it likes a place), *Petalray*, *Moon Veil* (moth, 18 m), *Sexton* (a tall stilted one with a censer of pollen), *Attendant* (washes cars).
Strange: *Eyeseed* (a pod with an eye in it), *Dozer* (one of the hills of the Quilt), *Understudy* (a cutting of JUNIPER; later, of you).
Bad: *Bride* (an orchid until you are close), *Bramblehound* (three at a time, all thorn), *Weaver* (eight long legs, a flower where a face goes), *Radicle* (comes out of the wall), *The Gardener* (41 m, secateurs), *Mother Mould* (the Compost).
Each answers something other than force: light, silence, a sound, a gift, keeping still for the beat.

## Story
JUNIPER came down on day 367 to see what keeps time. The seed at the bottom was slowing. On day 380 it stopped, and upstairs, from the Rib Hills to the Oil Flats, everything began to go grey. She had a ground thumper and nothing else to do. She has been the heartbeat since. That is eleven years, one stroke every 41 seconds, and she is wearing out.
Chain: wake the car → follow her tracks → the seven tapes → learn why it copies (it is lonely, and has nobody to compare notes with) → the graft: one seed from the Vault, sap from the Vein, a song from the Choir, silk from the Loom → carry them to the Heart while the Gardener is after you → the graft takes, she misses a beat on purpose, and it goes on without her → the whole place flowers, room by room, up to the surface.

## The car
DORMOUSE was not built by JUNIPER. One of the pods in the Theatre grew it, from memory, out of a drawing of a crawler that had been left lying about. Hence eyes that look where the pilot looks, ears that turn towards sounds, a tail that says what it thinks, moss for tyres, and a fear of being alone in the dark (`src/deep/dormouse.ts`). Pull at the moss on the lift and it wakes (`resting.ts`). Fur, lamp glass and a figure for the nose are sold at the shelf in the yard (`coats.ts`), the cab is dressed in `wardrobe.ts`, and its instruments are live (`cabin.ts`).

## The way in
Lantern Deep, on the surface: a timber lift head round a hole in the moss (`tools/deep/rootwell.py`, `src/deep/entry_lyra.ts`). Rugs of moss come off one by one, the lid opens, the winch turns, the taproot goes by. Being eaten ends beside the lift with the kettle on.

## Jobs
37, in `src/deep/jobs_lyra.ts`, with 18 tapes. What a room does when something is done in it is in `acts_lyra.ts` (six blossoms among them). The last chain is heartseed, sapjar, reed, silk, graft, rest, show, upstairs, crew; after it Lyravia above is in flower as well (`src/warp/land/livetop.ts`).

## Tools
| | |
|---|---|
| Rooms, kits | `tools/deep/rootwell.py`, `underkit.py`, `under1.py` to `under3.py`, on `bigkit.py` and `grow.py` |
| Plants | `tools/deep/flora_lyra.py`, `flora_bloom.py`, on `garden.py`; game side `src/deep/flora.ts` |
| Animals | `tools/deep/species/`, on `beast.py`, `limbs.py`, `heads.py`, `leafy.py`; game side `minds_lyra.ts`, `gaits_lyra.ts`, `herds_lyra.ts`, `voice_lyra.ts` |
| Rock and colour | `realm_lyra.ts`, `lyralayers.ts`, `tools/textures/` |
