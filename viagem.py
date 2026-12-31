# a jornada nova: vilas, cidades e reinos. p continua de 0 a 19 e diz a força da fase
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("LVCJ:10,CAMR:{3:'xama',7:'alquimista',11:'necromante',15:'cronomante',19:'bruxo'}","CAMR:{11:'xama',13:'alquimista',15:'necromante',17:'cronomante',19:'bruxo'},VIV:[.75,.85],CAMC:{3:'feiticeiro',5:'druida',7:'guardiao',9:'arcanista'}")
r("podeCamJ(j){return!j.cam&&j.nj>=this.LVCJ}","podeCamJ(j){return!j.cam&&!!j.pb}")
r("rg:2,mel:m('mel'","rg:2,pb:o.pb||o.cam?1:0,mel:m('mel'")
r("nivR(p){return this.NVF[p]+(p%4===3?1:0)}","nivR(p){return this.NVF[p]+(this.CAMR[p]||p===3?1:0)}")
r("trajeR(p,rnd=Math.random){const k=p>>2;return this.CAMR[p]?[this.CAMR[p],6,this.TRJG[k]+(k?1:0)]:[","trajeR(p,rnd=Math.random){const k=p>>2;return this.CAMR[p]?[this.CAMR[p],6,this.TRJG[k]+(k?1:0)]:this.CAMC[p]?[this.CAMC[p],Math.min(5,3+k),this.TRJG[k]]:[")
r("rivalJ(p,rnd=Math.random){const d=this.RIVJ[p],n=this.NVF[p]+(p%4===3?1:0)+(d.nv||0)","rivalJ(p,rnd=Math.random){const d=this.RIVJ[p]||{},n=this.nivR(p)+(d.nv||0)")
r("j.cam=this.CAMR[p]||null;const[c,q,g]=this.trajeR(p,rnd);","j.cam=this.CAMR[p]||this.CAMC[p]||null;const[c,q,g]=this.trajeR(p,rnd);")
r(" rivalJ(p,"," // mago recém-formado de uma vila: só o básico da classe, sem peças\n rivalV(c,p){const n=this.NVF[p],j=this.jornada({rg:2,nj:n});j.xp=this.xpJ(n);j.cam=c;const X=this.veste(j);X.vida=X.max=Math.round(X.max*(this.VIV[p]||1));X.trj=null;return X},\n rivalJ(p,")
r("caiPeca(j,k,el,rnd=Math.random){return this.recebeQ(j,this.eqDe(k,el,j,rnd),this.sorteR(k,rnd))}","caiPeca(j,k,el,g=k,rnd=Math.random){return this.recebeQ(j,this.eqDe(k,el,j,rnd),this.sorteR(g,rnd))}")
import json,os
if os.path.exists('folj.json'):
    import re
    m=re.search(r"FOLJ:\{[^}]*\}",t);assert m;t=t.replace(m.group(0),"FOLJ:"+open('folj.json').read().strip())
open(F,'w').write(t)
