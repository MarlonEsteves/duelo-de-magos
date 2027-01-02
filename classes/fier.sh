for lot in a b; do for g in "14 1;14 7;18 9;20 5" "23 12;26 14;30 1;30 16"; do IFS=';'; for c in $g; do IFS=' '; set -- $c; OUT=fie/${1}_${2}_$lot.json KK="$(cat kkc.json)" RG=$PWD/rb59.js P="$(cat hkp.js)" timeout 66 node raiof.js $1 50 $2 > fie/${1}_${2}_$lot.txt 2>&1 & done; wait; done; done 2>/dev/null
sed "s#fid/#fie/#g" fidv.py > fiev.py; python3 fiev.py
