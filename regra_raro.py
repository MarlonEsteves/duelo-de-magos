# raridade dos itens (C, R, SR, EX), Couraça no corpo, Selo do silêncio e Arcanista que muda os dados de lugar
import re
F='/home/user/duelo/regras.js';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
# ---- graus: 1 a 5 = C, 6 a 10 = R, 11 a 15 = SR, 16 = EX. ----
r(" // melhorias entre as fases: cajado com pedaços dele, armadura com pedaços de armadura, escudo gastando escudos iguais",""" // raridade: todo item tem um grau de 1 a 16. 1 a 5 = comum (C), 6 a 10 = raro (R), 11 a 15 = super raro (SR), 16 = extremamente raro (EX).
 // Cada nível custa 1 cópia no C, 5 no R e 25 no SR. Do nível 5 para a classe seguinte não se paga: 5 C = 1 R, 5 R = 1 SR, 5 SR = 1 EX
 GMAX:16,CLN:['C','R','SR','EX'],classeR(g){return Math.min(3,Math.floor((Math.max(1,g)-1)/5))},nivelR(g){return g>15?0:(Math.max(1,g)-1)%5+1},
 custoG(g){return g>=this.GMAX?null:g<1?1:g%5===0?0:[1,5,25][this.classeR(g)]},
 // com n cópias soltas, até onde o item sobe: [grau, cópias que sobram]
 sobeG(g,n){for(let c;(c=this.custoG(g))!=null&&c<=n;){n-=c;g++}return[g,n]},
 // valor de cada grau
 COUR:[40,45,50,55,60,70,75,80,85,90,105,115,125,135,145,170],REVG:[.5,.51,.52,.53,.54,.56,.57,.58,.59,.6,.63,.65,.67,.68,.7,.8],SELG:[0,.02,.04,.06,.08,.1,.12,.14,.16,.18,.2,.22,.24,.26,.28,.35],BCG:[1,1,2,2,3,4,5,6,7,8,9,10,12,13,14,16],
 FCG:{vampiro:[.3,.32,.35,.37,.4,.43,.47,.5,.57,.63,.7,.76,.82,.88,.95,1.05],mercenario:[1,1,1,1,1,1,2,2,2,2,3,3,3,4,4,5],perfurante:[0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,3],veneno:[10,11,12,13,14,16,18,20,22,24,26,28,30,32,34,38],cacador:[1.95,2.0,2.1,2.15,2.25,2.4,2.55,2.7,2.85,3.0,3.15,3.3,3.5,3.65,3.8,4.1],critico:[1.45,1.49,1.52,1.56,1.6,1.77,1.93,2.1,2.23,2.37,2.5,2.67,2.85,3.02,3.2,3.5],furia:[12,12,11,11,10,9,9,8,7,7,6,6,6,5,5,4],oculto:[3,3,3,4,4,5,5,6,7,7,8,9,10,10,11,13]},
 grauV(l){return[0,5,8,11,15][Math.min(4,l||0)]},duelM(X){return X.jo?X.nl<8?1:X.nl<15?2:3:this.DUELM[X.nl-1]},bcaj(X){return X.jo?this.BCG[X.nl-1]||0:this.BCAJ[X.nl||0]},
 // melhorias entre as fases: cada item gasta cópias iguais a ele""")
r("this.BON[X.nv[e]]+this.BCAJ[X.nl||0]","this.BON[X.nv[e]]+this.bcaj(X)")
r("fc(X,l=X.nl){return this.FCAJ[X.arma][l-1]}","fc(X,l=X.nl){return(X.jo?this.FCG:this.FCAJ)[X.arma][l-1]}")
r("this.DUELM[A.nl-1]","this.duelM(A)")
r("custoJ(j,k){return this.CUSJ[j.caj[k]||0]??null}","custoJ(j,k){return this.custoG(j.caj[k]||0)}")
i=t.index(" custoA(j){");k=t.index(" temE(j,k){");t=t[:i]+t[k:]
r("temE(j,k){return k==='primo'?j.primos:j.bag[k]}","temE(j,k){return k==='primo'?j.primos:k==='pesc'?j.pesc:j.bag[k]}")
r("custoE(j,k){return j.mel[k]<this.MELMAX?j.mel[k]+1:null}","custoE(j,k){return this.custoG(j.mel[k])}")
r("if(k==='primo')j.primos-=c;else j.bag[k]-=c;j.mel[k]++","if(k==='primo')j.primos-=c;else if(k==='pesc')j.pesc-=c;else j.bag[k]-=c;j.mel[k]++")
i=t.index(" // quanto cada escudo faz:");k=t.index(" volE(d,X){");t=t[:i]+""" // Primordial barra o que passa do limite; Revide devolve uma parte; Couraça fica no corpo e aguenta um total até quebrar; Selo cala um elemento e enfraquece os outros
 gm(X,k){return Math.min(16,X?.jo?.mel[k]||1)},
 limP(X){return X?.jo?this.PRIMOJ[this.gm(X,'primo')-1]:this.PRIMO},
 volR(X){return X?.jo?this.REVG[this.gm(X,'refl')-1]:.5},
 selR(X){return X?.jo?this.SELG[this.gm(X,'pesc')-1]:0},
 courM(X){return X?.jo?this.COUR[this.gm(X,'escudo')-1]:this.COUR[0]},
 // veste ou conserta: volta inteira, sem somar
 poeC(X){X.cour=Math.max(X.cour||0,this.courM(X))},
 inteira(X){return(X.cour||0)>=this.courM(X)},
"""+t[k:]
r("volE(d,X){return Math.floor(d*this.frac(X,'refl')+1e-9)}","volE(d,X){return Math.floor(d*this.volR(X)+1e-9)}")
r("PRIMOJ:[20,18,15,12,10]","PRIMOJ:[20,19,18,17,16,15,14,14,13,13,12,12,11,11,10,8],VPESC:15")
r("CUSA:[4,6,9,12,16],","")
r("c.push({pesc:true,v:this.VPECA})","c.push({pesc:true,v:this.VPESC})");r("escudo:this.VCOUR,pesc:this.VLOJA,","escudo:this.VCOUR,pesc:this.VPESC,")
# ---- jornada: conversão do que já foi evoluído ----
r(" jornada(o={}){const m=",""" // conta antiga: cada nível vira o grau de mesma força, e armadura (montada, pedaços e níveis) vira cópia de Couraça
 passa(o){if(o.rg===2)return o;const s=(l,n)=>l.slice(0,n).reduce((a,b)=>a+b,0),z=v=>Math.max(0,Math.floor(+v||0)),b=o.bag||{},e=o.pede||{},m=o.mel||{},c=(k,l)=>l[Math.min(5,z(m[k])||1)-1],n=s([4,6,9,12,16],z(o.arm))+z(o.parm)+z(b.escudo)+z(e.escudo)+s([2,3,4,5],(z(m.escudo)||1)-1),[g,q]=this.sobeG(0,n);
  return{...o,rg:2,caj:Object.fromEntries(Object.entries(o.caj||{}).map(([k,v])=>[k,this.grauV(z(v))])),bag:{...b,escudo:q,refl:z(b.refl)+z(e.refl)},primos:z(o.primos)+z(e.primo),pede:{},mel:{escudo:g,refl:c('refl',[1,6,11,14,16]),primo:c('primo',[1,3,6,11,15]),pesc:1}}},
 jornada(o={}){o=this.passa(o);const m=""")
r("arm:i('arm'),parm:i('parm'),mel:m('mel',{escudo:1,refl:1,primo:1})","rg:2,mel:m('mel',{escudo:0,refl:1,primo:1,pesc:1})")
r("k==='arm'?j.parm:k==='primo'","k==='primo'");r("else if(k==='arm')j.parm+=q;else if(k==='primo')j.primos+=q;","else if(k==='arm')j.bag.escudo+=q;else if(k==='primo')j.primos+=q;")
r("'cb','arm','escudo'","'cb','escudo'");r("k==='arm'?10:","")
r("itemV(k){return","itemV(k){return k==='arm'||")
r("X.pesc=j.pesc;X.pocoes=[...j.pocoes];return X}","X.pesc=j.pesc;X.pocoes=[...j.pocoes];X.cour=j.mel.escudo?this.COUR[j.mel.escudo-1]:0;return X}")
r("jornadaDe(p,fo){const j=this.jornada({nj:this.NVF[Math.min(19,p)],arm:Math.min(5,Math.floor(p/5))});",""" courF(p){return[0,1,6,11][Math.min(3,Math.floor(p/5))]},
 jornadaDe(p,fo){const j=this.jornada({rg:2,nj:this.NVF[Math.min(19,p)],mel:{escudo:this.courF(p)}});""".lstrip())
r("j=this.jornada({nj:n,arm:Math.floor(p/5)})","j=this.jornada({rg:2,nj:n,mel:{escudo:this.courF(p)}})")
r("if(d.nl){j.caj[k]=d.nl;","if(d.nl){j.caj[k]=this.grauV(d.nl);")
# ---- cajado ----
r("ganhaCaj(X,k,n){if(X.jo){const j=X.jo;j.caj[k]=Math.min(this.CUSJ.length,(j.caj[k]||0)+1);j.arma=X.arma=k;X.nl=j.caj[k];return}","CAJI:5,ganhaCaj(X,k,n){if(X.jo){const j=X.jo;[j.caj[k],j.ped[k]]=this.sobeG(j.caj[k]||0,(j.ped[k]||0)+this.CAJI);j.arma=k;this.empunha(X,k);return}")
r(" // cajado pronto e Primordial inteiro são raros"," // na história, o cajado da classe luta pelo menos como R3\n empunha(X,k){X.nl=Math.max(X.jo.caj[k],this.CAJCL[X.cam]===k?this.grauV(this.NCL):0);X.arma=k},\n // cajado pronto e Primordial inteiro são raros")
r("X.nl=Math.max(X.nl,this.NCL)}","X.nl=Math.max(X.nl,X.jo?this.grauV(this.NCL):this.NCL)}")
r("X.nl=this.CAJCL[X.cam]===tipo?this.NCL:1;","X.nl=this.CAJCL[X.cam]===tipo?this.NCL:1;if(X.jo)X.nl=this.grauV(X.nl);")
r("if(w.primo&&!ss[k].p){","if(w.primo&&!ss[k].p&&!X.jo){")
r("X.bag.escudo+=z.escudo;","if(z.escudo){if(X.jo)X.bag.escudo+=z.escudo;this.poeC(X)}")
# o que cai dos monstros na história já é cópia inteira
r("const esc=this.tira1(X.jo?{...this.CHESC,arm:5}:this.CHESC,rnd);if(esc==='arm'){X.jo.parm++;return{caj,esc,pronto:this.podeA(X.jo)}}let pronto=false;","const esc=this.tira1(X.jo?this.CHESCJ:this.CHESC,rnd);if(X.jo){if(esc==='pesc')X.pesc++;else if(esc==='primo')X.primos++;else X.bag[esc]++;return{caj,esc,pronto:true}}let pronto=false;")
r("CHESC:{escudo:4,pesc:4,refl:3,primo:1},","CHESC:{escudo:4,pesc:4,refl:3,primo:1},CHESCJ:{escudo:9,pesc:4,refl:2.5,primo:1.6},")
r("if(esc==='primo')X.primos++;else X.bag[esc]++}}return","if(esc==='primo')X.primos++;else if(esc==='escudo')this.poeC(X);else X.bag[esc]++}}return")
# ---- Couraça: absorve depois do Primordial e do Revide ----
r("else if(c.escudo)X.bag.escudo++;","else if(c.escudo)this.poeC(X);")
r("else if(v==='pesc')X.pesc++;else X.bag[v]++;return true}","else if(v==='pesc')X.pesc++;else if(v==='escudo')this.poeC(X);else X.bag[v]++;return true}")
r("podePrat(X,k){if(X.jo&&k==='peca')return false;","podePrat(X,k){if(X.jo&&k==='peca'||k==='esc'&&this.VIT==='escudo'&&this.inteira(X))return false;")
r("escudo:false,primo:false,primos:0","cour:0,primo:false,primos:0")
r("refl:false,escudo:false}},","refl:false}},")
r("X.bag.escudo?.3:Math.min(6,am*w.esc)","Math.min(6,am*w.esc)*Math.max(.05,1-(X.cour||0)/this.courM(X))")
r("z==='pesc'?X.pesc>=this.PESC:X.bag[z]","z==='pesc'?X.pesc>=this.PESC:z==='escudo'?(X.cour||0)>this.courM(X)*.4:X.bag[z]")
r("return k==='primo'?X.primos>0&&!X.primo:X.bag[k]>0","return k==='escudo'?false:k==='primo'?X.primos>0&&!X.primo:X.bag[k]>0")
r("this.usa(X,'refl');else if(X.bag.escudo&&rnd()<p*(.5+n/2)+.1)this.usa(X,'escudo')}","this.usa(X,'refl')}")
r("this.usa(X,'primo')||this.usa(X,'refl')||this.usa(X,'escudo')","this.usa(X,'primo')||this.usa(X,'refl')")
r("const d=X.escudo?this.corE(r[k],X):r[k];","const d=r[k];")
r("  for(const[k,X]of[['eu',A],['ele',B]])if(r[k]&&X.escudo){r[k]=this.corE(r[k],X);r['bar_'+k]=true}\n","")
r("  r.abs={eu:false,ele:false};","  const bateu={eu:r.eu,ele:r.ele};for(const[k,X]of[['eu',A],['ele',B]]){const c=Math.min(X.cour||0,r[k]);if(c>0){X.cour-=c;r[k]-=c;r['cou_'+k]=c}}\n  r.abs={eu:false,ele:false};")
r("if(this.ABS&&r[k]>0&&","if(this.ABS&&bateu[k]>0&&")
r("if(X.escudo){r.leva=this.corE(r.leva,X);r.cort=true}if(X.refl&&r.leva>1){r.volta=this.volE(r.leva,X);r.leva-=r.volta}return r}","if(X.refl&&r.leva>1){r.volta=this.volE(r.leva,X);r.leva-=r.volta}r.cou=Math.min(X.cour||0,r.leva);r.leva-=r.cou;return r}")
r("fimLeva(X){X.primo=X.refl=false;X.escudo=!!X.couraca}","fimLeva(X){X.primo=X.refl=false}")
r("X.salvo=X.primo=X.refl=false;X.escudo=!!X.couraca;","X.salvo=X.primo=X.refl=false;")
r("X.escudo=!!X.couraca;X.primo=false;","X.primo=false;")
r("X.escudo=X.primo=X.refl=X.seloOn=false;X.selo=null","X.primo=X.refl=false;X.cour=0;X.selo=null")
r("-(X.jo?.arm||0)","",2);r("-(B.jo?.arm||0)","")
r("bl=false,cort=false,volta=0;","bl=false,volta=0;");r("bl:true,cort,volta}","bl:true,volta,cou:0}")
r("if(X.escudo){g=this.corE(g,X);cort=true}if(X.refl&&g>1){volta=this.volE(g,X);g-=volta}return{leva:g,bl,cort,volta}","if(X.refl&&g>1){volta=this.volE(g,X);g-=volta}const cou=Math.min(X.cour||0,g);return{leva:g-cou,bl,volta,cou}")
# último mestre: em vez de cortar metade, usa uma Couraça do tamanho da vida dele
r("if(L.couraca)B.couraca=B.escudo=true;","")
r("X.vida=X.max=Math.round(X.max*f)},","X.vida=X.max=Math.round(X.max*f);if(this.lugar.couraca)B.cour=(B.cour||0)+B.max},")
# ---- Selo do silêncio ----
i=t.index(" // chance de o escudo elemental do outro (O)");k=t.index("\n",t.index(" palpite(X,O){"))+1;t=t[:i]+" // o Selo do outro (O) cala um elemento de X nesta rodada\n calado(X,O,e){return e<4&&O.selo!=null&&O.selo===e},\n"+t[k:]
r("nv:X.vn,selo:null,temSelo:X.selo!==null,","nv:X.vn,")
r("&&!(O.selo!==null&&this.palpite(X,O)[m[h]]>.5)","")
i=t.index(" // em qual dado o escudo de X age:");k=t.index("\n",t.index(" alvo(X,O,vals"))+1;t=t[:i]+t[k:]
r("if(a<4&&B.seloOn&&B.selo===a){r.ele=0;r.bEle=true;if(r.g==='eu')r.g=null}if(b<4&&A.seloOn&&A.selo===b){r.eu=0;r.bEu=true;if(r.g==='ele')r.g=null}","for(const[k,X]of[['eu',A],['ele',B]])if(X.selo!=null&&r[k]&&this.selR(X))r[k]=Math.ceil(r[k]*(1-this.selR(X))-1e-9);")
r("[[A,B,'ele',a,'bEle'],[B,A,'eu',b,'bEu']]","[[A,B,'ele',a],[B,A,'eu',b]]");r("for(const[X,O,k,e,s]of","for(const[X,O,k,e]of");r("if(X.sacF&&e<4&&!r[s])","if(X.sacF&&e<4)")
r("X.selo=null;X.seloOn=false;","X.selo=null;")
r("selo:null,seloOn:false,","selo:null,")
r("escudaSo(X,O,n,rnd=Math.random){if(X.pesc<this.PESC||X.selo!==null)return false;const a=this.ameaca(X,this.visto(O));return a.v+(1-n)*(rnd()*4-2.5)>(X.pesc>3?1.2:2.2)?this.montaEscudo(X,a.e):false}","escudaSo(X,O,n,rnd=Math.random){if(X.pesc<this.PESC||X.selo!==null)return false;const V=this.visto(O),e=V.atk.indexOf(Math.max(...V.atk)),s=V.atk.reduce((a,b)=>a+b,0),q=V.atk[e]/(s||1);return V.atk[e]>=5&&rnd()<(q>.45?.5:.2)*(.5+n*.8)+(O.cargas.length?.25:0)?this.montaEscudo(X,e):false}")
r("for(let a=0;a<4;a++){const r=this.choque(v,a,b,A,B)","for(let a=0;a<4;a++){if(this.calado(A,B,a))continue;const r=this.choque(v,a,b,A,B)")
r(" pensa(vals,A,B,n,hist=[],rnd=Math.random){"," pensa(vals,A,B,...r){const s=B.selo;return this.pensa0(vals,A,B,...r).map(e=>s==null||e!==s?e:[0,1,2,3].filter(x=>x!==s).sort((x,y)=>A.atk[y]-A.atk[x])[0])},\n pensa0(vals,A,B,n,hist=[],rnd=Math.random){")
r("const W0=this.palpite(A,B),alto=Math.max(...vals);return vals.map(v=>{const W=v===alto?W0:W0.map(x=>x*.2);","const W=[0,1,2,3].map(e=>+this.calado(A,B,e)),Z=[0,1,2,3].map(e=>+this.calado(B,A,e));return vals.map(v=>{")
r("-bon(B,b):0)}))","-bon(B,b):0)-W[a]*999+Z[b]*999}))")
r("(hb[j]*.7+cq[j]/T*.3)","(Z[j]?0:hb[j]*.7+cq[j]/T*.3)")
r("Math.max(...[0,1,2,3].map(e=>this.bate(v,this.carga(V,e),e,V,X))","Math.max(...[0,1,2,3].filter(e=>!this.calado(O,X,e)).map(e=>this.bate(v,this.carga(V,e),e,V,X))")
# ---- Arcanista: a ordem dos próprios dados. vb = dado de quem é B, quando a ordem é outra ----
r("aplica(v,a,b,A,B,ca=0,cb=0){const r=this.choque(v,a,b,A,B,ca,cb);","aplica(v,a,b,A,B,ca=0,cb=0,vb=v){const r=this.choque(v,a,b,A,B,ca,cb,vb);")
r("choque(v,a,b,A,B,ca=0,cb=0){const r=this.choque1(v,a,b,A,B,ca,cb);","choque(v,a,b,A,B,ca=0,cb=0,vb=v){const r=this.choque1(v,a,b,A,B,ca,cb,vb);")
r("choque1(v,a,b,A,B,ca=0,cb=0){","choque1(v,a,b,A,B,ca=0,cb=0,vb=v){")
i=t.index(" choque1(v,a");k=t.index(" // força do dragão",i) if " // força do dragão" in t[i:] else i+1500
s=t[i:k];c=s.count("(v,cb,b,B,A)");assert c>=3,c;t=t[:i]+s.replace("(v,cb,b,B,A)","(vb,cb,b,B,A)")+t[k:]
r("X.cargas=[...X.cargas,v];r.abs[k]=true","X.cargas=[...X.cargas,k==='eu'?vb:v];r.abs[k]=true")
r(" // o computador decide se pula um ataque para carregar",""" // só o Arcanista muda os próprios dados de lugar. A ordem é uma lista: em cada posição, qual dado original vai ali
 podeOrd(X){return X.cam==='arcanista'},ordem(l){return Array.isArray(l)&&l.length===3&&[0,1,2].every(i=>l.includes(i))?[...l]:[0,1,2]},
 // o computador: contra monstro (mo), se os outros dois dados bastam para derrubar, deixa o mais forte por último e guarda; senão, bate do mais forte para o mais fraco. No duelo, abre com o mais forte ou embaralha
 ordSo(X,vals,m,s,mo,rnd=Math.random){const I=[0,1,2];if(!this.podeOrd(X)||vals.length!==3)return{o:I,m,s};m=[...m];const d=I.map(i=>mo?this.caca(vals[i],m[i],mo.el,X,1,s===i?this.carga(X,m[i]):0).dano:m[i]<4?vals[i]:0),q=[...I].sort((a,b)=>d[b]-d[a]);let o=q;
  if(mo){if(s<0&&X.cargas.length<this.MAXC&&X.vida>X.max*.35&&!m.includes(4)&&d[q[1]]+d[q[2]]>=mo.vida)m[q[0]]=4;o=[...q.filter(i=>m[i]!==4),...q.filter(i=>m[i]===4)]}else if(rnd()<.5)o=I.map(i=>[i,rnd()]).sort((a,b)=>a[1]-b[1]).map(a=>a[0]);
  return{o,m:o.map(i=>m[i]),s:s<0?-1:o.indexOf(s)}},
 // o computador decide se pula um ataque para carregar""")
open(F,'w').write(t)
for x in["couraca","X.escudo","corE","frac(","palpite","seloOn","temSelo","parm","CUSA","MELMAX","CUSJ"]:
    for l in t.split('\n'):
        if x in l: print(x,'|',l[max(0,l.index(x)-60):l.index(x)+60])
