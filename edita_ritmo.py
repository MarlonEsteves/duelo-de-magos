D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"FEIN:4,","FEIN:4,NVC:[1,3,4,5],")
r=s(r,"nv:[0,0,0,0],vn:","nv:[0,0,0,0],nc:[0,0,0,0],vn:")
r=s(r,"X.nv[e]=Math.min(4,X.nv[e]+1);","X.nc[e]++;X.nv[e]=Math.max(X.nv[e],this.NVC.filter(n=>X.nc[e]>=n).length);")
r=s(r,"const sobe=[.3,1.6,2.2,3,0][X.nv[e]],","const sobe=[.3,1.6,2.2,3,0][X.nv[e]]/Math.max(1,(this.NVC[X.nv[e]]||0)-X.nc[e]),")
r=s(r,"XPL:4,","XPL:6,");r=s(r,"LVCAM:2,","LVCAM:3,")
r=s(r," // nível de um elemento = quantas cartas dele comprou. 2: +2 de dano. 3: efeito do elemento. 4: dano cheio mesmo sem vencer"," // nível de um elemento: sobe com 1, 3, 4 e 5 cartas dele (NVC). 2: +2 de dano. 3: efeito do elemento. 4: dano cheio mesmo sem vencer")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"['g','Você segurou']","['g','Defendeu']")
open(D+'index.html','w').write(t)
m=open(S+'mc.js').read()
m=s(m,"if(rod===6)S.d6=","if(!A.re&&Math.max(...A.nc)&&Math.max(...A.nv)>1&&!A.cam){A.re=1;S.er=(S.er||0)+rod-1;S.en=(S.en||0)+1}if(!A.rm&&Math.max(...A.nv)>2&&!A.cam){A.rm=1;S.mr=(S.mr||0)+rod-1;S.mm=(S.mm||0)+1}if(rod===6)S.d6=")
m+="\nconsole.log('RIT caminho',(S.kr/S.kn).toFixed(1),(100*S.kn/S.J).toFixed(0)+'%','especialista',(S.er/S.en).toFixed(1),(100*S.en/S.J).toFixed(0)+'%','mestre',(S.mr/S.mm).toFixed(1),(100*(S.mm||0)/S.J).toFixed(0)+'%');"
open(S+'mc.js','w').write(m)
