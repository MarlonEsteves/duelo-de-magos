# cinco classes novas, ensinadas pelos mestres, e monstros que mudam de elemento
import re
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
def s(a,b,n=1):
    global t;t,k=re.subn(a,lambda m:b,t);assert k==n,(k,a)
i=t.index("CAMINHOS:[");j=t.index("]",i)+1
base=t[i+10:j-1]
t=t[:i]+"CAMB:["+base+"],CAMINHOS:["+base+",'xama','alquimista','necromante','cronomante','bruxo']"+t[j:]
# números das classes novas, por level (3, 4, 5, 6). esp do Xamã = elemento: 0 anaconda, 1 lobo, 2 águia, 3 urso
r("VELC:10,","VELC:10,XAV:.75,ANV:.8,CACA:1.2,NEC:[25,29,34,38],MALD:[36,41,46,51],CRO0:4,CROK:2,CROM:30,ALQ:[15,20,25,30],ALQC:1.25,D10:10,")
s(r"AFEL:\{([^}]*)\}","AFEL:{"+re.search(r"AFEL:\{([^}]*)\}",t).group(1)+",alquimista:3,necromante:1,cronomante:0,bruxo:2}")
s(r"CAJCL:\{([^}]*)\}","CAJCL:{"+re.search(r"CAJCL:\{([^}]*)\}",t).group(1)+",xama:'furia',alquimista:'mercenario',necromante:'vampiro',cronomante:'perfurante',bruxo:'oculto'}")
s(r"PERFIL:\{([^}]*)\}","PERFIL:{"+re.search(r"PERFIL:\{([^}]*)\}",t).group(1)+",xama:.3,alquimista:.4,necromante:.35,cronomante:.5,bruxo:.25}")
r("deClasse(k){return Object.values(this.CAJCL).includes(k)}","deClasse(k){return this.CAMB.some(c=>this.CAJCL[c]===k)}")
for v in 'XA':t=t.replace("this.AFEL[%s.cam]"%v,"this.af(%s)"%v)
r(" extra(A){return(A.cam==='feiticeiro'?this.pcl(A,this.FEIA):A.cam==='arcanista'&&A.pos===2?this.pcl(A,this.ARC3):0)+",""" af(X){return X.cam==='xama'?X.pel?X.esp:undefined:this.AFEL[X.cam]},
 // dado de cada mago: o do Bruxo tem dez lados
 dz(X,l,f=Math.random){return X.cam==='bruxo'?l.map(()=>1+Math.floor(f()*this.D10)):[...l]},topo(X){return X.cam==='bruxo'?this.D10:6},
 // o que a classe tira de cada golpe que leva
 defCl(X){return X.cam==='guardiao'?this.pcl(X,this.GUA):0},
 // ---- Xamã: tem menos vida, mas duas. Quando cai, volta no corpo de um animal (pel) e fica preso ao elemento dele (esp)
 // dom do animal. Lobo: perder no elemento não enfraquece o golpe dele, e ainda soma 10. Urso: perder no elemento não o fere mais. Águia: desvia do primeiro golpe da rodada. Anaconda: quem ganha dela no elemento fica preso, e o golpe seguinte dele sai mais fraco
 APERTO:.5,ACUADO:10,venceu(a,b){return a>3||b>3?null:b===(a+1)%4?'eu':a===(b+1)%4?'ele':null},bicho(X,e){return!!X.pel&&!X.fin&&X.esp===e},
 dom(r,A,B){for(const[k,q,X]of[['eu','ele',A],['ele','eu',B]]){if(!X.pel||X.fin)continue;const per=r.g===q;if(per&&X.esp===1){r[q]=r.cheio=Math.max(r[q],r.cheio+this.ACUADO);r['dom_'+k]='bateu com tudo'}if(per&&X.esp===3){r[k]=Math.max(0,r[k]-this.VEL);r['dom_'+k]='segurou '+this.VEL}if(X.esp===2&&X.pos===0&&r[k]>0){r[k]=0;r['desv_'+k]=1}if(X.esp===0&&X.aperta&&r[k]>0){r[k]=Math.ceil(r[k]*(1-this.APERTO));r['ape_'+k]=1}}return r},
 vidaAn(X){return Math.round(X.max/this.XAV*this.ANV)},
 podeCair(X){return X.cam==='xama'&&!X.pel&&!X.fin},
 viraAn(X){const m=this.vidaAn(X);X.esp=X.atk.indexOf(Math.max(...X.atk));X.pel=1;X.max=X.vida=m;X.veneno=X.queima=0},
 // animal do computador: o elemento mais forte dele, a não ser que perca para o do outro e haja um bom que vença
 escolheAn(X,O){const f=X.atk.indexOf(Math.max(...X.atk)),a=this.visto(O).atk,m=Math.max(...a),g=m>0?a.indexOf(m):-1,k=(g+3)%4;return g>=0&&f===(g+1)%4?(X.atk[k]>=X.atk[f]*.6?k:X.atk[g]>=X.atk[f]*.6?g:f):f},
 // o Caçador bate mais no corpo do animal
 noAnimal(d,X,O){return O.pel&&!O.fin&&X.arma==='cacador'&&d>0?Math.round(d*Math.min(this.CACA,this.fc(X))):d},
 classeSo(X,O,n=1,rnd=Math.random){if(X.cam==='bruxo'){const a=this.visto(O).atk,m=Math.max(...a);X.mal=m>0?a.indexOf(m):Math.floor(rnd()*4)}
},
 classeMo(X){},
 extra(A){return this.forcaCl(A)+""")
r(",forcaCl(X){return X.cam==='feiticeiro'?this.pcl(X,this.FEIA):X.cam==='arcanista'&&X.pos===2?this.pcl(X,this.ARC3):0}",",forcaCl(X){switch(X.cam){case'feiticeiro':return this.pcl(X,this.FEIA);case'arcanista':return X.pos===2?this.pcl(X,this.ARC3):0;case'cronomante':return Math.min(this.CROM,this.CRO0+this.CROK*(X.r0||0));case'alquimista':return X.buf?this.pcl(X,this.ALQ):0}return 0}")
s(r"\(([BX])\.cam==='guardiao'\?this\.pcl\(\1,this\.GUA\):0\)","this.defCl(@)",3)
i=t.index("this.defCl(@)");t=t.replace("this.defCl(@)","this.defCl(B)",1).replace("this.defCl(@)","this.defCl(X)")
#r("rega(X){if(X.cam!=='druida'||X.vida<=0)return 0;const v=X.vida;X.vida=Math.min(X.max,v+this.pcl(X,this.DRUC))","rega(X){const l=X.cam==='druida'?this.DRUC:X.cam==='xama'&&X.esp===0?this.ANAC:null;if(!l||X.vida<=0)return 0;const v=X.vida;X.vida=Math.min(X.max,v+this.pcl(X,l))")
r("v-(A.bon||0)===6}","v-(A.bon||0)===this.topo(A)}")
r("X.arma==='critico'&&v===6?","X.arma==='critico'&&v===this.topo(X)?")
# espírito do Necromante contra criatura e dragão: junto do terceiro golpe
r("+this.forcaCl(X);return r}","+this.forcaCl(X)+(X.cam==='necromante'&&X.pos===2?this.pcl(X,this.NEC):0);if(e<4)X.buf=0;return r}")
# poção do Alquimista
r("const g=Math.min(Math.round(c*(this.lugar.frio||1)),X.max-X.vida);X.vida+=g;return g}","const g=Math.min(this.cu(c,X),X.max-X.vida);X.vida+=g;if(X.cam==='alquimista')X.buf=1;return g}")
r("cu(c){return Math.round(c*(this.lugar.frio||1))}","cu(c,X){return Math.round(c*(this.lugar.frio||1)*(X?.cam==='alquimista'?this.ALQC:1))}")
r("const f=X.max-X.vida,b=X.pocoes.filter(p=>p<=f)","const f=X.max-X.vida,b=X.pocoes.filter(p=>this.cu(p,X)<=f)")
r("X.max-X.vida>=this.qual(X))g+=","X.max-X.vida>=this.cu(this.qual(X),X))g+=")
# maldição, espírito do Necromante e o relógio do Cronomante
r("return r}","@@",t.count("return r}"))
i=t.index(" aplica(v,a,b,A,B");j=t.index("@@",i)
t=t[:j]+"for(const[X,O,e,k]of[[A,B,b,'ele'],[B,A,a,'eu']]){if(X.fin||O.vida<=0)continue;let d=0;if(X.cam==='bruxo'&&X.mal!=null&&e===X.mal&&!X.jaM){X.jaM=1;d=this.pcl(X,this.MALD);r['mal_'+k]=d}if(X.cam==='necromante'&&X.pos===2&&X.vida>0){const n=this.pcl(X,this.NEC);r['nec_'+k]=n;d+=n}if(d){const v=this.tira(O,d);if(v)r.vive[k]=true}}if(A.pel&&!p0)A.esp=this.escolheAn(A,B);if(B.pel&&!p1)B.esp=this.escolheAn(B,A);if(a<4)A.buf=0;if(b<4)B.buf=0;"+t[j:]
t=t.replace("@@","return r}")
r(" fimRodada(X){"," fimRodada(X){X.r0=(X.r0||0)+1;X.jaM=0;X.buf=0;")
r(" usaSo(X,O,n,rnd=Math.random){"," usaSo(X,O,n,rnd=Math.random){this.classeSo(X,O,n,rnd);")
r(" preparaD(X,mo){"," preparaD(X,mo){this.classeMo(X);")
# entrar na classe
r("segueCam(X,cam,e){X.cam=cam;","segueCam(X,cam,e){X.cam=cam;X.r0=0;X.buf=0;X.mal=null;if(cam==='xama'){X.pel=0;X.max=Math.round(X.max*this.XAV);X.vida=Math.max(1,Math.round(X.vida*this.XAV))}")
r("k=this.abre(X).filter(c=>this.AFEL[c]===fo),q=this.w(X).cam;if(q)for(const x of k)w[x]=w[x]>0?Math.exp(q[x]*2):0;","k=this.abre(X).filter(c=>c==='xama'||this.AFEL[c]===fo),q=this.w(X).cam;for(const x of k)w[x]??=1;if(q)for(const x of k)w[x]=w[x]>0?Math.exp((q[x]||0)*2):0;")
r("podeCamJ(j){return!j.cam&&j.nj>=this.LVCJ},viraJ(j,c){if(!this.CAMINHOS.includes(c)||","podeCamJ(j){return!j.cam&&j.nj>=this.LVCJ},viraJ(j,c,ab=this.CAMINHOS){if(!ab.includes(c)||")
r("X.cam=j.cam||null;","X.cam=j.cam||null;X.pel=0;X.r0=0;if(X.cam==='xama')X.vida=X.max=Math.round(X.max*this.XAV);")
s(r"CAMR:\{[^}]*\}","CAMR:{3:'xama',7:'alquimista',11:'necromante',15:'cronomante',19:'bruxo'}")
# ---- monstros: mudam de elemento a cada golpe, aguentam uns cinco golpes e batem mais
r("faixa(h){return h<=3?0:h<=5?1:2}","faixa(h){return h<=3?0:h<=6?1:2}")
s(r" monstro\(k,el,rod\)\{[^\n]*\n"," MVK:1.5,MVR:.07,MD0:5,MDR1:1,monstro(k,el,rod){const b=this.BICHOS[k],vida=Math.round((b.v0+b.v1*rod)*(this.MVK+this.MVR*rod)*(this.lugar.bruta||1)*(this.lugar.mv||1));return{...b,dano:b.dano+this.MD0+Math.round(this.MDR1*rod)+(this.lugar.md||0),el,el0:el,dono:true,vida,max:vida,h:0}},\n troEl(e,x){return(e+1+Math.floor(x*3))%4},\n podeSer(mo,X,i){return!mo.muda||!i?[mo.el]:[0,1,2,3]},\n")
r(" golpeia(v,e,mo,X,f,c=0){const r=this.caca(v,e,mo.el,X,f,c);"," golpeia(v,e,mo,X,f,c=0){const b0=X.buf,r=this.golpeia0(v,e,mo,X,f,c);if(mo.muda){mo.el=this.troEl(mo.el,mo.sq.shift());while(mo.sq.length<3)mo.sq.push(Math.random())}return r},\n golpeia0(v,e,mo,X,f,c=0){const r=this.caca(v,e,mo.el,X,f,c);")
r("const b0=X.buf,r=this.golpeia0","const r=this.golpeia0")
r("const r=this.golpeia(v,e,mo,X,mo.dano+6,c);","const z=X.buf,r=this.golpeia0(v,e,mo,X,mo.dano+6,c);X.buf=z;")
r(" vale(v,e,X,mo){const r=this.caca(v,e,mo.el,X,mo.dano+3.5);return"," vale(v,e,X,mo,i=0){const l=this.podeSer(mo,X,i);if(l.length>1)return l.reduce((a,m)=>a+this.vale(v,e,X,{...mo,muda:0,el:m}),0)/4;const z=X.buf,r=this.caca(v,e,l[0],X,mo.dano+3.5);X.buf=z;return")
r("this.vale(v,e,X,mo)+(1-n)*rnd()*9","this.vale(v,e,X,mo,i)+(1-n)*rnd()*9")
# média contra quem muda de elemento
r(" custo(X,mo){const b=this.cacador([3.5],X,mo,1)[0],c=this.caca(3.5,b,mo.el,X,mo.dano+3.5);"," mediaMo(X,mo){const z=X.buf,b=mo.muda?X.atk.indexOf(Math.max(...X.atk)):this.cacador([3.5],X,mo,1)[0],l=(mo.muda?[0,1,2,3]:[mo.el]).map(m=>this.caca(3.5,b,m,X,mo.dano+3.5));X.buf=z;return{b,dano:l.reduce((a,x)=>a+x.dano,0)/l.length,leva:l.reduce((a,x)=>a+x.leva,0)/l.length}},\n custo(X,mo){const c=this.mediaMo(X,mo),b=c.b;")
r("const b=this.cacador([3.5],X,mo,1)[0],d=this.caca(3.5,b,mo.el,X,mo.dano+3.5).dano,p=","const{b,dano:d}=this.mediaMo(X,mo),p=")
r(" nivel(X,el,rod,n,rnd=Math.random){"," nivel(X,el,rod,n,rnd=Math.random){this.classeMo(X);")
# quem não derruba o monstro entrega o prêmio a quem o escolheu
r(" premio(mo){"," entrega(mo){return mo.vida>0&&mo.dono?{ouro:this.OUROM,xp:0,cri:this.CRIM}:null},\n premio(mo){")
i=t.index("FCAJ:{");k=t.index("cacador:[",i);t=t[:k]+"cacador:[1.6,1.8,2,2.2]"+t[t.index("]",k)+1:]
r("ele:this.bate(v,ca,a,A,B)+this.VEL","ele:this.bate(v,ca,a,A,B)+this.VEL")
r("{eu:this.bate(vb,cb,b,B,A)+this.VEL","{eu:this.bate(vb,cb,b,B,A)+this.VEL")
# Alquimista: os quatro elementos batem com a força do mais forte dele
r(" forca(X,e){return X.atk[e]"," fe(X,e){return X.cam==='alquimista'&&e<4?X.atk.indexOf(Math.max(...X.atk)):e},iguala(X){if(X.cam!=='alquimista')return X;const k=this.fe(X,0);return{...X,atk:X.atk.map(()=>X.atk[k]),nv:X.nv.map(()=>X.nv[k])}},\n forca(X,e){e=this.fe(X,e);return X.atk[e]")
r("this.DOM[A.nv[e]]","this.DOM[A.nv[this.fe(A,e)]]")
r("pensa(vals,A,B,...r){const s=B.selo;","pensa(vals,A,B,...r){A=this.iguala(A);B=this.iguala(B);const s=B.selo;")
r("queima:0,pedra:false,","queima:0,pedra:false,esp:1,pel:0,r0:0,buf:0,mal:null,jaM:0,")
# golpe no animal e golpe do animal
r("const r=this.choque1(v,a,b,A,B,ca,cb,vb);","const r=this.choque1(v,a,b,A,B,ca,cb,vb);r.eu=this.noAnimal(r.eu,B,A);r.ele=this.noAnimal(r.ele,A,B);")
r("aplica(v,a,b,A,B,ca=0,cb=0,vb=v){","aplica(v,a,b,A,B,ca=0,cb=0,vb=v){const p0=A.pel,p1=B.pel;")
r("{X.usouVida=true;X.vida=1;return true}X.vida=0;return false}","{X.usouVida=true;X.vida=1;return true}if(this.podeCair(X)){this.viraAn(X);return false}X.vida=0;return false}")
# preso ao elemento do animal: vale no duelo, nos monstros e no dragão
r("calado(X,O,e){return e<4&&O.selo!=null&&O.selo===e}","calado(X,O,e){return e<4&&(X.pel&&!X.fin?e!==X.esp:O.selo!=null&&O.selo===e)},preso(X,l){return X.pel&&!X.fin?l.map(e=>e<4?X.esp:e):l}")
r(" pensa(vals,A,B,...r){A=this.iguala(A);"," pensa(vals,A,B,...r){if(A.pel&&!A.fin)return vals.map(()=>A.esp);A=this.iguala(A);")
r("X.pos=p0;return l}","X.pos=p0;return this.preso(X,l)}")
# o dom de cada animal
r("const r=this.choque1(v,a,b,A,B,ca,cb,vb);r.eu=this.noAnimal","const r=this.dom(this.choque1(v,a,b,A,B,ca,cb,vb),A,B);r.eu=this.noAnimal")
r("const r=this.choque(v,a,b,A,B,ca,cb,vb);for(const[X,O,k,e]of","const gan=this.venceu(a,b);for(const X of[A,B])if(!X.pos)X.aperta=0;const r=this.choque(v,a,b,A,B,ca,cb,vb);A.aperta=gan==='ele'&&this.bicho(A,0)?1:b<4?0:A.aperta;B.aperta=gan==='eu'&&this.bicho(B,0)?1:a<4?0:B.aperta;for(const[X,O,k,e]of")
r("e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}","e===(m+1)%4?{dano:this.bicho(X,1)?d+this.ACUADO:Math.floor(d/2),leva:this.bicho(X,3)?g:g*2}")
r("segura(X,r){r.volta=0;","segura(X,r){r.volta=0;if(this.bicho(X,2)&&X.pos===0&&r.leva){r.leva=0;r.desv=1}if(this.bicho(X,0)&&X.pos&&X.aperta&&r.leva){r.leva=Math.ceil(r.leva*(1-this.APERTO));r.ape=1}")
r("r.men=r.cheio-r.so}","r.men=Math.max(0,r.cheio-r.so)}")
r("golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c);","golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c);X.aperta=e<4&&e===(mo.el+1)%4&&this.bicho(X,0)?1:0;")
r("if(X.pesc<this.PESC||X.selo!==null)return false;const V","if(X.pesc<this.PESC||X.selo!==null||O.pel)return false;const V")
open(F,'w').write(t)
