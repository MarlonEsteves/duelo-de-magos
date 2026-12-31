# o espectro luta: tem vida, pode segurar o ataque da rodada, cair e voltar mais forte
import re
R='/home/user/duelo/regras.js';F='/home/user/duelo/index.html'
t=open(R).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:160]);t=t.replace(a,b)
m=re.search(r'NEC:\[[^\]]*\]',t);t=t.replace(m[0],'EPVD:100,EPAT:20,EPMA:10,EPCH:.25,EPVO:.25')
r("mrc:0,est:0,","mrc:0,est:0,epv:100,epf:0,epm:0,epc:0,epq:[],")
r(" aplica(v,a,b,A,B,ca=0,cb=0,vb=v){","""// espectro do Necromante: epv vida, epf voltas, epm caiu de vez, epc segura o ataque desta rodada, epq sorte das voltas
 temEp(X){return X.cam==='necromante'&&!X.epm},forcaEp(X){return this.temEp(X)?this.masC(X,this.EPAT)+this.EPMA*X.epf:0},cobre(X){return !!X.epc&&this.temEp(X)},
 comecaEp(X,rnd=Math.random){if(!this.temEp(X))return X.epc=0;const c=rnd();X.epq=[rnd(),rnd(),rnd()];return X.epc=c<this.EPCH?1:0},
 // 0 aguentou, 1 caiu, 2 caiu e voltou mais forte
 feriEp(X,d){X.epv=Math.max(0,X.epv-d);if(X.epv)return 0;const s=X.epq.shift();if(s!=null&&s<this.EPVO){X.epf++;X.epv=this.EPVD;return 2}X.epm=1;X.epc=0;return 1},
 // com o espectro na frente, o mago não toma nada e os escudos dele ficam guardados
 aplica(...z){const P=[z[3],z[4]],K=['primo','refl','cour','pedra','queima','veneno','vf','mrc'],g=P.map(X=>{if(!this.cobre(X))return null;const s=K.map(k=>X[k]);X.primo=X.refl=X.pedra=false;X.cour=0;X.epA=1;X.epd=0;return s}),r=this.aplica0(...z);
  P.forEach((X,i)=>{if(!g[i])return;const q=i?'ele':'eu';K.forEach((k,j)=>X[k]=k==='pedra'?X[k]||g[i][j]:g[i][j]);if(r.g&&r.g!==q){r.veneno=false;if(r.efeito===1)delete r.efeito}r['epd_'+q]=X.epd;r['epz_'+q]=X.epd>0?this.feriEp(X,X.epd):0;r['epc_'+q]=1;delete X.epA;delete X.epd});return r},
 aplica0(v,a,b,A,B,ca=0,cb=0,vb=v){""")
r("tira(X,d){const v=X.vida-d;","tira(X,d){if(X.epA){X.epd+=Math.max(0,d);return false}const v=X.vida-d;")
r("if(r[k]>0){const w=this.marca(X)","if(r[k]>0&&!X.epA){const w=this.marca(X)")
r("this.marcaB(X,O,e<4&&r[k]>0,es&&e<4)","this.marcaB(X,O,e<4&&r[k]>0&&!O.epA,es&&e<4)");r("this.marcasB(X,O,e<4&&r[k]>0)","this.marcasB(X,O,e<4&&r[k]>0&&!O.epA)")
r("const n=this.pcl(X,this.NEC);r['nec_'+k]=n;d+=n","const n=this.forcaEp(X);if(n){r['nec_'+k]=n;d+=n}")
r("(X.cam==='necromante'&&X.pos===2?this.pcl(X,this.NEC):0)","(X.pos===2?this.forcaEp(X):0)")
r("r.leva=this.terra(X,r.leva);","r.leva=this.terra(X,r.leva);if(this.cobre(X)&&r.leva){r.epl=r.leva;r.leva=0;r.cou=0;return r}")
r("g=this.terra(X,g);if(X.primo","g=this.terra(X,g);if(this.cobre(X))return{leva:0,epl:g,bl,volta,cou:0};if(X.primo")
r("fimLeva(X){","fimLeva(X){X.epc=0;");r("fimRodada(X){","fimRodada(X){X.epc=0;")
assert 'this.NEC' not in t and 'M.NEC' not in t
open(R,'w').write(t)
t=open(F).read()
r("VERP=35","VERP=36")
r("const PARTE=[" if t.count("const PARTE=[") else " PARTE=[",("const PARTE=[" if t.count("const PARTE=[") else " PARTE=[")+"'epv','epf','epm','epc','epq',");r("PARTE.slice(0,37)","PARTE.slice(0,42)")
# textos
r("bate ${M.NEC[l]} no fim de cada rodada`","luta junto, com ${M.EPVD} de vida e ${M.EPAT} de ataque`")
r("O espectro fica ao lado dele e ataca junto: depois dos três dados, tira ${M.NEC[l]} do outro mago.","Ele tem ${M.EPVD} de vida e tira ${M.EPAT} do rival no fim de cada rodada. Em cada rodada, há ${pct(M.EPCH)} de chance de todo o ataque do rival ir no espectro. Se o espectro cair, há ${pct(M.EPVO)} de chance de voltar mais forte. Se o Necromante cair, ele cai junto.")
r("O golpe do espectro vai ${dN(M.NEC)}, conforme o level.","O espectro tem ${M.EPVD} de vida e tira ${M.EPAT} por rodada, em qualquer level. Cada vez que volta, vem com a vida cheia e +${M.EPMA} de ataque. Ele pode voltar mais de uma vez.")
r("Dá para jogar com calma.","Quando ele segura a rodada, os seus escudos ficam guardados.")
r("não alongue a partida. O espectro cobra a conta em toda rodada.","não alongue a partida. O espectro bate em toda rodada, e só para se cair.")
assert 'M.NEC' not in t
# cena
r("return X?.cam==='necromante'&&X.vida>0&&","return X?.cam==='necromante'&&X.vida>0&&(!X.epm||EPZ[q])&&")
r("const temE=q=>","""// EPA: o golpe deste dado vai no espectro. EPZ: ele já caiu, mas a cena ainda não mostrou. EPN: a vida que está na tela
const EPA={eu:0,ele:0},EPZ={eu:0,ele:0},EPN={eu:null,ele:null},baseE=q=>Math.min(1.2,(E?.[q]?.epf||0)*.4),centroE=q=>{const d=EPX[q];if(!d?.isConnected)return null;const a=app.getBoundingClientRect(),r=d.getBoundingClientRect(),u=(.5-EPR[0])/(EPR[2]-EPR[0]);return[r.left-a.left+r.width*(d.v<0?1-u:u),r.top-a.top+r.height*(.45-EPR[1])/(EPR[3]-EPR[1])]};
const barraE=()=>{for(const q of['eu','ele']){const c=$('ep'+q);if(!c)continue;const X=E[q],on=X.cam==='necromante'&&X.vida>0&&(!X.epm||EPZ[q]),v=EPN[q]??X.epv,h=on?`<i><u style="transform:scaleX(${v/M.EPVD})"></u></i><b>${v}</b>`:'';if(c.dataset.h!==h){c.dataset.h=h;c.innerHTML=h}const d=EPX[q];if(d){d.style.setProperty('--f',X.epf);if(d.ka<1.5)d.ka=baseE(q)}}};
// no começo da rodada: ele entra na frente ou não. No PVP a sorte é a mesma nos dois aparelhos
async function rolaEp(k,l=['eu','ele'],rapido){for(const q of l){const X=E[q];if(X.cam!=='necromante')continue;if(M.comecaEp(X,sorteP('ep'+k+(PV?PV.h===(q==='eu')?'h':'g':q)))){vidas();const d=EPX[q],p=centroE(q);if(d){d.style.setProperty('--fr',E.mon&&!E.mon.dr?'3%':'15%');d.classList.add('frente')}if(p){toca('v2');for(const z of[80,130])onda(p[0],p[1],'#b050ff',z)}msg(`<b style="color:#d77bff">O espectro vai segurar esta rodada</b>${q==='eu'?'Todo o ataque desta rodada vai nele, não em você.':'Todo o ataque desta rodada vai nele, não no Necromante.'}`);await T(rapido?700:1150)}}}
const recuaE=()=>{for(const q of['eu','ele']){EPA[q]=EPZ[q]=0;EPN[q]=null;EPX[q]?.classList.remove('frente')}};
// z: 1 caiu, 2 caiu e voltou
async function caiEp(q,z){if(!z){EPN[q]=null;barraE();return}const X=E[q],d=EPX[q],[x,y]=centroE(q)||ponto(q);EPN[q]=0;barraE();toca('morre');faisca(x,y,'#b050ff',44,9);for(const s of[70,120])onda(x,y,'#b050ff',s);msg(`<b style="color:#d77bff">${q==='eu'?'Seu espectro caiu':'O espectro dele caiu'}</b>${z===1?q==='eu'?'Agora os golpes voltam para você.':'Agora os golpes voltam para ele.':''}`);if(d&&!calmo)await d.animate([{opacity:.94},{opacity:0}],{duration:620,fill:'forwards'}).finished.catch(()=>{});await T(420);
 EPZ[q]=0;EPN[q]=null;if(z===1){if(d){d.remove();EPX[q]=null}vidas();return}
 d?.getAnimations().forEach(a=>a instanceof CSSAnimation||a.cancel());if(d&&!calmo)d.animate([{opacity:0},{opacity:.94}],{duration:700});vidas();toca('ganhou');for(const s of[90,150,210])onda(x,y,'#c77bff',s);faisca(x,y,'#d77bff',60,11);msg(`<b style="color:#d77bff">${q==='eu'?'Seu espectro voltou mais forte':'O espectro dele voltou mais forte'}</b>Agora ele tira ${M.forcaEp(X)} por rodada.`);await T(1300)}
// golpe de monstro ou de dragão no espectro
function levaEp(q,n,e){const[x,y]=centroE(q)||ponto(q),X=E[q];EPN[q]=Math.max(0,X.epv-n);const z=M.feriEp(X,n);EPZ[q]=+(z===1);toca('b'+(e<4?e:3));onda(x,y,COR[e],90);faisca(x,y,'#b050ff',16,6);numero(x,y-16,'−'+n,COR[e]);barraE();return z}
const temE=q=>""")
r("const ponto=i=>{","const ponto=i=>{if(EPA[i]){const p=centroE(i);if(p)return p}")
r("desce=(q,n)=>{","desce=(q,n)=>{if(EPA[q]){EPN[q]=Math.max(0,(EPN[q]??0)-n);barraE();return}")
r("async function fere(quem,d,e){","async function fere(quem,d,e){if(EPA[quem]){if(!(d>0))return;const[x,y]=ponto(quem);desce(quem,d);toca('b'+e);impacto(e,x,y,d);treme(d>=5);faisca(x,y,'#b050ff',18,6);numero(x,y-20,'−'+d,COR[e]);await T(340);return}")
r("d.ka=0}\nfunction arruma","d.ka=baseE(q)}\nfunction arruma")
r("confereE();requestAnimationFrame(marcasMt)","confereE();barraE();requestAnimationFrame(marcasMt)")
for q in('eu','ele'):r(f'<div class="mrb" id="mb{q}"></div>',f'<div class="mrb" id="mb{q}"></div><div class="epb" id="ep{q}"></div>')
r("const t=[m.mrc&&" if t.count("const t=[m.mrc&&") else "t=[m.mrc&&!E.mon?bolM(m.mrc):'',",("t=[m.mrc&&!E.mon?bolM(m.mrc):'',")+"m.cam==='necromante'&&!m.epm?`<span style=\"color:#d77bff\">espectro ${m.epv}</span>`:'',")
r("</style>",""".epb{display:none}.jogo.luta .epb:not(:empty){display:flex;align-items:center;gap:7px;padding-top:4px}.vida.ele .epb{flex-direction:row-reverse}.epb i{flex:0 1 96px;height:7px;border-radius:4px;background:#160820;border:1px solid #4a2170;overflow:hidden}.epb u{display:block;height:100%;background:linear-gradient(#d28bff,#8a35d6);transform-origin:left;transition:transform .3s}.vida.ele .epb u{transform-origin:right}.vida .epb b{font:700 20px/1 Teko,sans-serif;color:#e2b0ff;text-shadow:0 1px 3px #000}.jogo.luta .mrb:empty{display:none}
.espc{scale:calc(1 + .07*var(--f,0));transition:translate .45s ease-out}.espc.frente{translate:calc(var(--v,1)*var(--fr,15%)) 0;z-index:1}
</style>""")
r("function monta(){","function monta(){recuaE();")
# duelo
r("  for(let i=0;i<E.dados.length;i++){const v=E.dados[i]+E.bon,vb=","  if(!E.final&&!E.tut)await rolaEp('duelo');\n  for(let i=0;i<E.dados.length;i++){const v=E.dados[i]+E.bon,vb=")
r("foto();const r=M.aplica(v,a,b,E.eu,E.ele,ca,cb,vb);","foto();const ev0=[E.eu.epv,E.ele.epv],r=M.aplica(v,a,b,E.eu,E.ele,ca,cb,vb);['eu','ele'].forEach((q,k)=>{if(r['epc_'+q]){EPA[q]=1;EPN[q]=ev0[k];EPZ[q]=+(r['epz_'+q]===1)}});")
r("  if(r.g){const q=r.g,o=q==='eu'?'ele':'eu',e=q==='eu'?a:b;","  const eA={...EPA};EPA.eu=EPA.ele=0;if(r.g){const q=r.g,o=q==='eu'?'ele':'eu',e=q==='eu'?a:b;")
r("  for(const[q,o]of[['eu','ele'],['ele','eu']]){marcasT();","  Object.assign(EPA,eA);for(const[q,o]of[['eu','ele'],['ele','eu']]){marcasT();")
r("${o==='eu'?'Você perde':'Ele perde'} ${nc}.","${EPA[o]?'O outro espectro perde':o==='eu'?'Você perde':'Ele perde'} ${nc}.")
r("${o==='eu'?'Você perde':'Ele perde'} mais ${r.rep[q]}.","${EPA[o]?'O espectro perde':o==='eu'?'Você perde':'Ele perde'} mais ${r.rep[q]}.")
r("${nMr(r['mrs_'+o])}</b>−${md} de vida.","${nMr(r['mrs_'+o])}</b>−${md} de vida${EPA[o]?' do espectro':''}.")
r("  {E.dv=[VIS.eu.vida-E.eu.vida","  for(const q of['eu','ele'])if(EPA[q]){EPA[q]=0;await caiEp(q,r['epz_'+q])}if(E.eu.vida&&!M.cobre(E.eu))EPX.eu?.classList.remove('frente');if(E.ele.vida&&!M.cobre(E.ele))EPX.ele?.classList.remove('frente');\n  {E.dv=[VIS.eu.vida-E.eu.vida")
r("soma[0]+=x;soma[1]+=y;","soma[0]+=r.epc_ele?0:x;soma[1]+=r.epc_eu?0:y;")
r("[`${t==='ele'?'ele':'você'} −${x}","[`${r['epc_'+t]?'espectro':t==='ele'?'ele':'você'} −${x}")
r("app.querySelector('.conf')?.remove();{const vs=","app.querySelector('.conf')?.remove();recuaE();{const vs=")
# monstro
r("levas=[],LOG=[];","levas=[],LOG=[];E.epn={eu:0,ele:0};")
r("const ataca=async rapido=>{const mo=E.mon,X=E[mo.q];","const ataca=async rapido=>{const mo=E.mon,X=E[mo.q];await rolaEp('mon'+E.epn[mo.q]++,[mo.q],!!rapido);")
r("const g=M.fimLeva(X);if(g)","const g=M.fimLeva(X);recuaE();if(g)")
r("lv!=null&&`${q==='eu'?'você':'ele'} −${lv}","lv!=null&&`${r.epl?'espectro':q==='eu'?'você':'ele'} −${r.epl||lv}")
r("  await bote(mo,q,r.leva);if(r.desv||r.ape)","  if(r.epl){EPA[q]=1;await bote(mo,q,r.epl);EPA[q]=0;const z=levaEp(q,r.epl,el);nota(0);treme(1);if(!rapido)msg(`<b>O espectro segurou o golpe</b>Ele perdeu ${r.epl}. Você não perdeu nada.`);await T(rapido?380:850);await caiEp(q,z);if(z===1)EPX[q]?.classList.remove('frente');return false}\n  await bote(mo,q,r.leva);if(r.desv||r.ape)")
# dragão
r("if(!PV)z.k=M.estSo(B,mo,z.m,'mr1');let i=0;","if(!PV)z.k=M.estSo(B,mo,z.m,'mr1');await rolaEp('drag'+n);let i=0;")
r("await sopro(mo);const vv=[0,0],pp=[0,0];od.forEach(k=>{const X=P[k],r=M.sofre(X,f),q=QS[k],[x,y]=ponto(q),p=Math.min(r.leva,X.vida);","await sopro(mo);const vv=[0,0],pp=[0,0],ez=[0,0];od.forEach(k=>{const X=P[k],r=M.sofre(X,f),q=QS[k],[x,y]=ponto(q),p=Math.min(r.leva,X.vida);if(r.epl){ez[k]=levaEp(q,r.epl,9.5);E.lv=E.lv||[];E.lv[k]=[0,r];return}")
r("`sofreu ${p}`,","z.epl?`espectro −${z.epl}`:`sofreu ${p}`,")
r("for(const k of[0,1])if(vv[k])await segunda(QS[k]);","for(const k of[0,1]){if(E.lv[k]?.[1].epl)await caiEp(QS[k],ez[k]);if(!M.cobre(P[k]))EPX[QS[k]]?.classList.remove('frente')}for(const k of[0,1])if(vv[k])await segunda(QS[k]);")
r("P.forEach(X=>{X.salvo=X.primo=X.refl=false});if(mo.vida>0){const gs","P.forEach(X=>{X.salvo=X.primo=X.refl=false;X.epc=0});recuaE();if(mo.vida>0){const gs")
r("if(i===2&&X.cam==='necromante')avancaE(q,'mon');await voa(e,q,1,r.dano","if(i===2&&M.temEp(X))avancaE(q,'mon');await voa(e,q,1,r.dano");r("if(i===2&&X.cam==='necromante')avancaE(q,'mon');await voa(e,q,1,dn","if(i===2&&M.temEp(X))avancaE(q,'mon');await voa(e,q,1,dn")
open(F,'w').write(t)
