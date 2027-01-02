# The sound workshop

Nothing here is a recording. Every sound is worked out from what makes it: a struck plate has the modes of a plate, a hinge sticks and slips, a six-cylinder fires six times in two turns, a drop is a bubble that rings and rises.

| file | what is in it |
|---|---|
| `dsp.py` | the tools: noise of any colour, filters that move with time, struck bars, plates and bodies, grains, rooms, seamless loops, loudness after ITU-R BS.1770 |
| `things.py` | things that happen once: twelve kinds of ground, doors, latches, engines lighting, the pods, the farm |
| `beds.py` | things that go on: engines at several speeds, wind, sea, cave, ship; and the three instruments of the score, a felt piano, bowed strings and struck bowls |
| `deepthings.py` | the worlds below |
| `citythings.py` | Aurelia: two crowds (a square, a hall) made of talkers with folds, throats and pauses, each at its own distance; the air of a street without weather; brushes, fans and the voices of the robots |
| `kerathings.py` | Vespera: the calls of the Kerathids (shell, plates, pipes of bone), their steps and blows, the tools of the field unit |
| `serathings.py` | Serenara: the song of the Auroral Leviathan, PETREL's hull, foils and sails, the air over the cloud, the water over one's head, the hum of the Fold, and the small voices of the cloud side: hares, kites, lumen puffs |
| `make.py` | works everything out, brings each sound to its loudness (`lev`, in LUFS over the loudest `win` seconds), packs it as MP3 into `public/snd/<pack>.bin` and writes `src/core/bank.json` |

    PYTHONPATH=<folder with numpy, scipy, lameenc> python3 make.py            # only what is not in the cache
    PYTHONPATH=… python3 make.py hinge creak                                  # these two anew

**In the game.** `src/core/bank.ts` fetches a pack when something in it is first wanted and unpacks single takes; what has not been heard for longest is dropped again. `src/core/audio.ts` plays them: one of several takes, never the same twice running, a little faster or slower and louder or softer each time. Loops are layered (`KINDS`): the truck is four engine speeds faded into each other. Small sounds of the worlds below and the voices of animals are still made on the spot (`src/deep/voice*.ts`); `src/deep/levels.json` holds what each needs to come out at its proper loudness.

**Levels.** Step 30, switch 31, door 27, hatch 22, rocket 20, blast 17 dB below full scale (loudest 50 ms, everything turned up). `tests/sound.cjs` plays every sound through the game's own engine and fails if one is loud, lost, cut off or heard before its time.
