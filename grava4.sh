um(){ for v in 1 2;do DSF=2 N=$2 timeout 170 node fera.js 390x780 $1 eu 2>&1 | tee -a grava4.log | grep -q "^ok" && return;done; }
: > grava4.log
(um "1 1 0" 130; um "0 2 1" 130)& (um "0 0 0" 260)& wait; um "1 2 0" 160
