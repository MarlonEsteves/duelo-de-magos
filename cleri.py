# Clérigo: cura no fim da rodada; com mais da metade da vida, a cura vira escudo de luz. Começa pelas regras, depois a tela (cleri_ui.py)
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("piromante:.25},","piromante:.25,clerigo:.35},")
r("piromante:'perfurante'},NCL:2","piromante:'perfurante',clerigo:'vampiro'},NCL:2");r("'bruxo','piromante'],LVCAM","'bruxo','piromante','clerigo'],LVCAM")
r("piromante:1},MTB:70","piromante:1,clerigo:0},CLC:[24,27,30,33],CLX:60,MTB:70")
r("'bruxo','piromante','critico','vampiro'],EQK","'bruxo','piromante','clerigo','critico','vampiro'],EQK");r("piromante:3,xama:6}","piromante:3,clerigo:2,xama:6}")
r("mrc:0,est:0,met:0,","mrc:0,est:0,luz:0,met:0,")
r("let ve=0,vl=0;","let ve=0,vl=0,le=0,ld=0;");r("r.vive={eu:this.tira(A,r.eu+ve),ele:this.tira(B,r.ele+vl)}","r.vive={eu:this.tira(A,r.eu+ve+ld),ele:this.tira(B,r.ele+vl+le)}")
# a luz segura antes da Couraça, em todo lugar onde a Couraça segura
r("const c=Math.min(O.cour||0,d-Math.round(d*this.fura(X)));if(c>0){O.cour-=c;d-=c}","const pf=Math.round(d*this.fura(X)),lz=this.gastaL(O,d-pf);if(lz){d-=lz;r['rl_'+k]=lz;const q=this.voltaL(lz,O);if(q){r['rv_'+k]=q;vb(X,q,k)}}const c=Math.min(O.cour||0,Math.max(0,d-pf));if(c>0){O.cour-=c;d-=c}")
r("{const c=Math.min(X.cour||0,r[k]-Math.round(r[k]*this.fura(X===A?B:A)));if(c>0)","{const pf=Math.round(r[k]*this.fura(X===A?B:A)),lz=this.gastaL(X,r[k]-pf);if(lz){r[k]-=lz;r['luz_'+k]=lz;r.log[k].push(['luz',-lz]);const q=this.voltaL(lz,X);if(q){r['lv_'+k]=q;if(k==='eu')le=q;else ld=q}}const c=Math.min(X.cour||0,Math.max(0,r[k]-pf));if(c>0)")
r("r.cou=Math.min(X.cour||0,r.leva);r.leva-=r.cou;return r}","r.luz=this.gastaL(X,r.leva);r.leva-=r.luz;r.lv=this.voltaL(r.luz,X);r.volta+=r.lv;r.cou=Math.min(X.cour||0,r.leva);r.leva-=r.cou;return r}")
r("const cou=Math.min(X.cour||0,g);return{leva:g-cou,bl,volta,cou}","const luz=this.gastaL(X,g);g-=luz;const lv=this.voltaL(luz,X);volta+=lv;const cou=Math.min(X.cour||0,g);return{leva:g-cou,bl,volta,cou,luz,lv}")
r("K=['primo','refl','cour',","K=['primo','refl','cour','luz',");r("X.primo=X.refl=X.pedra=false;X.cour=0;X.epA=1","X.primo=X.refl=X.pedra=false;X.cour=X.luz=0;X.epA=1")
r("X.primo=X.refl=false;X.cour=0;X.selo=null","X.primo=X.refl=false;X.cour=X.luz=0;X.selo=null")
r(" rega(X){if(X.cam!=='druida'",""" // Clérigo: luz = quanto o escudo de luz ainda segura; luzg = quanto entrou na última cura. Ela devolve sozinha metade do que segura
 voltaL(n,X){return this.setCle(X)?n:Math.floor(n/2)},
 // poder do set completo do Clérigo: a luz devolve tudo o que segura
 setCle(X){return X.cam==='clerigo'&&!!X.jo?.us&&this.vestidoS(X.jo,'clerigo').n===6},
 gastaL(X,d){const n=Math.min(X.luz||0,Math.max(0,d));if(n)X.luz-=n;return n},
 // com mais da metade da vida a cura do fim da rodada vira luz, até o limite; com menos, cura a vida
 curaL(X){const n=this.pcl(X,this.CLC);X.luzg=0;if(X.vida*2>X.max){X.luzg=Math.max(0,Math.min(n,this.CLX-(X.luz||0)));X.luz=(X.luz||0)+X.luzg;return 0}const v=Math.min(n,X.max-X.vida);X.vida+=v;return v},
 rega(X){if(X.cam==='clerigo'&&X.vida>0)return this.curaL(X);if(X.cam!=='druida'""")
r("regaD(P,mo){const g=[0,0];P.forEach((X,k)=>{if(X.cam!=='druida'","regaD(P,mo){const g=[0,0];P.forEach((X,k)=>{if(X.cam==='clerigo'&&X.vida>0)g[k]+=this.curaL(X)});P.forEach((X,k)=>{if(X.cam!=='druida'")
open(F,'w').write(t)
