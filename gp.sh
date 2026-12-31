cd /tmp/claude-0/s/806285010649/scratchpad
rm -f t46/gp.txt
for f in 0 1;do N=$((118+f*14)); DSF=2 N=$N timeout 280 node golpep.js 390x844 0 $f >> t46/gp.txt 2>&1 & DSF=2 N=$N timeout 280 node golpep.js 390x844 1 $f >> t46/gp.txt 2>&1 & wait;done; echo pronto >> t46/gp.txt
