#!/bin/bash
# run a TS snippet against the game modules in node: tools/nrun.sh file.ts
o=$(mktemp -d)/o.mjs; cd "$(dirname "$0")/.." && npx --yes esbuild "$1" --bundle --platform=node --format=esm --outfile=$o --define:import.meta.env='{"BASE_URL":"./"}' --log-level=error && node $o
