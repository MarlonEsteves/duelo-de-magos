# ao.sh nivel grau seg params... : quatro de cada vez
n=$1;s=$2;g=$3;shift 3;export RG=${RG:-$PWD/rb59.js} KK="${KK:-$(cat kkc.json)}" P="$(cat hkp.js)";i=0
for a in "$@";do (AP="$a" V=1 timeout $((s+30)) node raioa.js $n $s $g 2>&1|grep -v DRAG|cut -c1-340 >ao_$i)& i=$((i+1));[ $((i%4)) = 0 ]&&wait;done;wait;j=0;for a in "$@";do echo "# $a";cat ao_$j;j=$((j+1));done
