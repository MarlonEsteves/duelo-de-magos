# bash eqr.sh '{json}' nivel... : roda e mostra só quem vence
C="$1"; shift; for n in "$@"; do C="$C" P="$(cat eqp.js)" timeout 60 node raioc.js $n 48 > mzn/e$n.txt & done; wait
for n in "$@"; do echo "L$n $(grep vence mzn/e$n.txt | grep -v DRAG | awk '{print $1,$3}' | tr '\n' ' ')"; done
