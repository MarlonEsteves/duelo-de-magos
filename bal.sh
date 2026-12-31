# uso: bal.sh rotulo 'json' cajados... ; imprime % de vitórias de cada cajado
L=$1;J=$2;shift 2
for a in "$@"; do for k in 1 2; do INI=5 TT=12 timeout 57 node mz.js ${N:-300} "$J" a_$a,bem > bl_${L}_${a}_$k 2>&1 & done; done; wait
for a in "$@"; do echo "$L $a $(for k in 1 2; do head -1 bl_${L}_${a}_$k | cut -c25-34; done | grep -o '[0-9]\+' | awk '{s+=$1;n++}END{print s/n" ("n")"}') $(grep -ho 'level final [0-9.]*\|rodadas media [0-9.]*' bl_${L}_${a}_1 | tr '\n' ' ')"; done
