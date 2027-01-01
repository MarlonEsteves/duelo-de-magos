cd /tmp/claude-0/s/806285010649/scratchpad
rm -f dv?.log
for par in "0 1" "2 3";do for e in $par;do (for t in 1 2 3;do DSF=2 N=128 A=62 timeout 200 node dragvid.js 390x780 $e 1 > dv$e.log 2>&1;grep -q ^ok dv$e.log&&break;done)& done;wait;done;cat dv?.log
