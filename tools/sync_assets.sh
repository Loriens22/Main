#!/bin/bash
# sync_assets.sh OUTDIR : copy packed assets into the site (generated folders only)
A=$(dirname "$0")/../assets; mkdir -p $A; for d in char veh cr kit lvl tex anim audio voice fonts; do [ -d $1/$d ] && { mkdir -p $A/$d; find $A/$d -maxdepth 1 -type f -delete; find $1/$d -maxdepth 1 -type f -exec cp {} $A/$d/ \; ; }; done; du -sh $A | cat
