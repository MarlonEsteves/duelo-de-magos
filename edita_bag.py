D='/home/user/duelo/';S='/tmp/claude-0/s/806285010649/scratchpad/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"primos:0,refl:false,","primos:0,refl:false,bag:{refl:0,escudo:0,olho:0},")
r=s(r,"else if(c.refl)X.refl=true;","else if(c.refl)X.bag.refl++;")
r=s(r,"else if(c.escudo)X.escudo=true;","else if(c.escudo)X.bag.escudo++;")
r=s(r,"else if(c.olho)X.ve=true;","else if(c.olho)X.bag.olho++;")
r=s(r,"primo:false,primos:this.tem(X)}}","primo:false,primos:this.tem(X),refl:false,escudo:false}}")
r=s(r,":c.escudo?Math.min(6,am*.21):c.refl?(X.refl?0:",":c.escudo?(X.bag.escudo?.3:Math.min(6,am*.21)):c.refl?(X.bag.refl?.3:")
r=s(r,":X.ve?0:Math.min(5,",":X.bag.olho?.3:Math.min(5,")
r=s(r,"!(O.refl&&rnd()<.4+n*.25)","!((O.refl||O.bag.refl)&&rnd()<.4+n*.25)")
r=s(r," // o computador ativa quando o que"," // bag: refletor, barreira e luneta ficam guardados até o mago usar, antes dos dados. O outro vê o que há na bag, não o que foi ativado\n podeUsar(X,k){return k==='primo'?X.primos>0&&!X.primo:X.bag[k]>0&&!X[k==='olho'?'ve':k]},\n usa(X,k){if(!this.podeUsar(X,k))return false;if(k==='primo')return this.ativa(X);X.bag[k]--;X[k==='olho'?'ve':k]=true;return true},\n usaSo(X,O,n,rnd=Math.random){const q=O.cargas.length,p=(q>1?.8:q?.45:.2)+(X.vida<30?.4:0);this.usa(X,'olho');if(X.primo)return;if(X.bag.refl&&rnd()<p*(.5+n/2))this.usa(X,'refl');else if(X.bag.escudo&&rnd()<p*(.5+n/2)+.1)this.usa(X,'escudo')},\n // o computador ativa quando o que")
r=s(r,"if(r[k]&&X.escudo)r[k]=Math.ceil(r[k]/2);","if(r[k]&&X.escudo){r[k]=Math.ceil(r[k]/2);r['bar_'+k]=true}")
open(D+'regras.js','w').write(r)

t=open(D+'index.html').read()
# cartas
t=s(t,"`guarde e cure ${c.cura} na luta`","`cura ${c.cura} de vida na luta`")
t=s(t,"'metade do dano nesta rodada'","'metade do dano por uma rodada'")
t=s(t,"`guarde e ative: bloqueia acima de ${M.PRIMO}`","`bloqueia golpes acima de ${M.PRIMO}`")
t=s(t,"'nesta rodada, devolve metade do golpe'","'devolve metade do golpe'")
t=s(t,"'vê uma magia dele nesta rodada'","'vê uma magia dele'")
# etiquetas: so o que esta ativo; o resto mora na bag
t=s(t,"m.escudo?'<span>barreira</span>':'',m.refl?'<span style=\"color:#7dffa8\">escudo refletor</span>':'',","q==='eu'&&m.escudo?'<span>barreira ativada</span>':'',q==='eu'&&m.refl?'<span style=\"color:#7dffa8\">refletor ativado</span>':'',")
i=t.index("M.tem(m)?`<span style=\"color:#ffd663\">");j=t.index("m.selo===null?'':q==='eu'",i)
t=t[:i]+"q==='eu'&&m.primo?'<span style=\"color:#ffd663\">primordial ativado</span>':'',"+t[j:]
i=t.index("m.pesc?`<span>escudo: ");j=t.index("m.arma?`<span style=",i)
t=t[:i]+t[j:]
t=s(t,"}).join('')}\nconst msg=","}).join('');for(const q of['eu','ele']){const n=itens(E[q]).reduce((a,x)=>a+x[3],0),b=$('bag-'+q);b.innerHTML=BAG+(n?`<i>${n}</i>`:'');b.setAttribute('aria-label',`${q==='eu'?'Sua bag':'Bag dele'}: ${n} ${n===1?'item':'itens'}`)}}\nconst msg=")
# bag + relogio
t=s(t,"let toque=null;const escolhe=()=>new Promise(ok=>{toque=ok}),","""let toque=null;
// relógio: TEMPO segundos por jogada. Se acabar, vale o que já foi escolhido; o que faltar é sorteado. Para com a tela do celular apagada
const TEMPO=60;let resta=TEMPO,conta=false;
const jogada=()=>{resta=TEMPO;relogio()},relogio=()=>{const c=$('rel');if(!c)return;c.hidden=!conta;c.textContent=Math.ceil(resta);c.className=resta<=10?'fim10':''},corre=on=>{conta=on;relogio()};
const escolhe=(com=true)=>new Promise(ok=>{toque=v=>{corre(false);ok(v)};corre(com);if(com&&resta<=0)esgota()});
function esgota(){$('bolsa')?.remove();if(E.fase==='escolhe'){corre(false);E.meu=E.meu.map(e=>e===null?Math.floor(Math.random()*4):e);E.sel=-1;colunas();botao();resta=TEMPO;app.querySelector('.go').click();return}
 const f=toque;if(!f)return;toque=null;const g=app.querySelector('.go');if(!g.disabled)return f('go');const s=E.eu.solto.findIndex(v=>v);if($('cols').querySelector('.quatro')&&s>=0)return f('atk'+s);const o=[...$('cols').querySelectorAll('[data-p]:not([disabled])')];f(o[$('cols').querySelector('.niv,.fuga')?0:Math.floor(Math.random()*o.length)].dataset.p)}
setInterval(()=>{if(!conta||document.hidden)return;resta--;relogio();if(resta<=10&&resta>0)toca('toque');if(resta<=0)esgota()},1000);
const """)
t=s(t,"async function escolhe(","async function escolhe(",0)
# handler
t=s(t," if(E.fase==='escolhe'&&(b.dataset.e!==undefined"," if(b.dataset.bag){abre(b.dataset.bag);return}if(b.dataset.slot){abre(b.dataset.slot.split(' ')[0],b.dataset.slot.split(' ')[1]);return}if(b.dataset.fecha){$('bolsa').remove();toca('toque');return}\n if(E.fase==='escolhe'&&(b.dataset.e!==undefined")
t=s(t,"async function joga(){if(!calmo)await animaDados();E.fase='escolhe';colunas();botao()}","async function joga(){if(!calmo)await animaDados();E.fase='escolhe';colunas();botao();jogada();corre(true)}")
t=s(t,"if(a==='go'&&E.fase==='escolhe'){","if(a==='go'&&E.fase==='escolhe'){corre(false);")
t=s(t,"const nomeCarta=","""// bag: cada item tem sempre o mesmo lugar. [chave, carta, usável antes dos dados, quantidade]
const BAG='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M8 6V5a4 4 0 0 1 8 0v1h1a4 4 0 0 1 4 4v10a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V10a4 4 0 0 1 4-4zm2 0h4V5a2 2 0 0 0-4 0zm-4 8v2h4v2h4v-2h4v-2z"/></svg>';
const itens=X=>[['primo',{primo:1},1,X===E.ele?M.tem(X):X.primos],['refl',{refl:1},1,X.bag.refl+(X===E.ele&&X.refl?1:0)],['escudo',{escudo:1},1,X.bag.escudo+(X===E.ele&&X.escudo?1:0)],['olho',{olho:1},1,X.bag.olho],['p1',{cura:M.CURA1},0,X.pocoes.filter(p=>p===M.CURA1).length],['p2',{cura:M.CURA2},0,X.pocoes.filter(p=>p===M.CURA2).length],['peca',{peca:1},0,X.pecas],['pesc',{pesc:1},0,X.pesc]];
const CURTO={primo:'Primordial',refl:'Refletor',escudo:'Barreira',olho:'Luneta',p1:'Poção '+M.CURA1,p2:'Poção '+M.CURA2,peca:'Cajado',pesc:'Escudo'};
const lugares=(X,k,at,trava)=>`<div class="lugares">${itens(X).map(([c,o,u,n])=>{const it=item(o),de=c==='peca'?'/'+M.PECAS:c==='pesc'?'/'+M.PESC:'';return `<button class="${n?it[0]:'vz'}" ${at(c)} aria-pressed="${k===c}" ${trava(c,n)?'disabled':''} aria-label="${CURTO[c]}: ${n}">${it[1]}<span>${CURTO[c]}</span>${n?`<i>${de?n+de:'×'+n}</i>`:''}</button>`}).join('')}</div>`;
const quando=(c,X)=>X===E.ele?{peca:`Com ${M.PECAS}, ele monta um cajado.`,pesc:`Com ${M.PESC}, ele monta um escudo.`,p1:'',p2:''}[c]??'Ele pode ativar sem você ver.':{peca:'',pesc:'',p1:'Beba durante a luta.',p2:'Beba durante a luta.'}[c]??'Use no passo Montar, antes dos dados.';
function abre(q,k){const X=E[q],eu=q==='eu';let d=$('bolsa');if(!d){d=document.createElement('div');d.id='bolsa';app.append(d)}const c=k&&itens(X).find(x=>x[0]===k);d.innerHTML=`<div role="dialog" aria-label="${eu?'Sua bag':'Bag dele'}"><h2>${BAG}${eu?'Sua bag':'Bag dele'}</h2>${lugares(X,k,x=>`data-slot="${q} ${x}"`,()=>false)}<p>${c?`<b>${item(c[1])[2]}${c[3]?'':': nenhum'}</b>${cap(item(c[1])[3])}. ${quando(k,X)}`:itens(X).some(x=>x[3])?'Toque em um item para ver o que faz.':'Ainda está vazia. O que for comprado fica guardado aqui.'}</p><button class="go2" data-fecha="1">Fechar</button></div>`;toca('toque')}
// usar itens da bag antes dos dados
async function usaBag(){const m=E.eu;while(itens(m).some(([c,,u])=>u&&M.podeUsar(m,c))){E.fase='monta';passo(1);pinta();vidas();let k=null;const c=E.ele.cargas.length;
  const tela=()=>{$('cols').className='';$('cols').innerHTML=lugares(m,k,x=>`data-p="${x}"`,x=>!['primo','refl','escudo','olho'].includes(x)||!M.podeUsar(m,x));msg(k?`<b>${item(itens(m).find(x=>x[0]===k)[1])[2]}</b>${cap(item(itens(m).find(x=>x[0]===k)[1])[3])}, só nesta rodada.`:`<b>Usar algo da bag?</b>${c?`Ele tem ${c} de ${M.MAXC} cargas`:'Ele está sem cargas'}. Pelo que você viu, o maior golpe dele tira ${Math.ceil(M.pior(6+M.bonus(E.rod),m,E.ele))}.`);go(k?`Usar ${CURTO[k].toLowerCase()}`:'Guardar e seguir',true)};tela();
  for(;;){const v=await escolhe();if(v==='go')break;k=k===v?null:v;toca('toque');tela()}
  if(!k)return;M.usa(m,k);vidas();const[x,y]=ponto('eu'),cor={primo:'#ffd663',refl:'#7dffa8',escudo:'#b8c7d9',olho:'#f2b8ff'}[k];toca('ganhou');onda(x,y,cor,120);faisca(x,y,cor,50,10);numero(Math.max(110,x),y-20,CURTO[k],cor,1);await T(700)}}
const nomeCarta=""")
i=t.index(" if(m.primos&&!m.primo){E.fase='monta'");j=t.index(" if(!m.solto.some(v=>v))return;E.fase='monta';",i)
t=t[:i]+" await usaBag();\n"+t[j:]
t=s(t,"M.ativaSo(B,A,riv().n);","M.ativaSo(B,A,riv().n);M.usaSo(B,A,riv().n);")
# inicio de cada jogada
t=s(t,"sel=[null,null];E.fase='carta';passo(0);","sel=[null,null];E.fase='carta';passo(0);jogada();")
t=s(t,"async function montar(){const m=E.eu;","async function montar(){const m=E.eu;jogada();")
t=s(t,"async function escolheMon(rod){","async function escolheMon(rod){jogada();")
t=s(t,"async function escolheNivel(el){","async function escolheNivel(el){jogada();")
t=s(t,"let k=null,el=null,pede=false;","let k=null,el=null,pede=false;jogada();")
# telas so de leitura e a decisao de fugir: sem relogio
for a in ["go('Ir ao mercado',true);await escolhe()"]: t=s(t,a,a[:-1]+"false)",3)
t=s(t,"go('Continuar',true);await escolhe()}return}","go('Continuar',true);await escolhe(false)}return}")
t=s(t,"'Qual elemento? Você só descobre na luta.':''}`);await escolhe()}","'Qual elemento? Você só descobre na luta.':''}`);await escolhe(false)}")
t=s(t,"go('Continuar ou fugir?',false);const v=await escolhe();","go('Continuar ou fugir?',false);const v=await escolhe(false);")
# barreira aparece quando age
i=t.index("  for(const[q,o,d,e]of[['eu','ele',r.volta.eu,a]")
t=t[:i]+"  for(const q of['eu','ele'])if(r['bar_'+q]){const[x,y]=ponto(q);msg(`<b>${q==='eu'?'Sua barreira cortou':'A barreira dele cortou'} o dano pela metade</b>`);toca('bom');onda(x,y,'#b8c7d9',100);numero(x,y-50,'barreira','#b8c7d9',1);await T(520)}\n"+t[i:]
# marcacao
t=s(t,"<div id=\"est\"></div></div><div class=\"mesa\">","<button class=\"bagb eu\" id=\"bag-eu\" data-bag=\"eu\"></button><button class=\"bagb ele\" id=\"bag-ele\" data-bag=\"ele\"></button><div id=\"est\"></div></div><div class=\"mesa\"><div id=\"rel\" role=\"timer\" hidden></div>")
t=s(t,"Ponha os cristais no ataque ou na defesa. Tudo acumula e sobe seu nível.","Cristais vão no ataque ou na defesa e acumulam. Itens ficam na bag até você usar.")
t=s(t,"<p>Zere a vida do outro mago. Cada rodada:</p>","<p>Zere a vida do outro mago. Você tem ${TEMPO} segundos por jogada.</p>")
t=s(t,"Escudo primordial: guarde e ative, bloqueia golpes acima de ${M.PRIMO}","Escudo primordial: bloqueia golpes acima de ${M.PRIMO}")
i=t.index("</style>")
t=t[:i]+""".bagb{position:absolute;top:112px;z-index:4;width:46px;height:46px;border:2px solid #b88a3a;border-radius:12px;background:#3a2414;color:#f0c27a;display:grid;place-items:center;padding:0;cursor:pointer;touch-action:manipulation}.bagb.eu{left:12px}.bagb.ele{right:12px}.bagb svg{width:28px;height:28px}.bagb i{position:absolute;top:-6px;right:-6px;min-width:22px;height:22px;border-radius:11px;background:#ffd663;color:#06181e;font:700 18px/24px Teko,sans-serif;padding:0 5px}.bagb.ele i{right:auto;left:-6px}
#rel{position:absolute;left:50%;top:-32px;transform:translateX(-50%);z-index:4;min-width:40px;text-align:center;background:#06181e;border:2px solid #b88a3a;border-radius:9px;color:var(--osso);font:700 23px/1 Teko,sans-serif;padding:4px 6px 0}#rel[hidden]{display:none}#rel.fim10{background:#e0364c;border-color:#fff;color:#fff}
.lugares{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}.lugares button{position:relative;min-height:70px;border:0;border-radius:11px;color:#06181e;display:grid;place-content:center;justify-items:center;gap:3px;padding:6px 1px 2px;cursor:pointer;touch-action:manipulation;font:700 18px/1 Teko,sans-serif;white-space:nowrap}.lugares svg{width:27px;height:27px}.lugares i{position:absolute;top:3px;right:4px;background:#06181e;color:#ffd663;border-radius:6px;font:700 15px/1 Teko,sans-serif;padding:3px 4px 1px}.lugares .vz{background:#0003;color:#a9c3bd;box-shadow:inset 0 0 0 2px #ffffff26}.lugares .vz svg{opacity:.45}.lugares button:disabled:not(.vz){opacity:.45}.lugares button:disabled{cursor:default}.lugares button[aria-pressed=true]{outline:4px solid #fff;outline-offset:-1px}
#bolsa{position:absolute;inset:0;z-index:7;background:#06181ed9;display:grid;align-content:center;padding:14px}#bolsa>div{background:#4a2d17;border:4px solid #b88a3a;border-radius:20px;padding:14px 12px 12px;display:grid;gap:12px}#bolsa h2{display:flex;justify-content:center;align-items:center;gap:8px;color:#ffd663}#bolsa h2 svg{width:28px;height:28px;margin-top:-5px}#bolsa p{margin:0;min-height:62px;text-align:center;display:grid;align-content:center}#bolsa p b{display:block;font:700 24px/1.05 Teko,sans-serif}.go2{min-height:50px;border:0;border-radius:12px;background:var(--osso);color:#06181e;font:700 25px/1 Teko,sans-serif;padding:4px 0 0;cursor:pointer}
"""+t[i:]
open(D+'index.html','w').write(t)
m=open(S+'mc.js').read()
m=s(m,"M.ativaSo(A,B,1);M.ativaSo(B,A,n);","M.ativaSo(A,B,1);M.ativaSo(B,A,n);if(est!=='sembag')M.usaSo(A,B,1);M.usaSo(B,A,n);")
open(S+'mc.js','w').write(m)
q=open(S+'mm.js').read()
q=s(q,"q('.fuga')?(q(","q('#cols .lugares')&&q('.go:not([disabled])')?'bag':q('.fuga')?(q(")
q=s(q,"  if(s==='niv'){","  if(s==='bag'){await foto('bag');const o=await p.$$eval('#cols .lugares button:not([disabled])',x=>x.map(y=>y.dataset.p));if(o.length&&Math.random()<.6){const c=o[Math.random()*o.length|0];await cl(`[data-p=${c}]`);await foto('bag2');ev['usou '+c]=(ev['usou '+c]||0)+1}else ev['guardou bag']=(ev['guardou bag']||0)+1;await cl('.go');await p.waitForTimeout(calmo?110:800);continue}\n  if(s==='niv'){")
q=s(q,"  if(s==='res'){","  if(s==='res'){if(Math.random()<.5){const w=Math.random()<.5?'eu':'ele';await cl('[data-bag='+w+']');const z=await p.$$('#bolsa .lugares button');if(z.length)await z[Math.random()*8|0].click();await foto('bolsa'+w,2);await cl('[data-fecha]');ev.abriu=(ev.abriu||0)+1}")
open(S+'mm.js','w').write(q)
