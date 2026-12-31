i=1;for z in "$@"; do sed "s/CLC:\[[0-9,]*\],CLX:60/CLC:[${z%%:*}],CLX:${z##*:}/" rcl0.js > rcl$i.js; (BASE=$PWD/rcl$i.js SORT=1 NOVA=1 RG=./clesp2.js timeout 75 node durl.js ${N:-2600} .8 1 > wc$i.t 2>&1; echo "$z $(grep '^RES' wc$i.t| cut -c40-)
$(grep -o 'vence [0-9]*%' wc$i.t) $(grep -o '"clerigo":\[[0-9,]*\]' wc$i.t) $(grep '^LUZ\|Error' wc$i.t)")& i=$((i+1)); done; wait
