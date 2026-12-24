#!/bin/bash
# usage: run.sh chain batch   (chain a|b, batch 0..7; 8 base chunks to generation 25, 4 processes, ~75 s, 2.6 GB)
T=$(dirname "$(readlink -f "$0")"); V=$T/../variance; c=147456
if [ $1 = a ]; then set -- $1 $2 $V/w14.0.bin 14 3071 147456; else set -- $1 $2 $V/w15b.0.bin 15 5650 786432; fi
for i in 0 1 2 3; do timeout 115 $T/tlanes $3 $4 $5 25 ${CL:-$c} $T/out/$1_$2_$i.bin $((($2*8+i)*$6)) $((($2*8+i+4)*$6)) | sed 's|.*/out/||' & done; wait
