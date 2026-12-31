# três fases: começo solto, meio com classe e Transmutação, fim com o dragão. Roda depois do regra_classe.py
import sys
p=sys.argv[1] if len(sys.argv)>1 else '/home/user/duelo/regras.js';t=open(p).read()
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
i=t.index("VITS:[");j=t.index("]",i)+1
t=t[:i]+"VITS:[['primo','primo','refl','refl','escudo','escudo','escudo','pesc','pesc','pesc'],['trans','trans','trans','trans','primo','primo','primo','refl','refl','refl'],['primo','primo','primo','primo','refl','refl','refl','refl','trans','trans']]"+t[j:]
s("oferta(k,rnd=Math.random){this.VIT=this.VITS[Math.floor(rnd()*this.VITS.length)];","oferta(k,rnd=Math.random,rod=1){const vs=this.VITS[rod<4?0:rod<this.RDRAG?1:2];this.VIT=vs[Math.floor(rnd()*vs.length)];")
s("escudo:15,pesc:this.VLOJA}[this.VIT]","escudo:15,pesc:this.VLOJA,trans:this.VTRANS}[this.VIT]")
# Transmutação leva também as cartas (o domínio) para o elemento novo
s("X.atk[a]=0;X.atk[b]+=n;return n}","X.atk[a]=0;X.atk[b]+=n;X.nc[b]+=X.nc[a];X.nc[a]=0;for(const e of[a,b])X.nv[e]=this.NVC.filter(q=>X.nc[e]>=q).length;return n}")
s(" transSo(X,O,n=1,rnd=Math.random){"," foraCl(X){const b=this.AFEL[X.cam];if(b===undefined)return-1;let m=-1;X.atk.forEach((v,e)=>{if(e!==b&&v>=5&&v<=X.atk[b]*1.3&&(m<0||v>X.atk[m]))m=e});return m},\n transSo(X,O,n=1,rnd=Math.random){const fc=this.foraCl(X);if(fc>=0&&X.bag.trans&&rnd()<.4+n*.6){const b=this.AFEL[X.cam],k=this.transmuta(X,fc,b);if(k)return[fc,b,k]}")
s("ja=z==='primo'?X.primos:","ja=z==='trans'?X.bag.trans||this.foraCl(X)<0:z==='primo'?X.primos:")
# os quatro prêmios do dragão
s("DPR:{dano:30,menos:3,apoio:8}","DPR:{dano:6,menos:1,apoio:1}");s("furia:[25,20,15,11]","furia:[14,11,8,6]");s("DOURO:60","DOURO:75")
s("(this.DOURO+(g('dano')?this.DPR.dano:0))","this.DOURO");s("this.DXP+(g('apoio')?this.DPR.apoio:0)","this.DXP");s("cri=g('menos')?this.DPR.menos:0","cri=g('dano')?this.DPR.dano:0,primo=g('menos')?1:0,refl=g('apoio')?1:0")
s("return{ouro,xp,cri,rara,el","return{ouro,xp,cri,rara,primo,refl,el")
s("const z=r[k];if(z.rara)","const z=r[k];X.primos+=z.primo;X.bag.refl+=z.refl;if(z.rara)")
# o dragão solta um cajado para cada um: o nível vem na sorte (o mesmo para os dois) e cada um escolhe qual quer. Nunca vem abaixo do que a pessoa já tem
s(" pagaDragao(A,B,mo){const p=this.premios(mo),"," SORTECAJ:[[2,.4],[3,.4],[4,.2]],\n sorteCaj(rnd=Math.random){let x=rnd();for(const[n,q]of this.SORTECAJ){x-=q;if(x<0)return n}return 3},\n ganhaCaj(X,k,n){X.arma=k;X.nl=n},\n pagaDragao(A,B,mo){const sorte=this.sorteCaj(),p=this.premios(mo),")
s("rara=g('fim')?1:0","caj=Math.min(4,Math.max(sorte,X.nl)+(g('fim')?1:0))");s("cri,rara,primo","cri,caj,primo")
i=t.index("if(z.rara){");j=t.index("}",i)+1
t=t[:i]+"if(X.ia||k)this.ganhaCaj(X,X.arma||this.CAJCL[X.cam]||'perfurante',z.caj);"+t[j:]
s("return{p,r}}","return{p,r,sorte}}")
# em cada critério, quem ganha leva o prêmio de primeira linha e o outro, o de segunda
s("DPR:{dano:6,menos:1,apoio:1}","DPR:{dano:[6,3],fim:[40,20]}")
i=t.index("return{ouro,xp,cri");a=t.rindex("const g=x=>",0,i)
t=t[:a]+"const g=x=>p[x]===k||p[x]===2,ouro=Math.round((this.DOURO+this.DPR.fim[g('fim')?0:1])*(X.arma==='mercenario'?this.MDR:1)),xp=this.DXP,cri=this.DPR.dano[g('dano')?0:1],m=g('menos'),a=g('apoio'),caj=Math.max(sorte,A.nl,B.nl);return{ouro,xp,cri,caj,m,a,el:this.forte(X)}})"+t[t.index("})",i)+2:]
s("X.primos+=z.primo;X.bag.refl+=z.refl;","if(z.m)X.primos++;else X.bag.escudo++;if(z.a)X.bag.refl++;else X.pocoes.push(this.CURA2);")
s("DUELM:[1,2,2]","DUELM:[1,2,2,3]")
# prêmios por dragão: o Celestial dá defesa, o Abissal dá ataque. [primeira linha, segunda linha] de cada critério
s("DPR:{dano:[6,3],fim:[40,20]}","DPR:{celestial:{dano:[{refl:1},{escudo:1}],fim:[{ouro:40},{ouro:20}],menos:[{primo:1},{escudo:1}],apoio:[{cura:2},{cura:1}]},abissal:{dano:[{cri:6},{cri:3}],fim:[{ouro:40},{ouro:20}],menos:[{refl:1},{cri:2}],apoio:[{carga:2},{carga:1}]}}")
i=t.index("const g=x=>p[x]===k");j=t.index("return{ouro,xp,cri",i);j=t.index("}",j)+1
t=t[:i]+"const w={ouro:0,cri:0,refl:0,escudo:0,primo:0,cura:0,carga:0};for(const x in this.DPR[mo.dr]){const o=this.DPR[mo.dr][x][p[x]===k||p[x]===2?0:1];for(const q in o)w[q]+=o[q]}w.ouro=Math.round((this.DOURO+w.ouro)*(X.arma==='mercenario'?this.MDR:1));return{...w,xp:this.DXP,caj:Math.max(sorte,A.nl,B.nl),el:this.forte(X)}"+t[j:]
s("if(z.m)X.primos++;else X.bag.escudo++;if(z.a)X.bag.refl++;else X.pocoes.push(this.CURA2);","X.primos+=z.primo;X.bag.escudo+=z.escudo;X.bag.refl+=z.refl;for(let i=0;i<z.cura;i++)X.pocoes.push(this.CURA2);if(z.carga)X.cargas=[...X.cargas,...Array(z.carga).fill(6)].sort((a,b)=>b-a).slice(0,this.MAXC);")
open(p,'w').write(t)
