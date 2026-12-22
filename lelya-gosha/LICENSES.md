# Licences and sources

The game code, models, textures, animations authored for this project, sound effects and music in this repository were made for this game.
Third-party material:

| What | Where it is used | Licence |
| --- | --- | --- |
| [three.js](https://github.com/mrdoob/three.js) 0.188 (incl. Basis Universal transcoder and meshoptimizer decoder) | `build/` | MIT (Basis Universal: Apache-2.0) |
| [Rapier](https://github.com/dimforge/rapier.js) 0.21 (`@dimforge/rapier3d-compat`) | `build/` | Apache-2.0 |
| [postprocessing](https://github.com/pmndrs/postprocessing) 6.39 | `build/` | Zlib |
| [N8AO](https://github.com/N8python/n8ao) 2.1 | `build/` | CC0-1.0 |
| [MakeHuman](https://github.com/makehumancommunity/makehuman) base mesh, targets and eye/teeth proxies | starting point of the bodies in `assets/char/` | CC0-1.0 (assets) |
| [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu) | some clips in `assets/anim/` (retargeted and edited) | free to use, see note below |
| [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) speech model, run offline with sherpa-onnx | `assets/voice/` (generated speech) | sample code MIT, model OpenRAIL-M |
| [Rubik](https://github.com/googlefonts/rubik) | `assets/fonts/rubik-*` | SIL Open Font License 1.1 |
| [Lobster](https://github.com/impallari/The-Lobster-Font) | `assets/fonts/lobster-*`, the 3D title. `lg-title.woff2` holds one redrawn letter (Г) under its own name | SIL Open Font License 1.1 |

**Speech is machine-generated.** Every spoken line comes from a text-to-speech model with generic voices. None is a recording or an imitation of a real person.
The model itself is not in this repository.

**CMU note.** The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.

**Music.** All tracks named `assets/audio/m_*.mp3` are original.

**Moskvich clip.** `assets/audio/moskvich_cue.mp3` (31 seconds) was supplied by the project owner for the Moskvich arrival. It is a third-party commercial recording: it was not made for this game, the rights stay with their holders, and the statement about original work above does not cover it. To remove it, delete the file. The game then plays the original instrumental `m_montage.mp3` in the same scene, and players can also choose that in Settings.
A player can load their own file in the game settings; it is stored only in that browser.

**Photos.** Reference photos guided shapes, colours and clothing. None is included or projected on a model. Faces, licence plates, house numbers and brands are fictional.
