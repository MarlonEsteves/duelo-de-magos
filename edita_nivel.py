S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(a,b,n=1):
    global r
    assert r.count(a)==n,(r.count(a),a[:100]);r=r.replace(a,b)
r=open(S+'v12_regras.js').read()
s("DUELD:1,CACD:1.25,ROUBO:8,VAMP:1/2,VENENO:3,","NLMAX:3,VLOJA:10,FORJA:[0,20,40],FCAJ:{vampiro:[.75,1,1.5],mercenario:[8,12,16],perfurante:[1,2,3],veneno:[4,6,8],cacador:[1.5,1.75,2],critico:[1.5,2,2.25]},DUELM:[1,2,2],")
s("NLMAX:3,VLOJA","NLMAX:3,VLOJA");s("CRIT:1.5,","")
s("arma:null,pecas:0","arma:null,nl:0,pecas:0")
s(" // mercenário e perfurante somam DUELD de dano contra o outro mago\n extra(A){return A.arma==='mercenario'||A.arma==='perfurante'?this.DUELD:0}"," // força do cajado no nível dele (1 a 3). Mercenário e perfurante também somam dano contra o outro mago\n fc(X,l=X.nl){return this.FCAJ[X.arma][l-1]},\n extra(A){return A.arma==='mercenario'?this.DUELM[A.nl-1]:A.arma==='perfurante'?this.fc(A):0}")
s("*(this.CRIT-1)):0)","*(this.fc(A)-1)):0)")
s("Math.ceil(r[q]*this.VAMP)","Math.ceil(r[q]*this.fc(Z))");s("Math.min(this.ROUBO,W.ouro)","Math.min(this.fc(Z),W.ouro)")
s("{W.veneno=3;r.veneno=true}","{W.veneno=3;W.vf=this.fc(Z);r.veneno=true}");s("v=X.veneno?this.VENENO:0","v=X.veneno?X.vf:0")
s("X.arma==='critico'&&v===6?this.CRIT:1","X.arma==='critico'&&v===6?this.fc(X):1");s("X.arma==='cacador'?this.CACD:1","X.arma==='cacador'?this.fc(X):1")
s(" // desmontar devolve VOLTA peças. Montar outro por cima também, porque o antigo é desmontado\n desmonta(X){if(!X.arma)return false;X.arma=null;X.pecas+=this.VOLTA;return true}"," // desmontar devolve VOLTA peças por nível, a metade. Montar outro por cima também, porque o antigo é desmontado\n volta(X){return X.arma?this.VOLTA*X.nl:0},\n desmonta(X){if(!X.arma)return false;X.pecas+=this.volta(X);X.arma=null;X.nl=0;return true},\n // peças ficam sempre à venda na loja por VLOJA, quantas o mago quiser. Mais PECAS peças e o ouro da forja sobem o cajado um nível, até NLMAX\n loja(X){if(X.ouro<this.VLOJA)return false;X.ouro-=this.VLOJA;X.pecas++;return true},\n forja(X){return this.FORJA[X.nl]},\n podeSubir(X){return!!X.arma&&X.nl<this.NLMAX&&X.pecas>=this.PECAS&&X.ouro>=this.forja(X)},\n sobe(X){if(!this.podeSubir(X))return false;X.ouro-=this.forja(X);X.pecas-=this.PECAS;X.nl++;return true},\n // o computador compra peças com o ouro que sobra, guardando uma reserva\n lojaSo(X,n,rnd=Math.random){let k=0;const falta=()=>X.arma?X.nl<this.NLMAX?this.PECAS-X.pecas:0:this.PECAS-X.pecas,res=X.arma?25:12;while(falta()>0&&X.ouro-this.VLOJA>=res&&rnd()<.4+n*.6){this.loja(X);k++}return k}")
s("X.pecas+this.VOLTA>=this.PECAS&&this.visto","X.pecas+this.volta(X)>=this.PECAS&&this.visto")
s("monta(X,tipo){if(X.pecas<this.PECAS)return false;this.desmonta(X);X.pecas-=this.PECAS;X.arma=tipo;return true}","monta(X,tipo){if(X.arma===tipo)return this.sobe(X);if(X.pecas<this.PECAS)return false;this.desmonta(X);X.pecas-=this.PECAS;X.arma=tipo;X.nl=1;return true}")
s("c.peca?(X.arma?(X.arma!=='perfurante'&&X.pecas<this.PECAS-this.VOLTA&&O.def.reduce((a,b)=>a+b,0)>=9?2.6:.2)","c.peca?(X.arma?(X.nl<this.NLMAX&&X.pecas<this.PECAS?2.2:.2)")
assert r.count(',{olho:true,v:10}')==1;r=r.replace(',{olho:true,v:10}','')
# transmutação: passa os cristais de ataque de um elemento para outro; além da carta, paga TROCAC de ouro por cristal
s("{escudo:true,v:15})","{escudo:true,v:15},{trans:true,v:this.VTRANS})")
s("bag:{refl:0,escudo:0,olho:0}","bag:{refl:0,escudo:0,olho:0,trans:0}")
s("else if(c.olho)X.bag.olho++;","else if(c.olho)X.bag.olho++;else if(c.trans)X.bag.trans++;")
s("X.bag.olho?.3:Math.min(5,(4+Math.max(...X.atk))*.28)","c.trans?(X.bag.trans?.2:this.presa(X,O)?5.5:Math.max(...X.atk)>9?2.6:.8):X.bag.olho?.3:Math.min(5,(4+Math.max(...X.atk))*.28)")
s(" podeUsar(X,k){return "," podeUsar(X,k){if(k==='trans')return X.bag.trans>0&&X.atk.some(a=>a>0&&this.custoT(a)<=X.ouro);return ")
s(" usa(X,k){"," custoT(n){return n*this.TROCAC},\n // o elemento forte de X está preso no manto que ele já viu em O\n presa(X,O){const e=X.atk.indexOf(Math.max(...X.atk));return X.atk[e]>=6&&this.manto(O)===e&&O.def[e]>=3},\n transmuta(X,a,b){const n=X.atk[a];if(a===b||n<1||X.bag.trans<1||X.ouro<this.custoT(n))return 0;X.ouro-=this.custoT(n);X.bag.trans--;X.atk[a]=0;X.atk[b]+=n;return n},\n // o computador só usa quando está preso no manto do outro, e vai para o elemento em que já é mais forte\n transSo(X,O,n=1,rnd=Math.random){const V=this.visto(O);if(!X.bag.trans||!this.presa(X,V)||rnd()>.3+n*.7)return null;const a=X.atk.indexOf(Math.max(...X.atk)),b=[0,1,2,3].filter(e=>e!==a).sort((p,q)=>X.atk[q]+X.nv[q]*2-V.def[q]-X.atk[p]-X.nv[p]*2+V.def[p])[0],k=this.transmuta(X,a,b);return k?[a,b,k]:null},\n usa(X,k){")
s("VLOJA:10,","VLOJA:10,VTRANS:20,TROCAC:2,")
open('/home/user/duelo/regras.js','w').write(r);open(S+'regf.js','w').write(r.replace("T=500","T=150"))
for f in['mf.js','mc.js']:
    m=open(S+f).read()
    if 'transSo' not in m:
        b="if(est!=='sembag')M.usaSo(A,B,1);";print(f,m.count(b));m=m.replace(b,"{const Z=est==='semtrans'?0:est==='tt'?(()=>{const o=A.atk.indexOf(Math.max(...A.atk)),z=[0,1,2,3].filter(e=>e!==o)[rn(3)];return A.bag.trans&&M.transmuta(A,o,z)})():M.transSo(A,B,1);if(Z)S.tz=(S.tz||0)+1;M.transSo(B,A,n)}"+b)
        m=m.replace("if(est==='semelem')return M.compras","if(est==='semtrans')return M.compras(X,O,cs.map(c=>c.trans?{...c,v:999}:c),rod,1,px);if(est==='tt'){const z=M.compras(X,O,cs,rod,1,px);cs.forEach((c,i)=>{if(c.trans&&!z.some(m=>m.i===i))z.unshift({i,op:0,onde:'atk'})});return z}if(est==='semelem')return M.compras",1)+"\nconsole.log('TRANS',((S.tz||0)/S.J).toFixed(2));"
        open(S+f,'w').write(m)
    if 'lojaSo' not in m:
        a="for(const m of b)M.compra(B,cs[m.i],m.op,m.onde);";assert m.count(a)==1
        m=m.replace(a,a+"if(est!=='semloja')M.lojaSo(A,1);M.lojaSo(B,n);if(est!=='semnivel')M.sobe(A);M.sobe(B);{const Z=S.OU||(S.OU={}),z=Z[rod]||(Z[rod]=[0,0,0,0,0,0]);z[0]++;z[1]+=A.ouro;z[2]+=B.ouro;z[3]+=A.nl;z[4]+=B.nl}")
        m+="\n;{const l=[];for(const r in S.OU){const z=S.OU[r];if(z[0]>=+process.argv[2]*.1)l.push(r+': '+z.slice(1,3).map(x=>(x/z[0]).toFixed(0)).join('/')+' n'+(z[3]/z[0]).toFixed(1))}console.log('OURO '+l.join(' | '))}"
        open(S+f,'w').write(m)
