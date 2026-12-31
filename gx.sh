# gc nome E params nivel
NM="$1" E="$2" OP="const P=$3;$(cat base_op.txt);$X" SEG=${5:-42} NOVA=1 RG=$PWD/cl0.js timeout 68 node durr.js 9000 ${4:-1} 1 2>&1 | grep -A1 "classe\|Error"
