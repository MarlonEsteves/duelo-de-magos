# monstro vencido solta um pedaço de cajado e um de escudo. O pedaço só serve no cajado dele; cajado sem classe cai mais, o de classe é raro
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("arma:null,nl:0,pecas:0,pesc:0,","arma:null,nl:0,pecas:0,pesc:0,ped:{},pede:{},")
r(" forja(X){",""" // pedaços: ped = de cada cajado; pede = de cada escudo (com 2 iguais ele fica pronto na bag; o do Selo vira peça de selo)
 CHCAJ:{comum:4,classe:1},CHESC:{escudo:4,pesc:4,refl:3,primo:1},
 deClasse(k){return Object.values(this.CAJCL).includes(k)},
 tira1(w,rnd){let x=rnd()*Object.values(w).reduce((a,b)=>a+b,0);for(const k in w){x-=w[k];if(x<0)return k}return Object.keys(w)[0]},
 espolio(X,so,rnd=Math.random){const caj=this.tira1(Object.fromEntries(this.CAJADOS.map(k=>[k,this.deClasse(k)?this.CHCAJ.classe:this.CHCAJ.comum])),rnd);X.ped[caj]=(X.ped[caj]||0)+1;if(so)return{caj};const esc=this.tira1(this.CHESC,rnd);let pronto=false;if(esc==='pesc'){X.pesc++;pronto=X.pesc%this.PESC===0}else{X.pede[esc]=(X.pede[esc]||0)+1;if(X.pede[esc]>=2){X.pede[esc]=0;pronto=true;if(esc==='primo')X.primos++;else X.bag[esc]++}}return{caj,esc,pronto}},
 // peças que contam para o cajado k: as comuns e os pedaços dele
 jun(X,k){return X.pecas+(X.ped[k]||0)},
 junta(X){return Math.max(...this.CAJADOS.map(k=>this.jun(X,k)))},
 paga(X,k){const p=Math.min(this.PECAS,X.ped[k]||0);X.ped[k]=(X.ped[k]||0)-p;X.pecas-=this.PECAS-p},
 forja(X){""")
r("X.nl<this.NLMAX&&X.pecas>=this.PECAS&&X.ouro>=this.forja(X)","X.nl<this.NLMAX&&this.jun(X,X.arma)>=this.PECAS&&X.ouro>=this.forja(X)")
r("X.ouro-=this.forja(X);X.pecas-=this.PECAS;X.nl++","X.ouro-=this.forja(X);this.paga(X,X.arma);X.nl++")
r("X.nl<this.NLMAX?this.PECAS-X.pecas:0:this.PECAS-X.pecas,res=","X.nl<this.NLMAX?this.PECAS-this.jun(X,X.arma):0:this.PECAS-this.junta(X),res=")
r("if(X.arma||X.pecas>=this.PECAS){const z","if(X.arma||this.junta(X)>=this.PECAS){const z")
r("if(X.pecas<this.PECAS)return false;this.desmonta(X);X.pecas-=this.PECAS;","if(this.jun(X,tipo)<this.PECAS)return false;this.desmonta(X);this.paga(X,tipo);")
r("Math.max(0,this.PECAS-X.pecas),g=","Math.max(0,this.PECAS-this.junta(X)),g=")
i=t.index(" montaSo(X,O,");j=t.index("\n",i)
t=t[:i]+""" montaSo(X,O,rnd=Math.random){if(X.arma||this.junta(X)<this.PECAS)return false;const po=this.CAJADOS.filter(k=>this.jun(X,k)>=this.PECAS),cl=this.CAJCL[X.cam];if(po.includes(cl)&&!this.w(X).livre&&rnd()<.6)return this.monta(X,cl);const q=this.w(X).caj,d=this.visto(O).def.reduce((a,b)=>a+b,0);if(q){const z={...q,perfurante:q.perfurante+d*.12,cacador:X.level<4?q.cacador:-9};return this.monta(X,Object.keys(z).filter(k=>po.includes(k)).sort((a,b)=>z[b]-z[a])[0]||po[0])}if(d>=9&&po.includes('perfurante'))return this.monta(X,'perfurante');const l=po.filter(k=>k!=='perfurante'&&(k!=='cacador'||X.level<4)),u=l.length?l:po;return this.monta(X,u[Math.floor(rnd()*u.length)])},"""+t[j:]
open(F,'w').write(t)
