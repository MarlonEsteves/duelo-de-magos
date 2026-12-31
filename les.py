import json
C=[];O=[]
for l in open('an_out.jsonl'):
    d=json.loads(l);d['n'] and (C if d['E']=='controle' else O).append(d)
for d in sorted(O,key=lambda d:d['E']): print(f"{d['E']:28} {100*d['w']/d['n']:.1f}%  n={d['n']} dados/part {d['dur']/d['n']:.0f}")
def soma(k,i=None):
    r={}
    for d in C:
        for a,b in d[k].items():
            q=r.setdefault(a,[0]*len(b));
            for j,x in enumerate(b): q[j]+=x
    return r
N=sum(d['n'] for d in C);print('controle',N)
for k in ['cla','mat','arma','el','conc']:
    print(k,{a:(round(100*b[0]/b[1],1),b[1]) for a,b in sorted(soma(k).items())})
print('buy',{a:(round(100*b[0]/b[1],1),'usa',round(100*b[1]/2/N),'por mago',round(b[2]/2/N,2)) for a,b in soma('buy').items()})
S={k:sum(d['S'][k] for d in C) for k in C[0]['S']};print('25 do elemento no dano',round(100*S['v']/S['t']),'% dados com vencedor',round(100*S['g']/S['n']),'dano por dado',round(S['t']/S['n'],1),'bloqueados por partida',round(S['bl']/N,1))
