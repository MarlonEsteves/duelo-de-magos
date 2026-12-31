# os 12 reinos: um ancião de cada classe, cada um mais difícil que o anterior
import os
F=os.environ.get('RF','/home/user/duelo/regras.js');t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:170]);t=t.replace(a,b)
r("CAMR:{11:'xama',13:'alquimista',15:'necromante',17:'cronomante',19:'bruxo'}","CAMR:{11:'xama',13:'alquimista',15:'druida',17:'guardiao',19:'necromante',21:'feiticeiro',23:'arcanista',25:'cronomante',27:'piromante',29:'tempestario',31:'clerigo',33:'bruxo'},CAMA:['xama','alquimista','necromante','cronomante','bruxo']")
r("NVF:[1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,14,15,16,17,17],","NVF:[1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,14,15,16,16,17,18,18,19,19,20,20,21,22,22,23,23,24,24,28],PF:33,\n // nos reinos a força das criaturas sobe mais devagar, porque são 12 reinos no lugar de 5; rk = faixa das peças que caem ali\n fq(p){return p<10?p:10+(p-10)*.16},rkF(p){return p<10?p>>2:p<16?2:p<22?3:4},")
r("fraF(p,c){const v=this.vidaJ(this.NVF[p]);return{vida:Math.round([40,98,175][c]*(1+.062*p)*(p%8===4||p===12?.88:1)),dano:Math.round([10,19,28][c]*v/100*(.8+.024*p)*(p===16||p===12?.85:1))}}","fraF(p,c){const v=this.vidaJ(this.NVF[p]),q=this.fq(p);return{vida:Math.round([40,98,175][c]*(1+.062*q)*(p===4?.88:1)),dano:Math.round([10,19,28][c]*v/100*(.8+.024*q))}}")
r("z=1+this.EQF*p,","z=1+this.EQF*this.fq(p),")
r("TRJG:[1,3,5,6,6],trajeR(p,rnd=Math.random){const k=p>>2;return this.CAMR[p]?[this.CAMR[p],6,this.TRJG[k]+(k?1:0)]:","TRJG:[1,2,3,6,6],trajeR(p,rnd=Math.random){const k=this.rkF(p);return this.CAMR[p]?[this.CAMR[p],6,this.RIVJ[p].g]:")
import json
V=json.load(open('/tmp/claude-0/s/806285010649/scratchpad/dif.json'));G=[3,3,4,4,6,6,7,8,8,10,10,17];N=[1,1,1,2,4,3,3,4,3,4,2,4]
D={1:{},3:{},5:{'nl':1},7:{'nl':2},9:{'nl':2}}
for i in range(12):D[11+2*i]={'nl':N[i],'g':G[i]}
for p in D:
    if V.get(str(p),1)<1:D[p]['v']=round(V[str(p)],2)
r("RIVJ:{1:{},3:{},5:{nl:1},7:{nl:1},9:{nl:2},11:{nl:1},13:{nl:3},15:{nl:3},17:{nl:3},19:{nl:1}}","RIVJ:"+json.dumps(D).replace('"','').replace(' ',''))
r("const X=this.veste(j);X.trj=[c,q,g];return X","const X=this.veste(j);X.trj=[c,q,g];if(d.v)X.vida=X.max=Math.round(X.max*d.v);return X")
r("FOLJ:{1:1.4,3:1.4,5:1.3,7:1.3,9:1.4,11:2.2,13:1.5,15:2.3,17:1.8,19:2.4}","FOLJ:{1:1.4,3:1.4,5:1.3,7:1.3,9:1.4,11:2,13:1.6,15:1.6,17:1.6,19:2,21:1.7,23:1.7,25:1.8,27:1.8,29:1.8,31:1.8,33:2.2}")
r("rk:p>>2,mv:.8+.05*p,md:Math.floor(p*.45)","rk:this.rkF(p),mv:.8+.05*this.fq(p),md:Math.floor(this.fq(p)*.45)")
r("courF(p){return[0,1,6,11][Math.min(3,Math.floor(p/5))]}","courF(p){return[0,1,6,11][Math.min(3,Math.floor(this.fq(p)/5))]}")
r("nj:this.NVF[Math.min(19,p)]","nj:this.NVF[Math.min(this.PF,p)]");r("for(let a=0;a<p>>1;a++)","for(let a=0;a<Math.min(10,this.fq(p)>>1);a++)")
r("rivalV(c,p){const n=this.NVF[p],j=","NVV:[1,1,2,3,4,5,6],VVV:[.72,.8,.9,1,1,1,1],rivalV(c,p,q=0){const n=this.NVV[q],j=");r("Math.round(X.max*(this.VIV[p]||1))","Math.round(X.max*this.VVV[q])")
r("{couraca:1,vida:.62,","{couraca:1,vida:.82,")
r("{fera:13,vida:.82}","{fera:13}")
open(F,'w').write(t)
