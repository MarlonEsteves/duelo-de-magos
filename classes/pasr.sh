# bash pasr.sh '{json}' "nivel grau" ... : 48 s, até 4 de uma vez
C="$1"; shift; i=0; for c in "$@"; do set -- $c; i=$((i+1)); C="$C" P="$(cat pas.js)" timeout 62 node raiop.js $1 46 $2 > mzn/p$i.txt 2>&1 & done; wait
for k in $(seq $i); do grep -v DRAG mzn/p$k.txt | sed 's/rodadas/r/;s/passiva em/P/;s/na rod/@/;s/efeito\/luta/ef/;s/na rod/@/'; done
