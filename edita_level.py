D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
def corta(t,a,b,novo):
    i=t.index(a);j=t.index(b,i);return t[:i]+novo+t[j:]
r=open(D+'regras.js').read()
r=s(r,"arma:null,pecas:0,","arma:null,pecas:0,xp:0,level:1,")
r=corta(r," // monstros entre"," // fim da rodada",''' // monstros nas rodadas 3, 5, 7 e 9. Uma rodada antes, cada mago escolhe o elemento e o nível do monstro que o outro vai enfrentar
 BICHOS:[{nome:'Lobo',nivel:1,dano:1,ouro:10,xp:1,v0:8,v1:2},{nome:'Orc',nivel:2,dano:3,ouro:18,xp:2,v0:14,v1:3},{nome:'Dragão',nivel:3,dano:5,ouro:28,xp:3,v0:20,v1:4}],
 temMonstro(rod){return rod>2&&rod%2===1},
 monstro(k,el,rod){const b=this.BICHOS[k],vida=b.v0+b.v1*rod;return{...b,el,vida,max:vida}},
 // sorte dos três golpes (1 a 6), igual para os dois; soma ao dano do monstro
 golpes(rnd=Math.random){return[0,1,2].map(()=>1+Math.floor(rnd()*6))},
 // um dado contra o monstro (m = elemento dele, f = força do golpe). Vencer dobra o dano e corta a ferida; perder corta o dano e dobra a ferida
 caca(v,e,m,X,f){const g=Math.max(1,f-X.def[m]),d=v+this.forca(X,e);return m===(e+1)%4?{dano:d*2,leva:Math.ceil(g/2)}:e===(m+1)%4?{dano:Math.floor(d/2),leva:g*2}:{dano:d,leva:g}},
 vale(v,e,X,mo){const r=this.caca(v,e,mo.el,X,mo.dano+3.5);return r.dano-(X.vida<15?1.2:.5)*r.leva},
 cacador(vals,X,mo,n,rnd=Math.random){return vals.map(v=>{const w=[0,1,2,3].map(e=>this.vale(v,e,X,mo)+(1-n)*rnd()*9);return w.indexOf(Math.max(...w))})},
 // derrotou: ouro e experiência inteiros. Não derrotou: até metade do ouro, conforme o dano, e nenhuma experiência
 premio(mo){return mo.vida<=0?{ouro:mo.ouro,xp:mo.xp}:{ouro:Math.floor(mo.ouro/2*(1-mo.vida/mo.max)),xp:0}},
 // experiência: a cada 2, um level (até 5). Cada level dá +10 de vida, já curada
 XPL:2,LEVELMAX:5,VIDAL:10,
 ganhaXp(X,x){X.xp+=x;let n=0;while(X.level<this.LEVELMAX&&X.xp>=this.XPL*X.level){X.level++;X.max+=this.VIDAL;X.vida+=this.VIDAL;n++}return n},
 // o computador escolhe o monstro do outro só pelo que já viu dele: quer que ele apanhe e não derrote
 solta(O,rod,n,rnd=Math.random){const V=this.visto(O);let mel=null,mv=1e9;for(let k=0;k<3;k++)for(let el=0;el<4;el++){const mo=this.monstro(k,el,rod);let b=null,bv=-1e9;for(let e=0;e<4;e++){const w=this.vale(3.5,e,V,mo);if(w>bv){bv=w;b=e}}const c=this.caca(3.5,b,el,V,mo.dano+3.5),d=c.dano*3+4,p=1/(1+Math.exp((mo.vida-d)/5)),x=p*(mo.ouro*.4+mo.xp*5)+(1-p)*mo.ouro*.2*Math.min(1,d/mo.vida)-c.leva*3*.8+(1-n)*rnd()*14+rnd()*.1;if(x<mv){mv=x;mel={k,el}}}return mel},
''')
t=open(D+'index.html').read()
t=corta(t,"/* monstros: uma rodada","async function rodada()",'''/* monstros: uma rodada antes, cada um escolhe o elemento e o nível do monstro que o outro vai enfrentar. Derrotar dá ouro e experiência */
let solta=null;
const nomeMon=mo=>`${mo.nome} de ${M.NOME[mo.el]}`,fraco=el=>`Forte contra ${M.NOME[(el+1)%4]}, fraco contra ${M.NOME[(el+3)%4]}.`;
const placa=mo=>{$('passos').innerHTML=`<li aria-current="step" style="grid-column:1/-1;background:${COR[mo.el]}">${nomeMon(mo)}, nível ${mo.nivel}<span class="vm"><i style="transform:scaleX(${Math.max(0,mo.vida)/mo.max})"></i><b>${Math.max(0,mo.vida)} de vida</b></span></li>`};
async function escolheMon(rod){const X=M.solta(E.eu,rod,riv().n),dele=M.monstro(X.k,X.el,rod);E.fase='carta';$('passos').innerHTML='<li aria-current="step" style="grid-column:1/-1">Monstros na próxima rodada</li>';let k=null,el=null;
 const tela=()=>{$('cols').className='';$('cols').innerHTML=`<div class="mons"><div class="niv">${M.BICHOS.map((b,i)=>`<button data-p="n${i}" aria-pressed="${k===i}" style="${el===null?'':`background:${COR[el]}`}"><svg viewBox="-50 -52 100 90" aria-hidden="true">${BIXO[b.nome]('#06181e','#1d3a40')}</svg><strong>${b.nome}</strong><small>nível ${b.nivel}</small></button>`).join('')}</div><div class="els">${[0,1,2,3].map(e=>`<button class="mag e${e}" data-p="e${e}" aria-pressed="${el===e}">${IC[e]}<span>${M.NOME[e]}</span></button>`).join('')}</div></div>`;
  const mo=k===null?null:M.monstro(k,el||0,rod);msg(`<b>Que monstro ele vai enfrentar?</b>${mo?`${mo.nome}: ${mo.vida} de vida, golpes de ${mo.dano+1} a ${mo.dano+6}. Se ele derrotar, ganha ${mo.ouro} de ouro e ${mo.xp} de experiência.`:el!==null?fraco(el):'Quanto mais forte, mais ele ganha se derrotar.'}`);go(k===null?'Escolha o nível':el===null?'Escolha o elemento':`Mandar ${nomeMon(mo)}`,k!==null&&el!==null)};tela();
 for(;;){const v=await escolhe();if(v==='go')break;if(v[0]==='n')k=+v[1];else el=+v[1];toca('toque');tela()}
 E.prox=[dele,M.monstro(k,el,rod)];toca('b'+X.el);$('cols').innerHTML=`<div class="vem"><svg viewBox="-54 -56 108 94" aria-hidden="true">${bicho(dele.nome,X.el)}</svg></div>`;placa(dele);msg(`<b>Ele mandou para você: ${nomeMon(dele)}</b>${fraco(X.el)} Prepare-se nesta rodada.`);go('Ir ao mercado',true);await escolhe()}
async function caca(){const par=E.prox||[M.monstro(0,0,E.rod),M.monstro(0,1,E.rod)],fs=M.golpes(),F=[0,0];E.sel=0;E.vez=-1;E.visto=-1;E.bon=0;E.dados=[0,0,0].map(()=>1+Math.floor(Math.random()*6));E.meu=[null,null,null];
 const cena=(q,mo)=>{const el=mo.el;E.mon=Object.assign(mo,{q});E.dele=[el,el,el];pinta();$('est').innerHTML='';placa(mo);const[x,y]=ponto('mon');toca('b'+el);parte(el,x,y,10,50);onda(x,y,COR[el],130);treme(1)};
 const golpe=async(i,rapido)=>{const mo=E.mon,{q,el}=mo,k=q==='eu'?0:1,X=E[q],e=E.meu[i],f=mo.dano+fs[i],r=M.caca(E.dados[i],e,el,X,f),ven=el===(e+1)%4,per=el===(e+3)%4;E.vez=i;colunas();botao();await T(rapido?120:260);
  await voa(e,q,1,r.dano/2,'mon');const[x,y]=ponto('mon'),g=$('mon');toca('b'+e);g.style.filter='brightness(4) saturate(0)';mo.vida-=r.dano;placa(mo);M.mostra(X,e,'atk');parte(e,x,y,9,34);onda(x,y,COR[e],90);numero(x,y-24,'−'+r.dano,COR[e]);treme(r.dano>14);await T(130);g.style.filter='';
  if(mo.vida<=0){parte(el,x,y,13,70);faisca(x,y,'#ffd663',50,11);toca('ganhou');g.style.cssText='transition:all .5s;transform:translateY(20px) scale(1.2,.1);opacity:0';msg(`<b>${q==='eu'?'Você derrotou':'Ele derrotou'} o ${nomeMon(mo)}</b>`);await T(rapido?700:1000);return true}
  if(!rapido)msg(`<b>${ven?`${M.NOME[e]} vence ${M.NOME[el]}: dano dobrado`:per?`${M.NOME[el]} vence ${M.NOME[e]}: metade do dano`:`${r.dano} de dano`}</b>Agora ele ataca.`);await T(rapido?200:560);
  g.style.transform='scale(1.2)';await T(120);g.style.transform='';await voa(el,'mon',1,r.leva/2,q);const p=Math.min(r.leva,X.vida-1),[A,B]=ponto(q);X.vida-=p;F[k]+=p;toca('b'+el);parte(el,A,B,8,30);onda(A,B,COR[el],80);numero(A,B-10,'−'+p,COR[el]);vidas();$('est').innerHTML='';treme(r.leva>8);
  if(!rapido)msg(`<b>Golpe de força ${f}: você perdeu ${p}</b>${ven?'Você cortou a ferida pela metade.':per?'Seu elemento perde para o dele: ferida dobrada.':''}`);await T(rapido?380:950);return false};
 E.fase='rola';const m1=par[0],m2=par[1];cena('eu',m1);colunas();botao();msg(`<b>Derrote e ganhe ${m1.ouro} de ouro e ${m1.xp} de experiência</b>Enquanto vive, ele ataca de volta com força de ${m1.dano+1} a ${m1.dano+6}.`);await joga();await new Promise(ok=>{solta=ok});
 E.fase='revela';for(let i=0;i<3;i++)if(await golpe(i))break;
 msg(`<b>${m1.vida>0?`O ${m1.nome} escapou com ${m1.vida} de vida`:'Você venceu o monstro'}</b>Agora é a vez dele contra o ${nomeMon(m2)}.`);await T(1500);
 E.meu=M.cacador(E.dados,E.ele,m2,riv().n);E.vez=-1;cena('ele',m2);colunas();botao();msg('<b>Vez dele</b>Este é o monstro que você mandou.');await T(700);for(let i=0;i<3;i++)if(await golpe(i,true))break;
 const pr=[M.premio(m1),M.premio(m2)];E.mon=null;E.prox=null;const up=[];['eu','ele'].forEach((q,i)=>{E[q].ouro+=pr[i].ouro;up[i]=M.ganhaXp(E[q],pr[i].xp)});pinta();vidas();['eu','ele'].forEach((q,i)=>{const[x,y]=ponto(q);faisca(x,y,'#ffd663',pr[i].xp?40:12,10);numero(x,y,`+${pr[i].ouro} ouro`,'#ffd663',1);if(up[i]){onda(x,y,'#7dffa8',130);faisca(x,y,'#7dffa8',50,11);setTimeout(()=>numero(x,y-34,`Level ${E[q].level}`,'#7dffa8'),350)}});toca(up[0]?'ganhou':'moeda');
 msg(`<b>${up[0]?`Você subiu para o level ${E.eu.level}: +${up[0]*M.VIDAL} de vida`:`Você ganhou ${pr[0].ouro} de ouro${pr[0].xp?` e ${pr[0].xp} de experiência`:''}`}</b>${up[0]?`Ganhou também ${pr[0].ouro} de ouro. `:''}Ele ganhou ${pr[1].ouro} de ouro${up[1]?` e subiu para o level ${E.ele.level}`:pr[1].xp?` e ${pr[1].xp} de experiência`:''}.`);go('Ir ao mercado',true);await escolhe()}
''')
t=s(t,"if(M.MONSTROS[E.rod])await caca(M.MONSTROS[E.rod]);","if(M.temMonstro(E.rod))await caca();")
t=s(t,"if(M.MONSTROS[E.rod+1])await escolheMon(M.MONSTROS[E.rod+1]);","if(M.temMonstro(E.rod+1))await escolheMon(E.rod+1);")
t=s(t,"<div class=\"ouro\">${m.ouro} ouro</div>","<div class=\"lin\"><div class=\"ouro\">${m.ouro} ouro</div><div class=\"ouro lv\">level ${m.level}${m.level<M.LEVELMAX?`<i style=\"--x:${(m.xp-M.XPL*(m.level-1))/M.XPL}\"></i>`:''}</div></div>")
t=corta(t,"<strong>Monstros.</strong>","</span></li>","<strong>Monstros.</strong> Nas rodadas 3, 5, 7 e 9. O adversário escolhe o que você enfrenta, e você, o dele. Derrotar dá ouro e experiência. Cada level dá +${M.VIDAL} de vida.")
t=corta(t,".mons .mag{",".vem{",".mons{display:grid;gap:8px}.niv{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.niv button{background:#8fa3a0;border-radius:12px;color:#06181e;display:grid;justify-items:center;padding:6px 4px 4px;font:700 22px/1 Teko,sans-serif}.niv svg{width:74px;height:62px}.niv small{font:600 14px/1.2 Barlow,sans-serif}.els{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.mons .mag{display:flex;align-items:center;justify-content:center;gap:4px;min-height:52px;padding:4px}.mons .mag svg{width:18px;height:18px}.mons .mag span{font-size:21px}.mons button[aria-pressed=true]{outline:4px solid #fff;outline-offset:-1px}.vm{position:relative;display:block;height:20px;border-radius:6px;background:#06181e;margin:2px 8px 4px;overflow:hidden}.vm i{position:absolute;inset:0;background:#e0364c;transform-origin:0 0;transition:transform .35s}.vm b{position:relative;font:700 17px/21px Teko,sans-serif;color:#fff}.lin{display:flex;gap:5px}.vida.ele .lin{flex-direction:row-reverse}.lv{position:relative;color:#7dffa8!important;overflow:hidden}.lv i{position:absolute;left:0;bottom:0;height:3px;width:100%;background:#7dffa8;transform:scaleX(var(--x));transform-origin:0 0}")
open(D+'regras.js','w').write(r);open(D+'index.html','w').write(t)
m=open(S+'mk.js').read()
m=corta(m,"const mo=M.MONSTROS[rod]","const pm=",'''if(M.temMonstro(rod)&&!process.argv[5]){const v=[d(),d(),d()],gs=M.golpes();[[A,1],[B,n]].forEach(([X,nn],q)=>{const mo=M.monstro(P[q].k,P[q].el,rod),p=q===0&&dado==='acaso'?v.map(()=>rn(4)):M.cacador(v,X,mo,nn);for(let i=0;i<3;i++){const r=M.caca(v[i],p[i],mo.el,X,mo.dano+gs[i]);mo.vida-=r.dano;if(mo.vida<=0)break;S.f=(S.f||0)+r.leva;X.vida=Math.max(1,X.vida-r.leva)}S.n=(S.n||0)+1;const K=S.K||(S.K=[[0,0],[0,0],[0,0]]);K[P[q].k][0]++;K[P[q].k][1]+=mo.vida<=0;const g=M.premio(mo);X.ouro+=g.ouro;M.ganhaXp(X,g.xp)})}''')
m=corta(m,"const pm=","if(rod>1){A.ouro","if(M.temMonstro(rod+1))P=[M.solta(A,rod+1,n),est==='solta'?{k:rn(3),el:rn(4)}:est==='forte'?{k:2,el:rn(4)}:M.solta(B,rod+1,1)];")
m=s(m,"if(!A.vida||!B.vida){S.R+=rod;","if(!A.vida||!B.vida){S.L=(S.L||0)+A.level;S.J=(S.J||0)+1;S.R+=rod;")
m=s(m,"(S.f/S.n/2).toFixed(1)","(S.f/S.n).toFixed(1),'derrotou',S.K.map(x=>x[0]+':'+Math.round(100*x[1]/x[0])+'%').join(' '),'level final',(S.L/S.J).toFixed(1)")
m=s(m,"['solta','bem'],","['solta','bem'],['forte','bem'],")
open(S+'mk.js','w').write(m)
q=open(S+'mm.js').read()
q=s(q,"await p.click(`[data-p=\"${Math.random()*4|0}\"]`)","await p.click(`[data-p=\"n${Math.random()*3|0}\"]`);await p.click(`[data-p=\"e${Math.random()*4|0}\"]`)")
q=s(q,"includes('nível')","includes('de vida')")
q=q.replace("await foto('monf');","await foto('monf');{const l=(await p.textContent('#ce')).match(/level (\\d)/)[1];ev['level '+l]=(ev['level '+l]||0)+1}")
open(S+'mm.js','w').write(q)
f=open(S+'f.js').read()
import re
f=re.sub(r"E\.prox=\[.*?\];`","E.prox=[M.monstro(${e%3},${e},${rod}),M.monstro(${(e+1)%3},${(e+1)%4},${rod})];`",f).replace("[390,700,6]","[390,700,5]")
open(S+'f.js','w').write(f);print('ok')
