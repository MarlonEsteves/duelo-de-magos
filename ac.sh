export J=$1;shift
printf '%s\n' "$@" | xargs -P4 -I@ sh -c 'INI=5 TT=12 timeout 40 node mc.js $N "$J" @,bem > "ac_@" 2>&1'
for a in "$@"; do echo "$a $(head -1 ac_$a | grep -o '[0-9]\+ *rod') $(grep -o 'morreu pulando [0-9.]*%\|caminho na.*\|Error.*' ac_$a | tr '\n' ' ')"; done
