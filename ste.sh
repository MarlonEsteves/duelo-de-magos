i=1;for z in "$@"; do sed "s/RAF:80/RAF:$z/" rte0.js > rte$i.js; (BASE=$PWD/rte$i.js SORT=1 NOVA=1 RG=./clesp2.js timeout 75 node durt.js ${N:-2600} .8 1 > wt$i.t 2>&1; echo "$z $(grep '^RES' wt$i.t| cut -c40-)
$(grep -o 'vence [0-9]*%' wt$i.t) $(grep -o '"tempestario":\[[0-9,]*\]' wt$i.t) $(grep '^LUZ\|Error' wt$i.t)")& i=$((i+1)); done; wait
