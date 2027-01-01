# grava as onze, duas por vez; repete a que falhar
um(){ for v in 1 2;do DSF=2 N=$2 TENT=$3 timeout 170 node fera.js 390x780 $1 eu 2>&1 | tee -a gravaf.log | grep -q "^ok" && return;done; }
mkdir -p t46; : > gravaf.log
(um "1 1 1" 150; um "0 2 1" 110; um "1 2 1" 110; um "0 0 1" 110; um "0 0 0" 110; um "1 1 0" 120)& (um "0 1 0" 150; um "0 2 0" 120 v; um "1 0 0" 110; um "1 0 1" 110; um "0 2 0" 120; um "1 2 0" 120)& wait; cat gravaf.log
