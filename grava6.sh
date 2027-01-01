um(){ for v in 1 2;do DSF=2 N=$2 timeout 170 node fera.js 390x780 $1 eu 2>&1 | tee -a grava6.log | grep -q "^ok" && return;done; }
: > grava6.log
(um "0 0 0" 110; um "1 1 1" 150; um "0 2 1" 110)& (um "0 0 1" 110; um "0 1 0" 150; um "1 2 1" 110)& wait
