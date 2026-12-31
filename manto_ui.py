# telas do manto como segundo equipamento: poder, nível, marcas, despertar
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def bloco(a,fim,b):
    global t;assert t.count(a)==1,(t.count(a),a[:90]);i=t.index(a);j=t.index(fim,i);t=t[:i]+b+t[j:]
r('VERP=14','VERP=15')
r("PARTE=['rr',","PARTE=['mm','mt','mtf','ma','rr',");r("PARTE.slice(0,30)","PARTE.slice(0,34)")
# textos do poder
r("const mantoDe=m=>","""const MTP=[v=>`cura você em ${v}`,v=>`explode e tira ${v} do outro mago`,v=>`seu próximo golpe bate de novo, com ${pct(v)} da força`,v=>`os próximos ${M.MPT} golpes em você saem ${pct(v)} mais fracos`],pct=v=>Math.round(v*100)+'%',nomeMt=m=>{const e=M.manto(m),n=M.nivM(m);return e<0?'':`Manto de ${M.NOME[e]}${n?' '+NC(n):''}`},
 poderMt=m=>{const e=M.manto(m),v=M.forM(m);return v?`A cada ${M.MMK} golpes que você leva, ele desperta: ${MTP[e](v)}.`:''},faltaMt=m=>{const n=M.nivM(m),s=m.def.reduce((a,b)=>a+b,0),f=M.MLV[n]-s;return n<M.MLV.length?[f,NC(n+1)]:null};
const mantoDe=m=>""")
r("mantoDe(m)>=0&&`manto de ${M.NOME[mantoDe(m)]}`","mantoDe(m)>=0&&nomeMt(m)")
# a conta do golpe não tem mais desconto do manto
bloco("const conta1=","\n","const conta1=(X,O,e,v,c)=>{const b=M.bate(v,c,e,X,{def:[0,0,0,0],cam:null})-v;return`${v} do dado${b?` +${b} de ${M.NOME[e]}`:''}${O.casca&&X.arma!=='perfurante'?` −${O.casca} da casca de pedra`:''}`};")
# Perfurante
r("v=>`ignora o manto dele${v?`; +${v} de dano`:''}`","(v,l,j)=>`atravessa ${pct(M.fura({arma:'perfurante',nl:l,jo:j}))} dos escudos${v?`; +${v} de dano`:''}`")
r("perfurante:v=>v?`+${v} de dano`:'ignora manto'","perfurante:(v,l)=>`${pct(M.fura({arma:'perfurante',nl:l}))} dos escudos`")
r("['O manto dele segura todos os elementos.','perfurante']","['Uma casca de pedra enfraquece todo golpe nele, e só o Perfurante atravessa.','perfurante']")
r("e o manto não segura.`","e o seu manto continua despertando.`")
# montar
r("<span>Manto<small>defesa e vida</small></span>","<span>Manto<small>poder e vida</small></span>")
i=t.index("msg(s?(p=>`<b>${s>1?`Distribua os");j=t.index(":`<b>${titulo(m)}</b>",i)
t=t[:i]+"""const mv=M.manto(m),f=faltaMt(m);msg(mv>=0?`<span class="mti e${mv}"><img src="arte/i_man${mv}.webp" alt=""><span><b>${nomeMt(m)}</b>${poderMt(m)} ${f?`${f[0]>1?'Faltam':'Falta'} ${f[0]} ${f[0]>1?'cristais':'cristal'} para o ${f[1]}.`:''}</span></span>`:s?`<b>Ataque ou manto?</b>Com ${M.MLV[0]} cristais, o manto ganha um poder. O elemento diz qual. Cada cristal nele também dá +${M.DV} de vida.`"""+t[j:]
r("passo(1);pinta();const ini=JSON.stringify(m.atk);","passo(1);pinta();const ini=JSON.stringify(m.atk),mn0=M.nivM(m)+'/'+M.manto(m);")
r("if(ini!==JSON.stringify(m.atk))pinta()}","pinta();if(M.nivM(m)&&mn0!==M.nivM(m)+'/'+M.manto(m))await novoMt(m)}")
r("async function virouM(q){","""// o manto subiu de nível ou mudou de elemento: aparece grande, como um cajado novo
async function novoMt(m){const e=M.manto(m),[x,y]=ponto('eu');toca('forja');onda(x,y,COR[e],150);faisca(x,y,COR[e],50,10);const d=document.createElement('div');d.className='mutv mtv e'+e;d.style.setProperty('--c',COR[e]);d.innerHTML=`<img src="arte/i_man${e}.webp" alt=""><b>${nomeMt(m)}</b><p>${poderMt(m)}</p>`;app.append(d);await T(calmo?900:1900);d.remove()}
// as três marcas do manto, na linha embaixo da cena, uma ponta para cada mago
function marcasMt(){const ar=app.querySelector('.arena');if(!ar||!E)return;const a=ar.getBoundingClientRect();for(const q of['eu','ele']){const X=E[q],g=$(q),e=X?mantoDe(X):-1,on=g&&e>=0&&M.nivM(X)&&!(E.mon&&!E.mon.dr&&E.mon.q!==q);let d=app.querySelector('.mms.'+q);if(!on){d?.remove();continue}if(!d){d=document.createElement('div');d.className='mms '+q;app.append(d)}const r=g.getBoundingClientRect(),h=`<i></i>`.repeat(M.MMK);if(d.childElementCount!==M.MMK)d.innerHTML=h;[...d.children].forEach((c,i)=>c.className=i<(X.mm||0)?'on':'');d.style.setProperty('--c',COR[e]);d.style.setProperty('--im',`url(arte/i_e${e}.webp)`);const p=app.getBoundingClientRect(),de=a.bottom>p.bottom-30;d.style.left=(q==='eu'?a.left-p.left+(de?44:50):a.right-p.left-(de?44:50))+'px';d.style.top=a.bottom-p.top-(de?17:3)+'px'}}
// a terceira marca acendeu: o manto desperta. alvo = quem leva a explosão
async function desperta(q,w,alvo){const X=E[q],e=w.e,[x,y]=ponto(q),eu=q==='eu',c=COR[e],cx=Math.max(110,Math.min(x,app.clientWidth-110));msg(`<b style="color:${c}">${eu?'Seu manto':'O manto dele'} de ${M.NOME[e]} despertou</b>${[eu?`Curou ${w.v} de vida.`:`Ele curou ${w.v} de vida.`,`Explodiu: −${w.v} ${alvo==='mon'?'no monstro':eu?'nele':'em você'}.`,`O próximo golpe ${eu?'seu':'dele'} bate de novo.`,`Os próximos ${M.MPT} golpes ${eu?'em você':'nele'} saem ${pct(w.v)} mais fracos.`][e]}`);
 toca(['v0','rugido','v2','escudo'][e]);{const ar=app.querySelector('.arena'),r=$(q).getBoundingClientRect(),a=ar.getBoundingClientRect(),d=document.createElement('img');d.className='mdp';d.alt='';d.src=`arte/i_man${e}.webp`;const h=Math.min(a.height*.62,r.height*1.15);d.style.cssText=`height:${h}px;width:${h}px;left:${Math.max(h/2,Math.min(x,a.width-h/2))}px;top:${Math.min(r.top-a.top+r.height*.5,a.height-h*.5)}px;--c:${c}`;ar.append(d);d.animate([{opacity:0,transform:'translate(-50%,-50%) scale(.5)'},{opacity:1,transform:'translate(-50%,-50%) scale(1.12)',offset:.25},{opacity:1,transform:'translate(-50%,-50%) scale(1)',offset:.65},{opacity:0,transform:'translate(-50%,-50%) scale(1.5)'}],{duration:calmo?500:1050,easing:'ease-out'}).onfinish=()=>d.remove()}
 if(!calmo){circulo(q,c);parte(e,x,y,9,46)}for(const z of[80,130,190])onda(x,y,c,z);await T(620);
 if(e===0){numero(cx,y-20,w.v?'+'+w.v:'vida cheia','#8fd0ff',!w.v);vidas()}if(e===2)numero(cx,y-20,'golpe duplo',c,1);if(e===3)numero(cx,y-20,'pele de pedra',c,1);
 if(e===1){await voa(1,q,1,w.v,alvo==='mon'?'mon':undefined);if(alvo==='mon'){const[a,b]=ponto('mon');parte(1,a,b,11,50);onda(a,b,c,120);numero(a,b-24,'−'+w.v,c);treme(1)}else{await fere(alvo,w.v,1);treme(1)}}
 marcasMt();await T(480)}
async function virouM(q){""")
r("let preM='';function vidas(){","let preM='';function vidas(){requestAnimationFrame(marcasMt);")
r(" requestAnimationFrame(escudos);st.fundo=["," requestAnimationFrame(escudos);requestAnimationFrame(marcasMt);st.fundo=[")
# duelo
bloco("  for(const[q,e]of[['eu',b],['ele',a]])if(r.abs[q]){","\n","""  for(const[q,o]of[['eu','ele'],['ele','eu']])if(r.rep[q]||r['rc_'+q]){msg(`<b style="color:${COR[2]}">O manto de Ar repetiu ${q==='eu'?'seu golpe':'o golpe dele'}</b>${o==='eu'?'Você perde':'Ele perde'} mais ${r.rep[q]}.`);const[x,y]=ponto(q);toca('v2');onda(x,y,COR[2],110);await voa(2,q,1,r.rep[q]);if(r['rc_'+q])await cobriu(o,r['rc_'+q]);await fere(o,r.rep[q],2);await T(420)}
  for(const[q,o]of[['eu','ele'],['ele','eu']])if(r.man[q])await desperta(q,r.man[q],o);""")
r("{const x=r.ele+r.volta.ele+(r.mal_ele||0)+(r.nec_ele||0),y=r.eu+r.volta.eu+(r.mal_eu||0)+(r.nec_eu||0),","{const mx=k=>(r.rep[k]||0)+(r.man[k]?.e===1?r.man[k].v:0),x=r.ele+r.volta.ele+(r.mal_ele||0)+(r.nec_ele||0)+mx('eu'),y=r.eu+r.volta.eu+(r.mal_eu||0)+(r.nec_eu||0)+mx('ele'),")
r("...(r.abs.eu?['+1 carga']:[])","...(r.man.eu?['manto']:[])")
# monstro: as marcas acendem com os golpes dele também
r("await T(rapido?380:950);if(vv)await T(1200);await trocaC();if(r.volta){mo.vida-=r.volta;const[a,b]=ponto('mon');","await T(rapido?380:950);if(vv)await T(1200);await trocaC();const mw=p>0&&X.vida>0?M.marca(X):null;vidas();if(mw){await desperta(q,mw,'mon');if(mw.e===1){mo.vida-=mw.v;placa(mo)}}if(r.volta||mw?.e===1){mo.vida-=r.volta||0;const[a,b]=ponto('mon');if(r.volta){")
r("numero(a,b-10,'−'+r.volta,'#7dffa8');placa(mo);await T(500);","numero(a,b-10,'−'+r.volta,'#7dffa8')}placa(mo);await T(500);")
r("numero(x,y-24,'−'+r.dano,COR[e]);","numero(x,y-24,'−'+r.dano,COR[e]);if(r.rep)numero(x,y-54,'golpe duplo',COR[2],1);")
# dragão
r("const dn=M.caca([E.dados,E.dadosE][k][i],e,9.5,X,1,sc).dano;","let dn=M.caca([E.dados,E.dadosE][k][i],e,9.5,X,1,sc).dano;const rp=M.repete(X,dn);dn+=rp;if(rp){const[a,b]=ponto(q);onda(a,b,COR[2],110);numero(Math.max(110,Math.min(a,app.clientWidth-110)),b-30,'golpe duplo',COR[2],1)}")
r("const vv=[0,0];od.forEach(","const vv=[0,0],pp=[0,0];od.forEach(");r("mo.st.tomou[k]+=p;","mo.st.tomou[k]+=p;pp[k]=p;")
r("for(const k of[0,1])if(vv[k])await segunda(QS[k]);await trocaC();","for(const k of[0,1])if(vv[k])await segunda(QS[k]);await trocaC();if(A.vida&&B.vida)for(const k of od){const w=pp[k]>0&&M.marca(P[k]);if(w){await desperta(QS[k],w,'mon');if(w.e===1)M.fereDragao(mo,P[k],k,w.v);placa(mo)}}vidas();")
# figura: o nível do manto muda o desenho no corpo
r("manto:mantoDe(m),esc:","manto:mantoDe(m),mnv:mantoDe(m)<0?0:M.nivM(m),esc:")
# escamas de dragão
r("PARTE=['mm',","PARTE=['esca','mm',");r("PARTE.slice(0,34)","PARTE.slice(0,35)")
r("cri:`+${n} cristais`","esca:`${n} escamas`,cri:`+${n} cristais`")
r('const ARTI=new Set([','const ARTI=new Set(["esca", ')
r("c.sang?'sang':c.elx","c.esca?'esca':c.sang?'sang':c.elx")
r("item=c=>c.sang?","item=c=>c.esca?['b7','','Escamas de dragão',`cada uma vale ${M.ESV} cristais de qualquer elemento`]:c.sang?")
r("['sang',{sang:1},0,X.sang||0],","['sang',{sang:1},0,X.sang||0],['esca',{esca:1},0,X.esca||0],");r("!(x[0]==='sang'||","!(x[0]==='sang'||x[0]==='esca'||")
r("const CURTO={sang:'Sangue',","const CURTO={esca:'Escamas',sang:'Sangue',")
r("p2:'',sang:'',","p2:'',esca:'',sang:'',")
r("...Object.fromEntries(['p1','p2','sang',","esca:'Use na hora de encaixar os cristais.',...Object.fromEntries(['p1','p2','sang',")
r(" if(!m.solto.some(v=>v))return;E.fase='monta';"," if(!m.solto.some(v=>v)&&!m.esca)return;let et=0;E.fase='monta';")
r('''<button data-p="tm">Tudo manto</button></div>`:''}`;''','''<button data-p="tm">Tudo manto</button></div>`:''}${m.esca?`<div class="esc4"><img src="arte/i_esca.webp" alt=""><span><b>${m.esca} ${m.esca>1?'escamas':'escama'}</b><small>valem ${M.ESV} cada</small></span>${[0,1,2,3].map(e=>`<button class="enc e${e}" data-p="es${e}" aria-label="Usar em ${M.NOME[e]}">${IC[e]}</button>`).join('')}<button class="et" data-p="et" aria-pressed="${!!et}">${et?'todas':'uma'}</button></div>`:''}`;''')
r("if(r==='go')break;if(r[0]==='t'){m.solto","if(r==='go')break;if(r==='et'){et=!et;toca('toque');continue}if(/^es\\d/.test(r)){const n=M.usaEsca(m,+r[2],et?m.esca:1);if(n){toca('bom');const[x,y]=ponto('eu');faisca(x,y,COR[+r[2]],16,7)}continue}if(r[0]==='t'){m.solto")
r("` O manto dele segura ${M.NOME[mantoDe(E.ele)]} e é fraco contra ${M.NOME[(mantoDe(E.ele)+3)%4]}.`","M.nivM(E.ele)?` ${nomeMt(E.ele)}: ${M.MMK-(E.ele.mm||0)>1?`faltam ${M.MMK-(E.ele.mm||0)} golpes`:'falta 1 golpe'} para despertar.`:''")
# escola e prova
r("No <b>manto</b>, viram defesa e dão mais vida.","No <b>manto</b>, dão mais vida e fortalecem o poder dele.")
i=t.index("await fala('Seu manto ficou de Fogo: golpe de");j=t.index("\n",i)
t=t[:i]+"A.def[1]=Math.max(A.def[1],M.MLV[0]);M.vigia(A);A.mm=2;pinta();vidas();await fala('Agora você tem um manto de Fogo. Cada golpe que você leva acende uma marca, na borda da cena. Já há duas acesas. Na terceira, ele desperta sozinho e solta o poder.');"+t[j:]
i=t.index("await fala(`Viu? O golpe de Fogo bateu no manto e virou uma carga sua.");j=t.index("De agora em diante",i)
t=t[:i]+"await fala(`Viu? O manto despertou e explodiu nele. O de Água cura você, o de Terra enfraquece os golpes e o de Ar faz seu golpe bater duas vezes. "+t[j:]
r("Vamos ver como se usa a sua carga, e como se defender da dele.","Vamos ver como guardar a força de um dado para soltar depois, e como se defender quando ele faz isso.")
r("x:'No ataque. O manto é defesa e vida.'","x:'No ataque. O manto dá vida e um poder.'")
i=t.index(" qEl(1,'Seu manto é de #.");j=t.index(" {l:1,p:'Beber uma poção",i)
t=t[:i]+""" {l:1,p:'Quantos golpes fazem o manto despertar?',o:['Três','Um','Dez'],x:'São três. Cada golpe que você leva acende uma marca.'},
 {l:1,p:'O que decide o poder do manto?',o:['O elemento com mais cristais nele','O cajado que você usa','O número do dado'],x:'O elemento. O manto de Fogo explode, e o de Água cura, por exemplo.'},
"""+t[j:]
# bolsa: o poder do manto dos dois
r("${ficha(X,eu)?`<p class=\"fi\">${ficha(X,eu)}</p>`:''}","${ficha(X,eu)?`<p class=\"fi\">${ficha(X,eu)}</p>`:''}${!k&&mantoDe(X)>=0&&M.nivM(X)?`<div class=\"mti e${M.manto(X)}\"><img src=\"arte/i_man${M.manto(X)}.webp\" alt=\"\"><span><b>${nomeMt(X)}</b>${eu?poderMt(X):`Desperta a cada ${M.MMK} golpes que ele leva.`}</span></div>`:''}")
i=t.index("</style>")
t=t[:i]+""".esc4{display:grid;grid-template-columns:44px minmax(78px,1.5fr) repeat(4,minmax(0,1fr)) minmax(48px,1fr);gap:5px;align-items:center;margin-top:7px}.esc4 img{width:44px;height:44px;border-radius:9px;box-shadow:0 0 0 2px #c9a4ff,0 0 12px #a06cff88}.esc4 b{display:block;font:700 19px/1 Teko,sans-serif;color:#e0c8ff}.esc4 small{display:block;font-size:13px;color:var(--dim);line-height:1.1}.esc4 .enc{min-height:44px!important}.esc4 .et{min-height:44px;border:2px solid #c9a4ff;border-radius:10px;background:#1c1230;color:#e0c8ff;font:700 17px/1 Teko,sans-serif;padding:3px 2px 0}
"""+t[i:]
i=t.index("</style>")
t=t[:i]+""".mti{display:flex;gap:9px;align-items:center;text-align:left;font-size:14.5px;line-height:1.2}.mti img{width:58px;height:58px;border-radius:10px;flex:none;box-shadow:0 0 0 2px currentColor}.mti>span{color:#fff}.mti b{display:block}.mti.e0{color:#4db2ff}.mti.e1{color:#ff8a45}.mti.e2{color:#bff5e6}.mti.e3{color:#e0a03c}.mti b{color:var(--mt,inherit)}
#bolsa .mti{margin:8px 0;padding:7px;border-radius:12px;background:#0003}
.mtv{background:radial-gradient(circle,color-mix(in srgb,var(--c) 32%,#05080c),#05080cf2);animation-duration:1.9s}.mtv img{width:min(70vw,44vh);box-shadow:0 0 0 3px var(--c),0 0 60px color-mix(in srgb,var(--c) 70%,transparent)}.mtv b{color:var(--c)}.mtv p{max-width:300px;text-align:center;color:#fff;font-size:17px;line-height:1.25;margin:2px 16px 0}
.mms{position:absolute;z-index:3;display:flex;gap:8px;transform:translate(-50%,-50%);pointer-events:none}.mms i{position:relative;width:20px;height:20px;border-radius:50%;background:var(--im) center/118%;border:2px solid #0009;filter:grayscale(.85) brightness(.5);opacity:.85;transition:filter .3s,opacity .3s}
.mms i.on{opacity:1;filter:brightness(1.35) saturate(1.25);border-color:#fff;box-shadow:0 0 4px 1px #fff,0 0 10px 4px var(--c),0 0 22px 8px color-mix(in srgb,var(--c) 60%,transparent);border-color:color-mix(in srgb,var(--c) 45%,#fff);animation:mmp .5s ease-out,mms 1.1s .5s ease-in-out infinite alternate}.mms i.on:before{content:'';position:absolute;inset:-6px;border-radius:50%;background:conic-gradient(#0000 0 8%,#fff 12%,var(--c) 17%,#0000 26% 50%,var(--c) 58%,#fff 62%,#0000 76%);-webkit-mask:radial-gradient(circle,#0000 58%,#000 62% 69%,#0000 72%);mask:radial-gradient(circle,#0000 58%,#000 62% 69%,#0000 72%);animation:mmg 2.4s linear infinite}
@keyframes mms{to{box-shadow:0 0 6px 2px #fff,0 0 15px 6px var(--c),0 0 30px 12px color-mix(in srgb,var(--c) 65%,transparent)}}@keyframes mmp{0%{transform:scale(.4)}55%{transform:scale(1.9)}100%{transform:scale(1)}}@keyframes mmg{to{transform:rotate(1turn)}}
.mdp{position:absolute;z-index:4;border-radius:50%;object-fit:cover;pointer-events:none;mix-blend-mode:screen;-webkit-mask:radial-gradient(circle,#000 45%,#0000 70%);mask:radial-gradient(circle,#000 45%,#0000 70%);filter:drop-shadow(0 0 18px var(--c)) brightness(1.25)}
@media (prefers-reduced-motion:reduce){.mms i.on,.mms i.on:before{animation:none}}@media (orientation:landscape) and (max-height:540px){.mti img{width:44px;height:44px}.mti{font-size:13px}.mtv{grid-template-columns:auto auto;grid-auto-flow:column;gap:0 20px;justify-content:center}.mtv img{grid-row:1/3;width:60vh}}
"""+t[i:]
open(F,'w').write(t)
F='/home/user/duelo/cena.js';t=open(F).read()
# nível do manto no desenho: E.x = elemento + .05 + .2 por nível
r("elem(e,vec2(u.x,u.y),v);al=mix(al,f.rgb,m.r);br=f.a*m.r;}","""elem(e,vec2(u.x,u.y),v);al=mix(al,f.rgb,m.r);br=f.a*m.r;
  float nl=e<0?0.:floor(fract(E.x)*5.);if(nl>.5){vec2 q1=vec2(.010/E.y,.010),q2=q1*2.3,q3=q1*(3.6+nl*.5);
   #define viz(q) min(min(tl(M,t+vec2(q.x,0)).r,tl(M,t-vec2(q.x,0)).r),min(tl(M,t+vec2(0,q.y)).r,tl(M,t-vec2(0,q.y)).r))
   float a1=viz(q1),a2=viz(q2),a3=viz(q3),bd=m.r*(1.-smoothstep(.25,.7,a1)),f2=smoothstep(.6,.9,a2)*(1.-smoothstep(.25,.7,a3)),bri=.55+.9*v+.5*pow(max(0.,sin(u.y*9.+u.x*7.-T*1.6)),12.);
   vec3 me=nl<1.5?vec3(.78,.84,.92):nl<3.5?vec3(1.,.74,.27):vec3(1.,.86,.5);al=mix(al,me*bri,bd*(nl<1.5?.7:.95));br=max(br,bd*(.15+nl*.13));
   if(nl>1.5){vec2 g=fract(vec2(u.x*E.y,u.y)*(26.-nl))-.5;float z=smoothstep(.36,.22,abs(g.x)+abs(g.y))*f2;float pu=.75+.25*sin(T*2.4+u.y*10.);al=mix(al,mix(me,ce*1.3+.15,nl>2.5?.75:.2)*(nl>2.5?1.25*pu:bri),z*.9);br=max(br,z*(nl-1.)*.3);}
   if(nl>2.5&&Jo!=1){vec2 g=vec2((u.x-.6)*E.y,u.y-.5);float d=length(g),an=atan(g.y,g.x),R0=.075+.018*step(3.5,nl),li=smoothstep(.006,.002,abs(d-R0))+smoothstep(.005,.0015,abs(d-R0*.8))*.7,es=abs(cos(an*(nl>3.5?4.:2.)+T*.25));li+=smoothstep(.007,.0015,abs(d-R0*(.28+.42*es)))*.9;if(nl>3.5)li+=smoothstep(.02,.0,abs(d-R0*1.22)*step(.6,sin(an*12.-T*.5)))*step(R0*1.1,d)*step(d,R0*1.34)*.8;li=min(1.,li)*m.r;float pu=.8+.3*sin(T*2.1);al=mix(al,mix(me,ce,.35)*1.35*pu+.15,li*.92);al+=ce*exp(-d*d/(R0*R0)*.9)*m.r*.3*pu*(nl-2.);br=max(br,li*.95);}
   if(nl>3.5){float ra=pow(max(0.,sin(u.x*22.+fb(vec2(u.x*6.,u.y*3.-T*.5))*6.)),7.)*smoothstep(.0,.5,u.y)*(.5+.5*sin(T*1.3+u.y*6.));al+=(ce*.6+.25)*ra*m.r*.55;br=max(br,ra*m.r*.5);}}}""")
r("vec3(.72,.95,.89),d);k+=vec3(.8,1.,.95)*l*.75;","vec3(.5,.8,.78),d);k+=vec3(.75,1.,.95)*l*.5;")
n=t.count("x.manto,tx(");assert n==2,n
t=t.replace("x.manto,tx(","x.manto<0?x.manto:x.manto+.05+.2*(x.mnv||0),tx(")
r("else w*=.45*nz;ag=w;","else w*=.45*nz;w*=.8+.16*floor(fract(E.x)*5.);ag=w;")
open(F,'w').write(t)
