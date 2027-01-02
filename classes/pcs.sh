# todas as cenas de passiva, em três partes: bash pcs.sh LxA
cd /tmp/claude-0/s/806285010649/scratchpad; K=($(node -e "console.log(Object.keys(require('./pas_cena.js')).join(' '))")); for i in 0 1 2; do L=(); for((j=i;j<${#K[@]};j+=3)); do L+=(${K[j]}); done; (timeout 115 node pas_cena.js ${1:-390x780} ${L[@]} > mzn/pc$i.txt 2>&1)& done 2>/dev/null; wait; cat mzn/pc?.txt | cut -c1-1100
