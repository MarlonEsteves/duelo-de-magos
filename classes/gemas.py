import random
from itertools import permutations
def f(t):
    a,b,c=t;s=set()
    if a==b==c:return None
    if a<=b<=c:s.add('S')
    if a>=b>=c:s.add('D')
    if b>a and b>c:s.add('P')
    if b<a and b<c:s.add('V')
    if a==c:s.add('E')
    return s
def sim(modo,N=60000,R=10):
    g=[0]*R;cheio=0;pri=[]
    for _ in range(N):
        L=set();full=None
        for r in range(R):
            d=[random.randint(1,6) for _ in range(3)]
            if len(set(d))==1:
                falta=set('SDPVE')-L;novo={random.choice(sorted(falta))} if falta else set()
                L|=novo
            else:
                ops=[f(d)] if modo=='sorte' else [f(p) for p in set(permutations(d))]
                if modo=='acaso':ops=[random.choice(ops)]
                # bom: prefere o que nao repete; guarda S e D (sempre possiveis) para o fim
                def nota(s):
                    rep=bool(s&L) ;return (not rep, len(s-L), 'E' in s, bool(s&{'P','V'}))
                s=max(ops,key=nota)
                if s&L:L=set()|s
                else:L|=s
            g[r]+=len(L)
            if len(L)==5:
                full=full or r+1;L=set()
        if full:cheio+=1;pri.append(full)
    print(modo,'gemas/rodada',[round(x/N,1) for x in g],'completou em 10:',round(100*cheio/N),'% media rodada',round(sum(pri)/max(1,len(pri)),1))
for m in('sorte','acaso','bom'):sim(m)
