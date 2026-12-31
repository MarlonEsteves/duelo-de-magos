# resumo: % de primeira de cada fase por classe
cp /home/user/duelo-de-magos/regras.js rr.js; RF=rr.js python3 regra_reinos.py || exit 1
echo $1 | tr ' ' '\n' | xargs -P4 -I{} sh -c "RG=./rr.js CJ={} timeout 100 node jorc.js ${2:-20} .8 > j_{}.txt 2>&1"
python3 - $1 <<'P'
import sys,re
D=[re.findall(r'^ ?\d+ (.{12}).*?tent ([\d.]+) de primeira (\d+)% nível ([\d.]+).*?peças ([\d.]+)(?: rod ([\d.]+))?',open(f'j_{c}.txt').read(),re.M) for c in sys.argv[1:]]
for L in zip(*D):print(L[0][0],' '.join(f'{x[2]:>3}%/{x[1]:<4}' for x in L),'| media %3d'%(sum(int(x[2]) for x in L)/len(L)),'nv',L[0][3],'pç',L[0][4],'rod',L[0][5])
for c in sys.argv[1:]:print(c,re.findall('partidas no total.*',open(f'j_{c}.txt').read()))
P
