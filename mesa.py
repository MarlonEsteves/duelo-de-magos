import random as R, itertools as I
R.seed(1); d=lambda:R.randint(1,6)
# 1) regra que propus, só ataque/defesa: dano dos dois lados em TODAS as combinações
dif=tot=zero=0
for D in I.product(range(1,7),repeat=3):
  for a in I.product('AD',repeat=3):
    for b in I.product('AD',repeat=3):
      s=lambda e,k:sum(v for v,x in zip(D,e) if x==k)
      x=max(0,s(a,'A')-s(b,'D'));y=max(0,s(b,'A')-s(a,'D'));tot+=1;dif+=x!=y;zero+=(x==y==0)
print('regra antiga: combinacoes',tot,'com dano diferente entre os dois:',dif,'sem dano nenhum: %.0f%%'%(100*zero/tot))
# 2) dado a dado: A>M causa v; D>A devolve 3; M>D causa 3; AA os dois levam v; DD vai para o pote; MM moeda, perdedor leva 3
def eq(v): return R.choices('ADM',[3,v,3])[0]
def jog(est,V):
  e=[est(v) for v in V]
  if e.count('D')==3: e[V.index(min(V))]='A'
  return e
def luta(e1,e2,vida=20):
  h=[vida,vida];pote=0;n=0;moeda=0
  while min(h)>0 and n<300:
    n+=1;V=[d() for _ in range(3)];V[V.index(max(V))]+=pote;pote=0;a,b=jog(e1,V),jog(e2,V)
    for v,x,y in zip(V,a,b):
      if x==y=='A':h[0]-=v;h[1]-=v
      elif x==y=='D':pote+=v
      elif x==y=='M':h[R.random()<.5]-=3;moeda+=1
      else:
        g={('A','M'):(1,v),('D','A'):(1,3),('M','D'):(1,3)}.get((x,y)); 
        if g:h[1]-=g[1]
        else:h[0]-={('M','A'):v,('A','D'):3,('D','M'):3}[(x,y)]
  return n,(h[0]>0)-(h[1]>0),moeda
S={'le o valor':eq,'sempre ataca':lambda v:'A','sempre defende':lambda v:'D','sempre magia':lambda v:'M','alto ataca, baixo defende':lambda v:'A' if v>3 else 'D','alto defende, baixo magia':lambda v:'D' if v>3 else 'M'}
def r(p,q,N=20000):
  L=[luta(S[p],S[q]) for _ in range(N)];k=sorted(x[0] for x in L);w=sum(x[1]>0 for x in L);l=sum(x[1]<0 for x in L)
  print(f'{p} x {q}: rodadas mediana {k[N//2]} p95 {k[int(N*.95)]} max {k[-1]} | vence {100*w/N:.0f}% perde {100*l/N:.0f}% empata {100*(N-w-l)/N:.0f}% | moedas por luta {sum(x[2] for x in L)/N:.1f}')
for p in S:r(p,p)
print()
for q in list(S)[1:]:r('le o valor',q)
r('alto defende, baixo magia','alto ataca, baixo defende');r('sempre ataca','alto defende, baixo magia')
