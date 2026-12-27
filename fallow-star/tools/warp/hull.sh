#!/bin/bash
# tools/warp/hull.sh : the whole way of SOLSTICE's hull from Blender to the game, in the right order. PY = the Python that has bpy
cd "$(dirname "$0")/../.."; for g in "solstice" "solstice_lo lo"; do set -- $g; (cd tools/blender; "${PY:-python3}" solstice.py ao $2 | grep EXPORT); node tools/ringlit.mjs $1; node tools/lit.mjs $1; node tools/pack.mjs $1; done
node tools/warp/far.mjs; node tools/pack.mjs solstice_far
