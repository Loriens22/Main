#!/bin/bash
# pack_all.sh WORK OUT GROUP...   groups: chars vehs crs kits levels misc   (NM = node_modules, KTX = ktx binary)
W=$1; O=$2; shift 2; P="node $(dirname "$0")/pack_final.mjs"; mkdir -p $O/char $O/veh $O/cr $O/kit $O/lvl
J=()
for g in "$@"; do case $g in
 chars) for f in $W/chars/*.glb; do n=$(basename $f .glb); J+=("$P char $f $O/char/$n.hi.glb" "$P char $f $O/char/$n.lo.glb lo" "$P far $f $O/char/$n.far.glb" "$P shadow $f $O/char/$n.sh.glb"); done;;
 vehs) for n in audi moskvich limo ambulance plow1 plow2 plow3 sedan hatch lada van bus truck; do J+=("$P veh $W/pk/$n.glb $O/veh/$n.hi.glb" "$P veh $W/pk/$n.glb $O/veh/$n.lo.glb lo"); done;;
 crs) for f in $W/cr/*.glb; do n=$(basename $f .glb); cp $W/cr/$n.json $O/cr/; J+=("$P cr $f $O/cr/$n.hi.glb" "$P cr $f $O/cr/$n.lo.glb lo"); done;;
 kits) for n in road props; do cp $W/$n.json $O/kit/; J+=("$P kit $W/pk/$n.glb $O/kit/$n.hi.glb" "$P kit $W/pk/$n.glb $O/kit/$n.lo.glb lo"); done; echo "{}" > $O/kit/title.json; J+=("$P title $W/title.glb $O/kit/title.hi.glb" "$P title $W/title.glb $O/kit/title.lo.glb lo");;
 levels) for n in street pernik; do cp $W/$n.json $W/$n.col.bin $O/lvl/; J+=("$P level $W/pk/$n.glb $O/lvl/$n.hi.glb" "$P level $W/pk/$n.glb $O/lvl/$n.lo.glb lo"); done; J+=("$P level $W/pk/street_summer.glb $O/lvl/street_summer.hi.glb" "$P level $W/pk/street_summer.glb $O/lvl/street_summer.lo.glb lo");;
esac; done
printf '%s\n' "${J[@]}" | xargs -P 4 -I{} sh -c '{} || echo FAILED {}'
