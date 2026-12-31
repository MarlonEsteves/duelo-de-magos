# pinta o que ficou faltando e recorta o que ainda não foi recortado, um pesado por vez
import json,subprocess as s,os
D='/home/user/duelo/arte/';T=[x for x in json.load(open('l4.json')) if x['o']!='costask.png']
def corta():
    ic=[];ct=[]
    fx=[x['o'][:-4] for x in T if x['o'].startswith('fx_') and os.path.exists(x['o']) and not os.path.exists(D+x['o'][:-4]+'.webp')]
    if fx:s.run(['python3','fx.py',*fx])
    for n in [x['o'][:-4] for x in T if not x['o'].startswith('fx_')]+['mago_fk']:
        w=n[:-1] if n.endswith('k') else n
        if os.path.exists(n+'.png') and not os.path.exists(D+w+'.webp'):(ic if n.startswith(('i_','fundo')) else ct).append(n if n.startswith(('i_','fundo')) else w)
    if ic:s.run(['python3','icones.py',*ic])
    if ct:s.run(['ve/bin/python','corta.py',*ct])
corta()
for volta in range(4):
    f=[x for x in T if not os.path.exists(x['o'])]
    if not f:break
    f.sort(key=lambda x:not x['o'].startswith(('fx_','fs_')))
    for i in range(0,len(f),6):
        json.dump(f[i:i+6],open('lt.json','w'));s.run(['ve/bin/python','lote.py','lt.json'],stdout=open('lt.log','w'),stderr=s.STDOUT);corta();print('REPESCA',[x['o'] for x in f[i:i+6] if os.path.exists(x['o'])],flush=True)
print('FIM',flush=True)
