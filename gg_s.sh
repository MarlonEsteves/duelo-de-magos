# bash gg.sh N el el : monta, para se falhar, fotografa
cd /tmp/claude-0/s/806285010649/scratchpad; if [ "$1" != 0 ];then export N=$1;fi; shift
:
for e in "$@";do [ -d t46/g$e ]&&mv t46/g$e antigas_t46/g${e}_$(date +%s);rm -f g$e.png;done
for e in "$@";do (timeout 90 node golpe.js 390x844 $e 2 > gg$e.txt 2>&1) & done; wait; for e in "$@";do tail -c 300 gg$e.txt;done
