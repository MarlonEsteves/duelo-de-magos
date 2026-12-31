export N=300 A=205 DSF=2
for par in "1 0" "2 3";do for e in $par;do (for t in 1 2 3;do timeout 500 node video.js 390x844 $e 2 > vv$e.txt 2>&1; grep -q ^ok vv$e.txt&&break;done) & done; wait;done
for e in 0 1 2 3;do echo $e $(cat vv$e.txt) $(ls t46/v$e|wc -l);done
