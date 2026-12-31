# compara jeitos do dragão nos dois perfis: dfo.sh N "cfg"...
N=$1;shift;for z in "$@";do for n in .8 1;do echo "$z $n";done;done | xargs -P4 -L1 sh -c 'RG=/home/user/duelo/regras.js SORT=1 NOVA=1 SO=$1 timeout 55 node dfo.js '$N' $2 1 > df_$1_$2.t 2>&1;python3 - $1 $2 <<P
import sys,re,json
t=open("df_%s_%s.t"%tuple(sys.argv[1:])).read();d=json.loads(re.search("DR (.*)",t)[1])
print(re.search("MF.*",t)[0]);print(*sys.argv[1:],re.search(r"vence \d+%",t)[0],re.search(r"quase morto \d+%",t)[0],re.search("TURNOS.*",t)[0]," ".join("%s %d"%(k[:4],100*a/b) for k,(a,b) in sorted(d.items())))
P' _
