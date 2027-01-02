cd /tmp/claude-0/s/806285010649/scratchpad; K=(acende feiticeiro druida guardiao arcanista xama necroeu cronomante bruxo piromante clerigo tempeu alquimista)
for i in 0 1 2; do (for((j=i;j<13;j+=3)); do DSF=2 timeout 170 node pas_filme.js 390x780 ${K[j]} || echo "FALHA ${K[j]}"; done > mzn/fp$i.txt 2>&1)& done; wait; cat mzn/fp?.txt; python3 junta_pas.py teko.ttf
