F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
import re
r("DV:8,","DV:3,");r("ABS:1,","ABS:0,")
t,k=re.subn(r"FRAQ:[\d.]+","FRAQ:0",t);assert k==1
t,k=re.subn(r"\bDM:[\d.]+,","DM:0,",t);assert k==1
t,k=re.subn(r"MCG:[\d.]+","MCG:0",t);assert k==1
r("presa(X,O){const e=X.atk.indexOf(Math.max(...X.atk));return X.atk[e]>=6&&this.manto(O)===e&&O.def[e]>=3}","presa(){return false}")
r(" // manto: o elemento com mais cristais na defesa (-1 = sem manto). Golpe desse elemento, além de vir mais fraco, vira uma carga de quem veste: guarda o dado, até MAXC. O perfurante passa por ele\n",""" // ---- manto: segundo equipamento do mago. O elemento com mais cristais nele diz o poder (-1 = sem manto) e o total de cristais, o nível.
 // Cada golpe que tira vida acende uma marca (mm). Na terceira ele desperta sozinho. Fogo explode no outro, Água cura, Terra enfraquece os próximos golpes (mt), Ar repete o próximo golpe (ma)
 MLV:[4,10,18,30],MMK:3,MPT:3,MPO:[[15,25,35,45],[15,22,30,40],[.6,.8,1.1,1.4],[.15,.2,.25,.3]],
 nivM(X){const s=X.def.reduce((a,b)=>a+b,0);return this.MLV.filter(n=>s>=n).length},forM(X){const n=this.nivM(X),m=this.manto(X);return n&&m>=0?this.MPO[m][n-1]:0},
 terra(X,d){return X.mt>0&&d>0?Math.ceil(d*(1-X.mtf)-1e-9):d},
 // um golpe entrou: gasta a Terra e acende a marca. Devolve o que despertou; o dano do Fogo é aplicado por quem chama
 marca(X){if(X.mt>0)X.mt--;const v=this.forM(X),e=this.manto(X);if(!v||X.fin||X.vida<=0)return null;X.mm=(X.mm||0)+1;if(X.mm<this.MMK)return null;X.mm=0;let g=v;if(e===0){g=Math.min(v,X.max-X.vida);X.vida+=g}if(e===3){X.mt=this.MPT;X.mtf=v}if(e===2)X.ma=v;return{e,v:g}},
 // Ar: o golpe que acertou bate de novo
 repete(X,d){if(!X.ma||d<=0)return 0;const v=Math.max(1,Math.round(d*X.ma));X.ma=0;return v},
 // Perfurante: parte do golpe atravessa Couraça, Primordial e Revide
 PFU:[.3,.4,.5,.6],fura(X){return X.arma==='perfurante'?this.PFU[X.jo?this.classeR(X.nl):Math.min(3,X.nl-1)]:0},
""")
# Terra enfraquece o golpe já na conta
r("X.meia&&r[k])r[k]=Math.ceil(r[k]*(1-X.meia)-1e-9);if(r.g){","X.meia&&r[k])r[k]=Math.ceil(r[k]*(1-X.meia)-1e-9);for(const[k,X]of[['eu',A],['ele',B]])r[k]=this.terra(X,r[k]);if(r.g){")
r("if(X.meia)r.leva=Math.ceil(r.leva*(1-X.meia)-1e-9);","if(X.meia)r.leva=Math.ceil(r.leva*(1-X.meia)-1e-9);r.leva=this.terra(X,r.leva);")
r("if(X.meia)g=Math.ceil(g*(1-X.meia)-1e-9);","if(X.meia)g=Math.ceil(g*(1-X.meia)-1e-9);g=this.terra(X,g);")
# Perfurante contra os escudos
r("{const d=r[k];if(X.primo&&d>this.limP(X)){r['p'+k]=d;r[k]=0;","{const d=r[k];if(X.primo&&d>this.limP(X)){const f=Math.round(d*this.fura(X===A?B:A));r['p'+k]=d-f;r[k]=f;if(f)r['fu_'+k]=f;")
r("if(A.refl&&r.eu>1){vl=this.volE(r.eu,A);","if(A.refl&&r.eu>1){vl=Math.round(this.volE(r.eu,A)*(1-this.fura(B)));")
r("if(B.refl&&r.ele>1){ve=this.volE(r.ele,B);","if(B.refl&&r.ele>1){ve=Math.round(this.volE(r.ele,B)*(1-this.fura(A)));")
r("{const c=Math.min(X.cour||0,r[k]);if(c>0)","{const c=Math.min(X.cour||0,r[k]-Math.round(r[k]*this.fura(X===A?B:A)));if(c>0)")
# duelo: primeiro o golpe repetido dos dois, depois as marcas, por último as explosões. Assim dá igual quem é A e quem é B
r("if(d){const v=this.tira(O,d);if(v)r.vive[k]=true}}if(A.pel&&!p0)","if(d){const v=this.tira(O,d);if(v)r.vive[k]=true}}this.mantos(A,B,r);if(A.pel&&!p0)")
r(" aplica(v,a,b,A,B,",""" mantos(A,B,r){const L=[[A,B,'eu','ele'],[B,A,'ele','eu']];r.rep={};r.man={};const vb=(O,d,k)=>{if(d>0&&this.tira(O,d))r.vive[k]=true},rp=L.map(([X,O,,o])=>O.vida>0&&X.vida>0&&r[o]>0?this.repete(X,r[o]):0);
  L.forEach(([X,O,k,o],i)=>{let d=rp[i];if(!d)return;const c=Math.min(O.cour||0,d-Math.round(d*this.fura(X)));if(c>0){O.cour-=c;d-=c}r.rep[k]=d;r['rc_'+k]=c;vb(O,d,o)});
  L.forEach(([X,O,k])=>{if(r[k]>0){const w=this.marca(X);if(w)r.man[k]=w}});
  L.forEach(([X,O,k,o])=>{const w=r.man[k];if(w&&w.e===1)vb(O,w.v,o)})},
 aplica(v,a,b,A,B,""")
r("ativ:null,elv:null,","mm:0,mt:0,mtf:0,ma:0,ativ:null,elv:null,",t.count("ativ:null,elv:null,"))
# computador: escolhe o Perfurante contra quem guarda escudo, não contra manto
E="(((O.cour||0)>0)+(O.primos>0)+((O.bag?.refl||0)>0))*3"
r("&&this.visto(O).def.reduce((a,b)=>a+b,0)>=9&&this.desmonta(X)","&&"+E+">=9&&this.desmonta(X)")
r("d=this.visto(O).def.reduce((a,b)=>a+b,0);if(q){","d="+E+";if(q){")
r("a defesa que viu pedir","os escudos do outro pedirem");r("contra quem investiu em defesa","contra quem guarda escudos")
r("(.35+this.DV*.1)*p","(PESO+this.DV*.1)*p".replace("PESO",__import__('os').environ.get('PMAN','1.1')))
r("golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c);","golpeia(v,e,mo,X,f,c=0){const r=this.golpeia0(v,e,mo,X,f,c),rp=e<4?this.repete(X,r.dano):0;if(rp){r.dano+=rp;r.rep=rp}")
# escamas de dragão: vêm do prêmio dele, servem para qualquer elemento e valem o dobro de um cristal. O que sobra fica guardado
r("dano:{cri:14}","dano:{esca:"+__import__('os').environ.get('ESN','10')+"}");r("w={ouro:0,cri:0,","w={ouro:0,cri:0,esca:0,")
r("X.sang++;if(z.carga)","X.sang++;if(z.esca){if(so)X.atk[z.el]+=z.esca*this.ESV;else X.esca+=z.esca}if(z.carga)")
r(" // quanto o manto segura"," // escama vira cristal solto do elemento escolhido\n ESV:2,usaEsca(X,e,n=1){n=Math.min(n,X.esca);if(!(n>0))return 0;X.esca-=n;X.solto[e]+=n*this.ESV;return n},\n // quanto o manto segura")
r("mm:0,mt:0,","esca:0,mm:0,mt:0,",t.count("mm:0,mt:0,"))
r("sang:i('sang'),","sang:i('sang'),esca:i('esca'),");r("X.sang=j.sang||0;","X.sang=j.sang||0;X.esca=j.esca||0;");r("j.sang=X.sang;","j.sang=X.sang;j.esca=X.esca;")
# depois do dragão os golpes não crescem mais sozinhos
r("bonus(rod){return Math.max(0,rod-this.RDRAG+1)*this.FORCA}","bonus(){return 0}")
# com os mantos explodindo, a segunda chance do Druida vale a partir de 3% da vida, não 6%
r('RENA:.06','RENA:.03')
open(F,'w').write(t)
