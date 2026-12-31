J=$1;T=$2;L=$3;shift 3
for e in "$@"; do f=ri_$$_$e;INI=5 TT=$T L=$L timeout 57 node mc.js $N "$J" $e,bem > $f 2>&1; echo "$J L$L $e $(head -1 $f | grep -o '[0-9]\+ *rod')% $(grep '^CAJ' $f | sed 's/escudos elem 0.0//') $(grep ^RIT $f)"; done
