#!/bin/bash
# chunk.sh SHOT FIRST LAST I N WIDTH SPP : this machine's share of a shot, a run of neighbouring pictures
set -e; S=$1;n=$5;T=$(( $3-$2+1 ));A=$(( $2 + T*$4/n ));B=$(( $2 + T*($4+1)/n - 1 )); [ $B -lt $A ] && exit 0
cd "$(dirname "$0")"; python keys.py $S ../out $A $B 15 $6 $7 | grep -E "KEY|Error|line"
python keys.py $S ../out $((A-1)) $((A-1)) 15 $6 0 | grep -E "KEY|Error|line"; python keys.py $S ../out $((B+1)) $((B+1)) 15 $6 0 | grep -E "KEY|Error|line"
SMALL=1 python paths.py ../out $A $B $6 | grep -E "PATH|Error|line"; rm -f ../out/*.npz; ls ../out | wc -l
