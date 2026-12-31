/* automático do modo história: joga tocando nos mesmos botões que a pessoa tocaria, do jeito que ela configurou */
const AUPAD={el:'a',atq:'melhor',gd:3,gq:1,gv:50,gl:'duelo',sn:2,so:'tudo',sac:60,ani:'a',elx:'a',pv:45,pr:1,sg:50,al:35,fg:0,pri:'carga',ref:'carga',sel:1,ord:['cris','poc','esc','veio'],off:[],np:2,res:0,onde:'ta',rec:1,niv:'a',mon:1,cj:'fase',ven:'prox',per:'cacar',lim:5,vel:1};
let AU=false,AUC={...AUPAD},AUA='luta',AUI=null,AUp=0,AUgo=0,AUbeb=0,AUK=null,AUpl=null,AUm=null,AUf=null,AUl=null,AUV={perd:0,volta:null};
try{const o=JSON.parse(localStorage.getItem('duelo-auto'));if(o)for(const k in AUPAD)if(typeof o[k]===typeof AUPAD[k]||k==='niv'||k==='el'||k==='ani')AUC[k]=o[k];if(!Array.isArray(AUC.ord)||AUC.ord.length!==4||AUPAD.ord.some(x=>!AUC.ord.includes(x)))AUC.ord=[...AUPAD.ord];if(!Array.isArray(AUC.off))AUC.off=[]}catch(e){}
const AVEL=()=>AU&&auPode()?AUC.vel:1,auPode=()=>!!E&&E.fs!=null&&!!E.eu?.jo&&!E.tut&&!E.inv&&!PV,auGuarda=()=>{try{localStorage.setItem('duelo-auto',JSON.stringify(AUC))}catch(e){}};
const pintaAu=()=>{const b=app.querySelector('.aub');if(!b)return;b.hidden=!auPode();b.classList.toggle('on',AU);b.textContent=AU?'Auto ligado':'Auto';b.setAttribute('aria-label',AU?'Desligar o automático':'Abrir o automático')};
function auLiga(on){AU=on;AUgo=AUbeb=0;AUK=AUpl=AUm=AUf=null;AUp=performance.now()+500;AUV={perd:0,volta:null};pintaAu();try{if(on&&!AUl)navigator.wakeLock?.request('screen').then(l=>{if(AU)AUl=l;else l.release()}).catch(()=>{});else if(!on){AUl?.release();AUl=null}}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(AU&&!document.hidden){AUl=null;try{navigator.wakeLock?.request('screen').then(l=>{AUl=l}).catch(()=>{})}catch(e){}}});
// painel: cada linha é [chave, título, opções] ou uma régua de porcentagem
const PCT=(k,t,z,f)=>({k,t,z,f}),OP=(k,t,l,d)=>({k,t,l,d}),SN=[[1,'Sim'],[0,'Não']];
const auAbas=()=>{const c=H.j?.cam;return{
 luta:['Luta',[OP('el','Meu elemento',[['a','Mais forte'],[0,'Água'],[1,'Fogo'],[2,'Ar'],[3,'Terra']],'O que ele compra e fortalece.'),
  OP('atq','Ataque no duelo',[['melhor','O melhor'],['meu','Sempre o meu'],['contra','Contra o dele']]),
  OP('gd','Acumular dados',[[0,'Nunca'],[1,'Só 1'],[2,'Até 2'],[3,'Até 3'],[4,'Até 4']],'Pula o ataque e guarda o dado baixo.'),
  ...(AUC.gd?[OP('gq','Quantos por rodada',[[1,'1'],[2,'2'],[3,'3']]),PCT('gv','Só acumula com vida acima de'),OP('gl','Onde acumula',[['duelo','Só no duelo'],['tudo','Em toda luta']])]:[]),
  OP('sn','Soltar quando tiver',[[1,'1 dado'],[2,'2 dados'],[3,'3 dados']]),
  OP('so','Onde solta',[['tudo','Em toda luta'],['duelo','No duelo'],['drag','No dragão']]),
  OP('niv','Criatura que enfrenta',[['a','A que vale mais'],[0,'Fraca'],[1,'Média'],[2,'Forte']]),
  ...(c==='feiticeiro'?[PCT('sac','Sacrificar com vida acima de','Nunca sacrifica',100)]:[]),...(c==='xama'?[OP('ani','Animal',[['a','Mais forte'],[1,'Lobo'],[3,'Urso'],[2,'Águia'],[0,'Anaconda']])]:[]),...(c==='alquimista'?[OP('elx','Poções especiais',[['a','Na hora certa'],['ja','Assim que ganhar']])]:[])]],
 vida:['Vida',[PCT('pv','Beber poção com vida abaixo de','Nunca bebe'),OP('pr','Guardar para o dragão',[[0,'Nada'],[1,'1 poção'],[2,'2'],[3,'3']]),PCT('sg','Sangue de dragão com vida abaixo de','Nunca bebe'),PCT('al','No dragão, curar o parceiro abaixo de','Nunca cura'),PCT('fg','Fugir de criatura com vida abaixo de','Nunca foge')]],
 def:['Defesa',[OP('pri','Escudo primordial',[['nunca','Nunca'],['carga','No perigo'],['sempre','Sempre']],'No perigo: quando ele tem carga ou a criatura bate forte.'),OP('ref','Revide',[['nunca','Nunca'],['carga','No perigo'],['sempre','Sempre']]),OP('sel','Selo do silêncio',SN)]],
 merc:['Mercado',[{ord:1,t:'O que compra primeiro',d:'As setas mudam a ordem. Toque no nome para ligar ou desligar.'},OP('np','Ter quantas poções',[[1,'1'],[2,'2'],[3,'3'],[4,'4'],[6,'6']]),OP('res','Guardar de ouro',[[0,'Nada'],[10,'10'],[20,'20'],[40,'40']]),OP('onde','Cristais vão para',[['ta','Ataque'],['tx','Metade'],['tm','Manto']]),OP('rec','Recarregar o cajado',SN),OP('mon','Montar e melhorar itens',SN),OP('cj','Cajado que usa',[['fase','Forte na fase'],['classe','Da classe'],['atual','O atual']])]],
 fase:['Fases',[OP('ven','Quando vencer',[['prox','Próxima fase'],['rep','Repetir a fase'],['parar','Parar']]),OP('per','Quando perder',[['cacar','Caçar e voltar'],['tentar','Tentar de novo'],['parar','Parar']]),...(AUC.per==='parar'?[]:[OP('lim','Parar depois de',[[3,'3 derrotas'],[5,'5'],[10,'10'],[0,'Não parar']])]),OP('vel','Velocidade',[[1,'Normal'],[2,'2×'],[3,'3×']])]]}};
const AUORD={cris:'Cristais',poc:'Poções',esc:'Escudos',veio:'Veio de ouro'};
function auPainel(i=null){AUI=i;let d=$('aut');const novo=!d;if(novo){d=document.createElement('div');d.id='aut';d.ct=conta;corre(false);app.append(d)}const S=auAbas(),L=S[AUA][1],rl=d.querySelector('.aul')?.scrollTop||0;
 const linha=o=>o.ord?`<div class="aur"><b>${o.t}</b><small>${o.d}</small><div class="auo">${AUC.ord.map((x,n)=>`<div class="${AUC.off.includes(x)?'des':''}"><button data-x="t${x}" aria-pressed="${!AUC.off.includes(x)}"><i>${n+1}</i>${AUORD[x]}<em>${AUC.off.includes(x)?'não compra':''}</em></button><button data-x="s${x}" aria-label="Subir ${AUORD[x]}" ${n?'':'disabled'}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 15l7-7 7 7"/></svg></button></div>`).join('')}</div></div>`
  :o.l?`<div class="aur"><b>${o.t}</b>${o.d?`<small>${o.d}</small>`:''}<div class="auc">${o.l.map(([v,n])=>`<button data-k="${o.k}" data-v="${v}" aria-pressed="${AUC[o.k]===v}">${n}</button>`).join('')}</div></div>`
  :`<label class="aur"><b>${o.t} <u>${auTx(o,AUC[o.k])}</u></b><input type="range" min="0" max="${o.f||90}" step="5" value="${AUC[o.k]}" data-r2="${o.k}"></label>`;
 d.innerHTML=`<div role="dialog" aria-label="Automático"><h2>Automático</h2><div class="aut" role="tablist">${Object.entries(S).map(([k,[n]])=>`<button role="tab" data-ab="${k}" aria-selected="${k===AUA}">${n}</button>`).join('')}</div><div class="aul">${L.map(linha).join('')}</div><div class="pebag"><button class="go2" data-x="fecha">Fechar</button><button class="go2 atv" data-x="liga">${i!=null?'Começar':'Ligar'}</button></div></div>`;d.querySelector('.aul').scrollTop=novo?0:rl;
 d.oninput=ev=>{const k=ev.target.dataset.r2;if(!k)return;AUC[k]=+ev.target.value;auGuarda();const o=L.find(x=>x.k===k);ev.target.closest('label').querySelector('u').textContent=auTx(o,AUC[k])};
 d.onclick=ev=>{ev.stopPropagation();const b=ev.target.closest('button');if(!b||b.disabled)return;toca('toque');const x=b.dataset.x;if(b.dataset.ab){AUA=b.dataset.ab;d.querySelector('.aul').scrollTop=0;auPainel(AUI);$('aut').querySelector('.aul').scrollTop=0;return}
  if(b.dataset.k){const o=L.find(z=>z.k===b.dataset.k);AUC[o.k]=o.l.find(z=>String(z[0])===b.dataset.v)[0]}else if(x==='fecha')return auFecha();else if(x==='liga'){const f=AUI;auFecha();auLiga(true);if(f!=null){auMelhora(f);fase(f)}return}
  else if(x?.[0]==='t'){const q=x.slice(1);AUC.off=AUC.off.includes(q)?AUC.off.filter(z=>z!==q):[...AUC.off,q]}else if(x?.[0]==='s'){const q=AUC.ord.indexOf(x.slice(1));[AUC.ord[q-1],AUC.ord[q]]=[AUC.ord[q],AUC.ord[q-1]]}auGuarda();auPainel(AUI)}}
const auTx=(o,v)=>o.k==='sac'?v>=100?o.z:v+'%':!v?o.z||'0%':v+'%',auFecha=()=>{const d=$('aut');if(!d)return;d.remove();if(d.ct)corre(true)};
// antes de cada fase: melhora o que já dá e escolhe o cajado
function auMelhora(i){const j=pegaJ();if(AUC.mon){for(let n=0;n<60;n++){const k=M.CAJADOS.find(k=>M.podeJ(j,k));if(!k||!M.forjaJ(j,k))break}for(let n=0;n<60;n++){const k=Object.keys(DEFJ).find(k=>M.podeE(j,k)&&(k==='escudo'||!M.custoE(j,k)||M.temE(j,k)>M.custoE(j,k)+1));if(!k||!M.melhoraE(j,k))break}}
 const mx=Math.max(0,...Object.values(j.caj)),k=auCaj(j,i);if(k&&AUC.cj!=='atual'&&k!==j.arma&&j.caj[k]*2>=mx)M.usaJ(j,k);j.t=Date.now();guardaH()}
const auCaj=(j,i)=>{const k=AUC.cj==='fase'?fortF(FASES[i]):AUC.cj==='classe'?M.CAJCL[j.cam]:j.arma;return k&&j.caj[k]?k:j.arma},auEl=X=>{if(AUC.el!=='a')return AUC.el;if(X.pel)return X.esp;const f=forte(X);if(f>=0)return f;const s=[0,1,2,3].map(e=>X.def[e]+X.solto[e]),m=Math.max(...s);return m>0?s.indexOf(m):-1};
const auPc=X=>100*X.vida/X.max,auVem=()=>!E.curto&&!E.solo&&E.rod<=M.RDRAG&&!E.mon?.dr&&usaGL();
const auClica=b=>{if(!b||b.disabled||b.getAttribute('aria-disabled')==='true')return false;b.click();return true};
function auMags(X,B,mo,v){if(X.pel)return v.map(()=>X.esp);if(mo)return M.cacador(v,X,mo,1);const me=auEl(X),p=aposta()?.e;if(AUC.atq==='meu'&&me>=0)return v.map(()=>me);if(AUC.atq==='contra'&&p!=null)return v.map(()=>(p+3)%4);return M.pensa(v.map(x=>x+E.bon),X,M.visto(B),1,E.hd)}
function auLuta(){const X=E.eu,B=E.ele,mo=E.mon,dr=!!mo?.dr,ex=k=>app.querySelector(`.extra [data-c="${k}"]`);if(AUK!==E.dd){AUK=E.dd;AUpl=null}
 if(!E.final){if(AUC.sg&&X.sang>0&&auPc(X)<AUC.sg&&podeP(X,'sang')){AUbeb=1;const e=auEl(X);return bebeP('sg'+(e<0?0:e))}
  if(AUC.pv&&auPc(X)<AUC.pv&&X.pocoes.length>(auVem()?AUC.pr:0)&&podeP(X,'p1')){AUbeb=1;return bebeP(M.qual(X)===M.CURA1?'p1':'p2')}
  if(M.alq(X)&&!mo&&!AUpl){if(AUC.elx==='ja'){const k=M.ELX.find(k=>X.elx[k]&&M.podeElx(X,k)&&!(k==='es'&&X.esm));if(k){AUbeb=1;return bebeP(k==='es'?'es'+Math.max(0,forte(M.visto(B))):k)}}else{const a=[X.bst,X.nfo,X.nca,X.esm].join();M.bebeElxSo(X,M.visto(B));if(a!==[X.bst,X.nfo,X.nca,X.esm].join()){['mu','fo','ca','es'].forEach((k,i)=>{if(+(a.split(',')[i]||0)!==+([X.bst,X.nfo,X.nca,X.esm][i]||0)&&k!=='mu')viuE('eu',k)});if(X.bst===M.XMR)virouM('eu');vidas();colunas();botao();AUpl=0}}}
  if(dr&&AUC.al&&auPc(B)<AUC.al&&auClica(ex('ali')))return}
 if(!AUpl){const v=[...E.dados],m0=auMags(X,B,mo,v),m=[...m0],nc=X.cargas.length,lug=AUC.so==='tudo'||(AUC.so==='duelo'?!mo:dr||!auVem()),s=!E.final&&nc>=AUC.sn&&lug;
  if(!E.final&&AUC.gd&&auPc(X)>AUC.gv&&(AUC.gl==='tudo'||!mo))v.map((x,i)=>[x,i]).filter(a=>a[0]<=AUC.gd).sort((a,b)=>a[0]-b[0]).slice(0,Math.min(AUC.gq,M.MAXC-nc,s?2:3)).forEach(a=>m[a[1]]=4);
  if(podeM()&&(!mo||dr)){let k=-1;v.forEach((x,i)=>{if(m[i]<4&&(k<0||x>v[k]))k=i});if(k>=0&&k<2){trocaD(k,2);[m[k],m[2]]=[m[2],m[k]];[m0[k],m0[2]]=[m0[2],m0[k]]}}AUpl={m,m0,s,sac:!mo&&!E.final&&X.cam==='feiticeiro'&&AUC.sac<100&&auPc(X)>AUC.sac};return}
 const i=E.meu.indexOf(null);if(i>=0){if(E.sel!==i)E.sel=i;const mg=e=>app.querySelector(`.golpes [data-e="${e}"]`);if(AUpl.m[i]===4&&auClica(ex('4')))return;return auClica(mg(AUpl.m0[i]))||auClica(app.querySelector('.golpes [data-e]:not([disabled])'))}
 if(AUpl.s){AUpl.s=0;if(E.solta<0&&auClica(ex('solta')))return}if(AUpl.sac){AUpl.sac=0;if(E.sac<0&&auClica(ex('sac')))return}auClica(app.querySelector('.pe .go'))}
function auMerc(c,g){const X=E.eu,j=X.jo;if(!AUm||AUm.r!==E.rod+'/'+E.fs)AUm={r:E.rod+'/'+E.fs,f:new Set()};const l=[...c.querySelectorAll('.merc .cb,.elv button')].filter(b=>!b.disabled&&b.getAttribute('aria-disabled')!=='true'&&!b.closest('.ja')).map(b=>({b,p:b.dataset.p,t:(b.getAttribute('style')||b.innerHTML).match(/arte\/i_(\w+)\.webp/)?.[1],v:parseInt(b.closest('.ct')?.querySelector('.pc')?.textContent)||0}));
 const vai=x=>{AUm.f.add(x.p);x.b.click();return true},ok=x=>!AUm.f.has(x.p)&&x.v<=X.ouro-AUC.res;for(const x of l)if(x.b.closest('.elv')&&!AUm.f.has(x.p))return vai(x);
 if(AUC.rec&&!AUm.f.has('ro')&&(M.vazioC(X)||M.cargaC(X)<10)){const b=c.querySelector('[data-p="ro"]');AUm.f.add('ro');if(b&&X.ouro-AUC.res>=M.CJO&&auClica(b))return}
 const me=auEl(X),Q={cris:()=>{const z=l.filter(x=>/^e\d$/.test(x.t)&&ok(x)&&(me<0||x.t==='e'+me));return z.sort((a,b)=>b.v-a.v)[0]},poc:()=>X.pocoes.length<AUC.np?l.filter(x=>/^p[12]$/.test(x.t)&&ok(x)).sort((a,b)=>b.v-a.v)[0]:0,esc:()=>l.find(x=>ok(x)&&(x.t==='escudo'||x.t==='primo'&&AUC.pri!=='nunca'&&X.primos<2||x.t==='refl'&&AUC.ref!=='nunca'&&X.bag.refl<2||x.t==='selo'&&AUC.sel&&X.pesc<M.PESC*2)),veio:()=>E.rod<8&&l.find(x=>x.t==='mina'&&ok(x))};
 for(const k of AUC.ord)if(!AUC.off.includes(k)){const x=Q[k]();if(x)return vai(x)}auClica(g)}
function auTela(){const c=$('cols'),g=app.querySelector('.pe .go'),X=E.eu,B=E.ele,j=X.jo,q=s=>c.querySelector(s),pega=p=>{const b=q(`[data-p="${p}"]`);if(!b||b.disabled)return auClica(g);if(b.getAttribute('aria-pressed')==='true'&&!g.disabled)return auClica(g);AUgo=1;return auClica(b)};
 if(AUgo){AUgo=0;if(auClica(g))return}
 if(q('.fuga [data-p="f"]'))return auClica(q(`[data-p="${AUC.fg&&auPc(X)<AUC.fg?'f':'s'}"]`));if(q('.fuga [data-p="n"]'))return auClica(q('[data-p="n"]'));
 if(q('.merc'))return auMerc(c,g);
 if(q('.niv')){const e=E.prox?.[0]??0;return pega(AUC.niv==='a'?M.nivel(X,e,E.rod,1):AUC.niv)}
 if(q('.quatro')){if(X.esca>0&&q('.esc4')){const et=q('.et');if(X.esca>1&&et?.getAttribute('aria-pressed')==='false')return auClica(et);return auClica(q(`[data-p="es${Math.max(0,auEl(X))}"]`))}if(q('.reparte'))return auClica(q(`[data-p="${AUC.onde}"]`))||auClica(q('[data-p="ta"]'));return auClica(g)}
 if(q('.sup .qel')&&AUC.sg&&auPc(X)<AUC.sg)return auClica(q(`[data-p="sg${Math.max(0,auEl(X))}"]`));
 if(q('.esps'))return AUC.ani==='a'?auClica(g):pega(AUC.ani);
 if(q('.magias.cam')){auLiga(false);return}
 if(q('.magias.caj')&&!q('.escs')){const a=auCaj(j,E.fs);if(g.disabled)return pega(q(`[data-p="${a||M.CAJCL[X.cam]}"]:not([disabled])`)?a||M.CAJCL[X.cam]:q('[data-p]:not([disabled])')?.dataset.p);if(!AUC.mon)return auClica(g);const l=M.CAJADOS.filter(k=>M.podeJ(j,k)).sort((x,y)=>(y===a)-(x===a)||(y===j.arma)-(x===j.arma)||(j.caj[y]||0)-(j.caj[x]||0));return l.length?pega(l[0]):auClica(g)}
 if(q('.escs')){const e=aposta()?.e??forte(M.visto(B));return AUC.sel&&e>=0&&q(`[data-p="s${e}"]`)?pega('s'+e):auClica(g)}
 if(q('.magias.mons')&&g.disabled)return pega(M.solta(B,E.rod+1,1));
 if(q('.lugares')){const f=E.solo?E.rod%2===0&&E.fera&&E.fera.dano+6>M.limP(X):B.cargas.length>0,quer=(k,v)=>M.podeUsar(X,k)&&(v==='sempre'&&(!E.solo||E.rod%2===0)||v==='carga'&&f);if(!X.refl&&quer('primo',AUC.pri))return pega('primo');if(!X.primo&&quer('refl',AUC.ref))return pega('refl');return auClica(g)}
 if(!auClica(g)){const b=q('[data-p]:not([disabled]):not([aria-disabled="true"])');AUgo=1;auClica(b)}}
// a fase acabou: segue, repete, caça ou para
function auFim(d){if(AUf!==d){AUf=d;AUp=performance.now()+2600/AUC.vel;return}const i=E.fs,g=!d.querySelector('[data-fase]'),caca=FASES[i].t==='caca',para=t=>{auLiga(false);const b=d.querySelector('.go');if(t&&b){const p=document.createElement('p');p.textContent=t;b.before(p)}},vai=n=>{AUf=null;auMelhora(n);fase(n)};
 if(M.podeCamJ(H.j)&&!adiouC){para();return mapa()}const v=AUV.volta;if(!g){AUV.perd++;if(AUC.per==='parar')return para('O automático parou.');if(AUC.lim&&AUV.perd>=AUC.lim)return para(`O automático parou depois de ${AUV.perd} derrotas seguidas.`)}
 if(v!=null){AUV.volta=null;return vai(v)}
 if(g){AUV.perd=0;if(AUC.ven==='parar')return para('O automático parou.');if(AUC.ven==='rep')return vai(i);return i+1<FASES.length&&i+1<=H.f?vai(i+1):para('O automático chegou ao fim da história.')}
 if(AUC.per==='cacar'&&!caca){let n=i-1;while(n>=0&&FASES[n].t!=='caca')n--;if(n>=LIC){AUV.volta=i;return vai(n)}}vai(i)}
setInterval(()=>{if(!AU||performance.now()<AUp||document.hidden)return;if(!auPode()){if(app.querySelector('.mapa,.capa'))auLiga(false);return}if($('sai')||$('aut')||trava||segura)return;const bo=$('bolsa');if(bo){if(AUbeb){AUbeb=0;bo.remove()}return}
 const d=app.querySelector('.fim');AUp=performance.now()+420/AUC.vel;if(d)return auFim(d);if(E.fase==='escolhe')return auLuta();AUbeb=0;if(toque)auTela()},60);
app.addEventListener('click',ev=>{const b=ev.target.closest('[data-au]');if(!b)return;ev.stopImmediatePropagation();toca('toque');if(b.dataset.au==='bt'){if(AU)auLiga(false);else auPainel()}else auPainel(+b.dataset.au)},true);
