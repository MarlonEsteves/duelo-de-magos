h(){ NM="$1" C=crono P="$2" E=$3 VD=$4 AP=$5 SEG=${6:-13} NOVA=1 RG=$PWD/nov5.js timeout 40 node durr.js 4000 1 1 2>&1 | grep "rodadas com\|rror"; }
ler(){ python3 -c "
import json
for l in sorted(open('an_out.jsonl')):
    d=json.loads(l);print(d['E'].ljust(34),round(100*d['w']/d['n'],1),d['n'],'rod',round(d['dur']/d['n']/3,1))"; }
