# cajado SR e EX dependem de carga: começam com 30, cada golpe gasta CJG; sem carga valem como cajado comum até recarregar com ouro ou cristal
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("sang:0,sgr:0,","sang:0,sgr:0,en:0,enk:'',esg:0,esk:'',")
r("SGM:100,podeSang(X)","""SGM:100,
 // carga do cajado SR ou EX
 CJE:30,CJG:3,CJO:20,CJC:4,raroC(X){return!!X.arma&&X.nl>=(X.jo?11:3)},fraco1(X){return X.jo?5:1},
 vazioC(X){return!!X.esg&&X.esk===X.arma},// o cajado está sem carga, valendo como comum
 cargaC(X){return this.raroC(X)?X.enk===X.arma+X.nl?X.en:this.CJE:0},
 gastaC(X,n){if(X.esg&&X.esk!==X.arma)X.esg=0;if(!this.raroC(X))return;X.en=Math.max(0,this.cargaC(X)-n*this.CJG);X.enk=X.arma+X.nl;if(!X.en){X.esg=X.nl;X.esk=X.arma;X.enk='';X.nl=this.fraco1(X)}},
 podeRec(X,q='o'){return(this.vazioC(X)||this.raroC(X)&&this.cargaC(X)<this.CJE)&&(q==='o'?X.ouro>=this.CJO:Math.max(...X.atk)>=this.CJC)},
 recarrega(X,q='o'){if(!this.podeRec(X,q))return false;if(q==='o')X.ouro-=this.CJO;else X.atk[X.atk.indexOf(Math.max(...X.atk))]-=this.CJC;if(this.vazioC(X)){X.nl=Math.max(X.nl,X.esg);X.esg=0}X.en=this.CJE;X.enk=X.arma+X.nl;return true},
 podeSang(X)""")
r("guarda(X,mags,vals){","guarda(X,mags,vals){this.gastaC(X,mags.filter(e=>e<4).length);")
r("podeSubir(X){return!X.jo&&","podeSubir(X){return!X.jo&&!this.vazioC(X)&&")
r(" lojaSo(X,n,rnd=Math.random){"," lojaSo(X,n,rnd=Math.random){if(this.vazioC(X)||this.raroC(X)&&this.cargaC(X)<10)this.recarrega(X,'o');")
open(F,'w').write(t)
