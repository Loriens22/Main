# FALLOW STAR — design contract
Original hard-SF exploration sim. Own title, ships, people, worlds, story, score.

## Names
- Game: FALLOW STAR. Farm: HARROW END. Crop disease: BLACK RUST. Base: LONGACRE (old salt mine turned launch complex). Agency: Deep Range Office (DRO).
- Ring ship: PERENNIAL (despun docking node + spine, 32 m radius wheel of 8 curved-floor modules, spherical tanks, copper radiators).
- Shuttles: KESTREL 1/2 (blended lifting body, twin canted fins, ochre leading edges). Landers: DROVER 1/2 (four-legged truss hauler with corner engine pods). Launch vehicle: COLOSSUS-less name -> "PLOUGHMAN".
- Wormhole near Saturn: THE FURROW. Black hole: THRESHER. Worlds: TARN (tidal ocean, basalt columns), RIME (ice canyons, geysers), LOAM (ochre highlands).
- Crew: Idris Okonjo (flight systems), Dr. Noor Castellane (planetary science), Dr. Tobias Lindgren (medical/mission).
- Expedition: Dr. Maren Oyelaran (Tarn, alive, terrified), Dr. Leland Voss (Rime, hidden agenda: believes PERENNIAL's seed vault carries Black Rust and must not reach Loam or go home), Dr. Junia Achterberg (Loam, missing).
- Tarn dilation: 1 h = 4 yr (factor 35 064). Wheel: 5.28 rpm at R=32 m gives 1 g.

## Units / frames
Metres, seconds, Y up. Blender Z-up exported with +Y up. Craft forward = -Z in game (= +Y in Blender).
Astronomical state in km, double precision, heliocentric; render space is camera-relative (floating origin). Far scene (planets) drawn first, depth cleared, near scene second.

## Assets
Blender scripts in tools/blender -> public/models/*.glb. Materials are referenced by name; game binds shared PBR sets in public/tex (NAME_a/_n/_o .webp : albedo+tintmask alpha, normal, ORM).
Vertex colour R = baked AO. Interiors have UV2 + Cycles-baked GI lightmap in public/lm.
Object name conventions: `COL*` collision only, `A_*` animated pivot, `S_*` interactive switch, `P_*` empties (anchors), `SCR_*` dynamic screens.
