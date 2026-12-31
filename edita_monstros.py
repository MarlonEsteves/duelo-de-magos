D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
def corta(t,a,b,novo):
    i=t.index(a);j=t.index(b,i);return t[:i]+novo+t[j:]
r=open(D+'regras.js').read()
r=corta(r," // criaturas elementais"," premio(mo,",''' // monstros entre as batalhas: mesmo nível e mesmos dados para os dois. Uma rodada antes, cada mago escolhe o elemento do monstro que o outro vai enfrentar. ouro=[quem causa mais dano, o outro]
 MONSTROS:{3:{nome:'Lobo',nivel:1,dano:1,ouro:[15,8]},6:{nome:'Orc',nivel:2,dano:3,ouro:[25,12]},9:{nome:'Dragão',nivel:3,dano:5,ouro:[35,18]}},
 // força dos três golpes, igual para os dois
 golpes(mo,rnd=Math.random){return[0,1,2].map(()=>mo.dano+1+Math.floor(rnd()*6))},
 // um dado contra o monstro (m = elemento dele, f = força do golpe). Vencer dobra o dano e corta a ferida; perder corta o dano e dobra a ferida
 caca(v,e,m,X,f){const g=Math.max(1,f-X.def[m]),d=v+this.forca(X,e);return m===(e+1)%4?{dano:d*2,leva:Math.ceil(g/2)}:e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}:{dano:d,leva:g}},
 vale(v,e,m,X,mo){const r=this.caca(v,e,m,X,mo.dano+3.5);return r.dano-(X.vida<15?1.6:.7)*r.leva},
 cacador(vals,el,X,mo,n,rnd=Math.random){return vals.map(v=>{const w=[0,1,2,3].map(e=>this.vale(v,e,el,X,mo)+(1-n)*rnd()*9);return w.indexOf(Math.max(...w))})},
 // o computador escolhe o monstro do outro só pelo que já viu dele
 solta(O,mo,n,rnd=Math.random){const V=this.visto(O),w=[0,1,2,3].map(m=>Math.max(...[0,1,2,3].map(e=>this.vale(3.5,e,m,V,mo)))+(1-n)*rnd()*12+rnd()*.1);return w.indexOf(Math.min(...w))},
''')
t=open(D+'index.html').read()
t=corta(t,"const BIXO=[","const CEU=",'''const AURA=[
 c=>`<path d="M-44 34q4-14 16-10 8-12 20-4 12-10 22 0 10-10 20 2 10-2 12 12z" fill="#a9dcff"/><path d="M-40-12q-7 10 0 14 7-4 0-14zM36-34q-7 10 0 14 7-4 0-14zM-30-42q-5 8 0 11 5-3 0-11z" fill="${c}"/>`,
 c=>`<path d="M-44 34q-6-24 6-40 2 8 6 10 0-28 12-42 2 14 8 18 2-18 12-30 4 20 14 26 2-8 0-12 18 14 16 40 6-2 8-10 10 22 4 40z" fill="#c8431a"/><path d="M-34 34q-4-18 6-28 2 6 6 8 2-20 12-30 4 14 12 20 6-10 8-16 16 18 14 46z" fill="#ffc24d"/>`,
 c=>`<path d="M-44-20q20-16 44-8 20 6 40-8M-46 2q14 10 30 4M20-34q14-8 24 2M22 18q14 8 24-4M-34 30q34 10 70 0" stroke="${c}" stroke-width="5" stroke-linecap="round" fill="none"/>`,
 c=>`<path d="M-48 34l8-34 12 14 6-30 14 24 10-34 12 32 10-18 10 24 10-8 6 30z" fill="#5c3d15"/><path d="M4-26l10 32 10-18 10 24 10-8 6 30H4z" fill="#442c0e"/>`];
const BIXO={
 Lobo:(c,d)=>`<path d="M14 4q18-4 16-19 9 18-10 28z" fill="${d}"/><path d="M-20 6q6-12 24-10 16 0 16 14v22h-8V18H-6l-3 14h-8z" fill="${c}"/><path d="M4-4q16 0 16 14v22h-8V14z" fill="${d}"/><path d="M-36-3l13-7-2-15 10 8 10-7 2 19q-3 13-16 13-8-1-17-7z" fill="${c}"/><path d="M-8-17l3-7 2 19q-3 13-16 13 12-6 11-25z" fill="${d}"/><path d="M-36-3l7 0-1 5z" fill="#1c1c22"/><path d="M-22-7l8-2-3 5z" fill="#fff"/><path d="M-32 5l3 5 4-5 3 5 4-4" fill="#fff"/>`,
 Orc:(c,d)=>`<path d="M-17 14h13v19h-15zM4 14h13l2 19H4z" fill="${d}"/><path d="M-26-8q26-14 52 0l3 24q-29 12-58 0z" fill="${c}"/><path d="M6-14q14 2 20 6l3 24q-10 5-21 5z" fill="${d}"/><path d="M-25 12q25 12 51 0l-3 11h-45z" fill="#3a2414"/><path d="M-16-20q0-15 16-15t16 15q0 13-16 13t-16-13z" fill="${c}"/><path d="M4-35q12 2 12 15 0 11-12 13z" fill="${d}"/><path d="M-13-26l10 4-9 4zM12-26l-10 4 9 4z" fill="#fff"/><path d="M-9-13h18" stroke="#1c1410" stroke-width="3"/><path d="M-8-12l3-8 2 8zM3-12l3-8 2 8z" fill="#fff"/><path d="M-26 4l-14-28q-3-9 7-11t10 9l5 26z" fill="#6b3a1c"/><path d="M-43-26l-6-4 8-2zM-24-26l7-4-8-2z" fill="#e9eef0"/>`,
 'Dragão':(c,d)=>`<path d="M6-10q10-36 42-38-8 11-4 21-10-2-10 9-10-2-12 10z" fill="${d}"/><path d="M-4-12Q-6-46-36-48q6 10 2 19 10 0 10 13z" fill="${d}"/><path d="M-14 14h12v20h-14zM12 12h12l2 22H12z" fill="${d}"/><path d="M-18-4q18-16 38 0 14 14 26 4-4 24-30 20-22 6-32-4z" fill="${c}"/><path d="M-14 2q8-7 16-2l-2 20q-10 0-14-6z" fill="#fff" opacity=".45"/><path d="M-12 0q-4-14-2-20l12-2q4 12 4 22z" fill="${c}"/><path d="M-42-18q8-15 26-15 14 0 14 12-2 12-16 12l-22 1z" fill="${c}"/><path d="M-10-31l9-13 1 16zM-21-32l3-13 7 13z" fill="#f4eee0"/><path d="M-24-27l10 3-8 4z" fill="#fff"/><path d="M-40-10l3 6 4-6 3 6 5-5" fill="#fff"/>`};
const bicho=(b,e)=>`${AURA[e](COR[e])}<g>${BIXO[b]([COR[0],COR[1],COR[2],COR[3]][e],ESC[e])}</g>`;
''')
t=corta(t,'<g transform="translate(88 178)',"</svg>`}\n",'${!E.mon||E.mon.q==="eu"?`<g transform="translate(88 178) scale(.82)">${mago(E.eu,0,\'eu\')}</g>`:\'\'}${!E.mon||E.mon.q==="ele"?`<g transform="translate(312 178) scale(.82)">${mago(E.ele,E.luta+1,\'ele\')}</g>`:\'\'}${E.mon?(k=>`<g transform="translate(${E.mon.q===\'eu\'?285:115} ${222-34*k}) scale(${E.mon.q===\'eu\'?k:-k} ${k})"><ellipse cy="35" rx="40" ry="6" fill="#0008"/><g id="mon" class="lut">${bicho(E.mon.nome,E.mon.el)}<circle id="orbe-mon" cx="-14" cy="-6" r="1" fill="none"/></g></g>`)(1.25+E.mon.nivel*.2):\'\'}')
t=corta(t,"/* criatura elemental:","async function rodada()",'''/* monstros: uma rodada antes, cada um escolhe o elemento do monstro que o outro vai enfrentar. Dados, nível e força são iguais; quem causa mais dano ganha mais ouro */
let solta=null;
const nomeMon=(mo,e)=>`${mo.nome} de ${M.NOME[e]}`;
async function escolheMon(mo){const X=M.solta(E.eu,mo,riv().n);E.fase='carta';$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1">Próxima rodada: ${mo.nome}, nível ${mo.nivel}</li>`;let s=null;
 const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="magias mons">${[0,1,2,3].map(e=>`<button class="mag e${e}" data-p="${e}" aria-pressed="${s===e}"><svg viewBox="-50 -52 100 90" aria-hidden="true">${BIXO[mo.nome]('#06181e','#1d3a40')}</svg><span>${M.NOME[e]}<small>perde para ${M.NOME[(e+3)%4]}</small></span></button>`).join('')}</div>`;go(s===null?'Escolha um elemento':`Mandar ${nomeMon(mo,s)}`,s!==null)};tela();
 msg(`<b>Escolha o monstro que ele vai enfrentar</b>Bate mais forte em quem usa ${s===null?'o elemento que ele vence':''}. Ele também escolhe o seu.`.replace('Bate mais forte em quem usa o elemento que ele vence. ',''));
 for(;;){const v=await escolhe();if(v==='go')break;s=+v;toca('toque');tela();msg(`<b>${nomeMon(mo,s)}</b>Forte contra ${M.NOME[(s+1)%4]}, fraco contra ${M.NOME[(s+3)%4]}.`)}
 E.prox=[X,s];toca('b'+X);$('cols').innerHTML=`<div class="vem"><svg viewBox="-54 -56 108 94" aria-hidden="true">${bicho(mo.nome,X)}</svg></div>`;msg(`<b>Ele mandou para você: ${nomeMon(mo,X)}</b>Forte contra ${M.NOME[(X+1)%4]}, fraco contra ${M.NOME[(X+3)%4]}. Você tem esta rodada para se preparar.`);go('Ir ao mercado',true);await escolhe()}
async function caca(mo){const[m1,m2]=E.prox||[0,0],fs=M.golpes(mo),T2=[0,0],F=[0,0];E.sel=0;E.vez=-1;E.visto=-1;E.bon=0;E.dados=[0,0,0].map(()=>1+Math.floor(Math.random()*6));E.meu=[null,null,null];
 const cena=(q,el)=>{E.mon={...mo,q,el};E.dele=[el,el,el];pinta();$('est').innerHTML='';$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1;background:${COR[el]}">${nomeMon(mo,el)}, nível ${mo.nivel}</li>`;const[x,y]=ponto('mon');toca('b'+el);parte(el,x,y,10,50);onda(x,y,COR[el],130);treme(1)};
 const golpe=async(i,rapido)=>{const{q,el}=E.mon,k=q==='eu'?0:1,X=E[q],e=E.meu[i],f=fs[i],r=M.caca(E.dados[i],e,el,X,f),ven=el===(e+1)%4,per=el===(e+3)%4;E.vez=i;colunas();botao();await T(rapido?120:260);
  await voa(e,q,1,r.dano/2,'mon');const[x,y]=ponto('mon'),g=$('mon');toca('b'+e);g.style.filter='brightness(4) saturate(0)';T2[k]+=r.dano;M.mostra(X,e,'atk');parte(e,x,y,9,34);onda(x,y,COR[e],90);numero(x,y-24,'−'+r.dano,COR[e]);treme(r.dano>14);await T(130);g.style.filter='';
  if(!rapido)msg(`<b>${ven?`${M.NOME[e]} vence ${M.NOME[el]}: dano dobrado`:per?`${M.NOME[el]} vence ${M.NOME[e]}: metade do dano`:`${r.dano} de dano`}</b>Agora ele ataca.`);await T(rapido?200:560);
  g.style.transform='scale(1.2)';await T(120);g.style.transform='';await voa(el,'mon',1,r.leva/2,q);const p=Math.min(r.leva,X.vida-1),[A,B]=ponto(q);X.vida-=p;F[k]+=p;toca('b'+el);parte(el,A,B,8,30);onda(A,B,COR[el],80);numero(A,B-10,'−'+p,COR[el]);vidas();$('est').innerHTML='';treme(r.leva>8);
  msg(rapido?`<b>Ele: ${T2[1]} de dano</b>Você causou ${T2[0]}.`:`<b>Golpe de força ${f}: você perdeu ${p}</b>${ven?'Você cortou a ferida pela metade.':per?'Seu elemento perde para o dele: ferida dobrada.':''} Seu dano até agora: ${T2[0]}.`);await T(rapido?380:950)};
 E.fase='rola';cena('eu',m1);colunas();botao();msg(`<b>Quem causar mais dano ganha ${mo.ouro[0]} de ouro</b>Ele ataca de volta a cada magia, com força de ${mo.dano+1} a ${mo.dano+6}.`);await joga();await new Promise(ok=>{solta=ok});
 E.fase='revela';for(let i=0;i<3;i++)await golpe(i);
 msg(`<b>Você causou ${T2[0]} de dano</b>Agora é a vez dele contra o monstro que você mandou.`);await T(1500);
 E.meu=M.cacador(E.dados,m2,E.ele,mo,riv().n);E.vez=-1;cena('ele',m2);colunas();botao();await T(500);for(let i=0;i<3;i++)await golpe(i,true);
 const pr=M.premio(mo,...T2);E.eu.ouro+=pr[0];E.ele.ouro+=pr[1];E.mon=null;E.prox=null;pinta();vidas();const o=T2[0]===T2[1]?null:T2[0]>T2[1]?'eu':'ele';toca(o==='ele'?'moeda':'ganhou');for(const[q,g]of[['eu',pr[0]],['ele',pr[1]]]){const[x,y]=ponto(q);faisca(x,y,'#ffd663',q===o?50:16,10);numero(x,y,`+${g} ouro`,'#ffd663',1)}
 msg(`<b>Você causou ${T2[0]}, ele causou ${T2[1]}</b>Você ganhou ${pr[0]} de ouro e perdeu ${F[0]} de vida. Ele ganhou ${pr[1]} e perdeu ${F[1]}.`);go('Ir ao mercado',true);await escolhe()}
''')
t=s(t," msg(`<b>Escolha o monstro que ele vai enfrentar</b>Bate mais forte em quem usa ${s===null?'o elemento que ele vence':''}. Ele também escolhe o seu.`.replace('Bate mais forte em quem usa o elemento que ele vence. ',''));"," msg('<b>Escolha o monstro que ele vai enfrentar</b>Ele também está escolhendo o seu.');")
t=s(t,"vidas();await oferta();await montar()}rola()}","vidas();if(M.MONSTROS[E.rod+1])await escolheMon(M.MONSTROS[E.rod+1]);await oferta();await montar()}rola()}")
t=s(t,"||E.visto===i?selo","||E.visto===i||E.mon?selo")
t=s(t,"'Atacar a criatura'","'Atacar o monstro'")
t=corta(t,"<strong>Criaturas.</strong>","</span></li>","<strong>Monstros.</strong> Nas rodadas 3, 6 e 9 cada um enfrenta um. Antes, você escolhe o elemento do dele, e ele o do seu. Quem causa mais dano ganha mais ouro.")
t=s(t,"mais o das criaturas","mais o dos monstros")
t=s(t,".mag:disabled{",".mons .mag{grid-template-columns:52px 1fr}.mons .mag svg{width:52px;height:46px}.mons .mag[aria-pressed=true]{outline:4px solid #fff;outline-offset:-1px}.vem{display:grid;place-items:center;height:100%}.vem svg{width:min(210px,60%);max-height:200px}.mag:disabled{")
open(D+'regras.js','w').write(r);open(D+'index.html','w').write(t)
m=open(S+'mk.js').read()
m=s(m,"el=rn(4),gs=M.golpes(el,mo),T=[0,0]","gs=M.golpes(mo),el=P,T=[0,0]")
m=s(m,"M.cacador(v,el,A,mo,1)","M.cacador(v,el[0],A,mo,1)");m=s(m,"M.cacador(v,el,B,mo,n)","M.cacador(v,el[1],B,mo,n)")
m=s(m,"M.caca(v[i],e,gs[i].m,X,gs[i].f)","M.caca(v[i],e,el[k],X,gs[i])")
m=s(m,"if(rod>1){A.ouro","const pm=M.MONSTROS[rod+1];if(pm)P=[M.solta(A,pm,n),est==='solta'?rn(4):M.solta(B,pm,1)];if(rod>1){A.ouro")
m=s(m,"rod=0,fin=false","rod=0,P=[0,0],fin=false")
m=s(m,"['semarma','bem'],","['semarma','bem'],['solta','bem'],")
open(S+'mk.js','w').write(m)
q=open(S+'mm.js').read()
q=s(q,"includes('Criatura')","includes('nível')")
q=s(q,"q('.caj .mag')?'cajado'","q('.mons')?'mons':q('.vem')?'vem':q('.caj .mag')?'cajado'")
q=s(q,"  if(s==='cajado'){","  if(s==='mons'){ev.mandou=(ev.mandou||0)+1;await foto('mons');await p.click(`[data-p=\"${Math.random()*4|0}\"]`);await foto('mons2');await p.click('.go');await p.waitForSelector('.vem');await foto('vem');await p.click('.go');await p.waitForSelector('.mercado');continue}\n  if(s==='cajado'){")
q=q.replace("{timeout:12000});await foto('monf')","{timeout:24000});await foto('monf')")
open(S+'mm.js','w').write(q);print('ok')
