L=$1;export J=$2 L;shift 2
printf '%s\n' "$@" | xargs -P4 -I@ sh -c 'INI=5 TT=12 timeout 57 node mz.js ${N:-600} "$J" @,bem > "ab_${L}_@" 2>&1'
for a in "$@"; do echo "$L $a $(head -1 "ab_${L}_$a" | grep -o '[0-9]\+ *rod') $(grep -o 'bloqueios por escudo [0-9.]*\|primo por partida [0-9.]*\|rodadas media [0-9.]*\|soltou [0-9.]*\|Error.*' "ab_${L}_$a" | tr '\n' ' ')"; done
