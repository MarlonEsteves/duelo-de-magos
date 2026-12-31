D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"refl:false,cam:null,","refl:false,cam:null,manOn:false,manFoi:false,ctOn:false,")
r=s(r,"ARC:4,","ARC:4,REN:20,")
r=s(r,"primo:false,primos:this.tem(X)}}","primo:false,primos:this.tem(X),manOn:false}}")
r=s(r,"if(b===(a+1)%4)return{eu:0,","let ga=b===(a+1)%4,gb=a===(b+1)%4;if(this.usa(A,'feiticeiro')!==this.usa(B,'feiticeiro'))[ga,gb]=[gb,ga];if(ga)return{eu:0,")
r=s(r,"if(a===(b+1)%4)return{eu:this","if(gb)return{eu:this")
r=s(r,"let ve=0,vl=0;","let ve=0,vl=0;if(A.ctOn&&r.eu){vl=r.eu;r.eu=0;r.ceu=vl;if(r.g==='ele')r.g=null}if(B.ctOn&&r.ele){ve=r.ele;r.ele=0;r.cele=ve;if(r.g==='eu')r.g=null}")
r=s(r,"if(A.refl&&r.eu>1){vl=Math.floor(r.eu/2);r.eu-=vl}if(B.refl&&r.ele>1){ve=Math.floor(r.ele/2);r.ele-=ve}","if(A.refl&&r.eu>1){const t=Math.floor(r.eu/2);vl+=t;r.eu-=t}if(B.refl&&r.ele>1){const t=Math.floor(r.ele/2);ve+=t;r.ele-=t}")
r=s(r,"r.volta={eu:ve,ele:vl};","r.volta={eu:ve,ele:vl};r.ren={eu:this.renasce(A),ele:this.renasce(B)};")
r=s(r," podeCam(X){",""" // manobra: uma vez por partida, em segredo, só naquela rodada. feiticeiro: inverte quem vence; druida: se cair, volta com REN; guardiao: o maior golpe contra ele volta inteiro; arcanista: toma as cargas do outro antes da luta
 usa(X,cam){return X.manOn&&X.cam===cam},
 podeMan(X){return!!X.cam&&!X.manFoi},
 manobra(X){if(!this.podeMan(X))return false;X.manFoi=X.manOn=true;return true},
 renasce(X){if(X.vida>0||!this.usa(X,'druida'))return false;X.vida=this.REN;X.manOn=false;return true},
 rouba(A,B){const a=this.usa(A,'arcanista'),b=this.usa(B,'arcanista'),x=A.cargas,y=B.cargas;if(a&&b){A.cargas=y;B.cargas=x}else if(a){A.cargas=[...x,...y].slice(0,this.MAXC);B.cargas=[]}else if(b){B.cargas=[...y,...x].slice(0,this.MAXC);A.cargas=[]}return{eu:a?y.length:0,ele:b?x.length:0}},
 // dado em que o contragolpe de X age: o maior golpe contra ele
 contra(X,O,vals,mx,mo,so=-1){let k=-1,m=0;if(this.usa(X,'guardiao'))vals.forEach((v,i)=>{if(mo[i]===4)return;const d=this.choque1(v,mx[i],mo[i],X,O,0,so===i?this.carga(O,mo[i]):0).eu;if(d>m){m=d;k=i}});return k},
 manSo(X,O,n,rnd=Math.random){if(!this.podeMan(X))return false;const q=O.cargas.length,p={feiticeiro:.4,druida:X.vida<28?.85:0,guardiao:q>1?.55:X.vida<30?.4:.03,arcanista:q>2?.85:q>1?.5:0}[X.cam];return rnd()<p*(.5+n/2)&&this.manobra(X)},
 // desempate: um dado só, sem proteções da rodada, para sempre haver um vencedor
 desempate(A,B){for(const X of[A,B]){X.vida=1;X.escudo=X.primo=X.refl=X.seloOn=X.manOn=X.ctOn=false;X.selo=null}},
 podeCam(X){""")
r=s(r,"X.vida=Math.max(0,X.vida-q-v);const d=","X.vida=Math.max(0,X.vida-q-v);const re=this.renasce(X);X.manOn=X.ctOn=false;const d=")
r=s(r,"return{q,v,d}","return{q,v,d,re}")
open(D+'regras.js','w').write(r)
m=open(S+'mc.js').read()
m=s(m,"{A.vida=B.vida=1;fin=true;continue}","{M.desempate(A,B);if(fin&&Math.random()<.02)S.tr=(S.tr||0)+1;fin=true;continue}")
i=m.index("const v=Array.from({length:fin?1:3}");m=m[:i]+"if(!fin){if(est!=='semman'&&M.manSo(A,B,1))S.mA=(S.mA||0)+1;M.manSo(B,A,n)}"+m[i:]
i=m.index("const aA=M.alvo(");m=m[:i]+"{const ro=M.rouba(A,B);if(ro.eu)zb.s=-1;if(ro.ele)za.s=-1}const kA=M.contra(A,B,v,za.m,zb.m,zb.s),kB=M.contra(B,A,v,zb.m,za.m,za.s);"+m[i:]
m=s(m,"A.seloOn=i===aA;","A.ctOn=i===kA;B.ctOn=i===kB;A.seloOn=i===aA;")
m+="\nconsole.log('manobras',((S.mA||0)/S.J).toFixed(2));"
open(S+'mc.js','w').write(m)
