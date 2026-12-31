D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"CURA2:20,PRIMO:10,","CURA2:20,CAMINHOS:['feiticeiro','druida','guardiao','arcanista'],LVCAM:2,FEIA:5,FEIV:10,DRU:4,GUA:2,ARC:4,VREFL:20,NREFL:3,PRIMO:10,")
r=s(r,"primo:false,primos:0,selo:null","primo:false,primos:0,refl:false,cam:null,selo:null")
r=s(r,"for(let i=0;i<this.NPRIMO;i++)","for(let i=0;i<this.NREFL;i++)c.push({refl:true,v:this.VREFL});for(let i=0;i<this.NPRIMO;i++)")
r=s(r,"else if(c.primo)X.primos++;","else if(c.primo)X.primos++;else if(c.refl)X.refl=true;")
r=s(r,"X.escudo=false;X.primo=false;","X.escudo=false;X.primo=false;X.refl=false;")
r=s(r,":c.primo?(X.primos",":c.refl?(X.refl?0:Math.min(8,am*.32)):c.primo?(X.primos")
r=s(r,"(A.arma==='perfurante'?0:B.def[e]))}","(A.arma==='perfurante'?0:B.def[e])-(B.cam==='guardiao'?this.GUA:0))}")
r=s(r,"const g=Math.max(1,f-X.def[m]);","const g=Math.max(1,f-X.def[m]-(X.cam==='guardiao'?this.GUA:0));")
r=s(r,"a+v+this.forca(X,e)+this.CLV*this.dado(X),0)","a+v+this.forca(X,e)+this.CLV*this.dado(X)+(X.cam==='arcanista'?this.ARC:0),0)")
r=s(r,"  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.pedra)","  // escudo refletor: metade do golpe volta para quem atacou\n  let ve=0,vl=0;if(A.refl&&r.eu>1){vl=Math.floor(r.eu/2);r.eu-=vl}if(B.refl&&r.ele>1){ve=Math.floor(r.ele/2);r.ele-=ve}\n  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.pedra)")
r=s(r,"A.vida=Math.max(0,A.vida-r.eu);B.vida=Math.max(0,B.vida-r.ele);","A.vida=Math.max(0,A.vida-r.eu-ve);B.vida=Math.max(0,B.vida-r.ele-vl);r.volta={eu:ve,ele:vl};")
i=r.index(" fimRodada(X){");
r=r[:i]+""" // caminhos: ao chegar ao level LVCAM cada mago escolhe um, uma vez só, e o outro vê qual (menos o elemento do feiticeiro)
 podeCam(X){return!X.cam&&X.level>=this.LVCAM},
 segueCam(X,cam,e){X.cam=cam;if(cam==='feiticeiro'){X.max-=this.FEIV;X.vida=Math.max(1,Math.min(X.max,X.vida-this.FEIV));X.atk[e]+=this.FEIA;X.pend.push([[0,this.FEIA],[1,this.FEIA],[2,this.FEIA],[3,this.FEIA]])}},
 camSo(X,O,n,rnd=Math.random){const w={feiticeiro:X.vida<30?0:1,druida:X.vida<X.max-15?1.2:.8,guardiao:1,arcanista:X.cargas.length>1?1.4:.7},k=Object.keys(w);let t=rnd()*k.reduce((a,c)=>a+w[c],0),c=k[0];for(const x of k){c=x;t-=w[x];if(t<0)break}this.segueCam(X,c,X.atk.indexOf(Math.max(...X.atk)));return c},
"""+r[i:]
r=s(r,"X.vida=Math.max(0,X.vida-q-v);return{q,v}","X.vida=Math.max(0,X.vida-q-v);const d=X.cam==='druida'&&X.vida?Math.min(this.DRU,X.max-X.vida):0;X.vida+=d;return{q,v,d}")
open(D+'regras.js','w').write(r)
m=open(S+'mc.js').read()
m=s(m,"if(M.temMonstro(rod+1))P=","for(const X of[A,B])if(M.podeCam(X)){const f=X===A&&/^k_/.test(est)?est.split('_')[1]:null;if(X===A){S.kr=(S.kr||0)+rod;S.kn=(S.kn||0)+1}if(X===A&&est==='semcam')X.cam='nada';else if(f)M.segueCam(X,f,X.atk.indexOf(Math.max(...X.atk)));else M.camSo(X,X===A?B:A,X===A?1:n)}if(M.temMonstro(rod+1))P=")
m=s(m,"primo:c=>c.primo,","primo:c=>c.primo,refl:c=>c.refl,")
m+="\nconsole.log('caminho na rodada',(S.kr/S.kn).toFixed(1),'em',(100*S.kn/S.J).toFixed(0)+'%','rodadas',(S.R/S.J).toFixed(1));"
open(S+'mc.js','w').write(m)
