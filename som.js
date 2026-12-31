/* som: gravações de domínio público, misturadas ao vivo com eco de arena, lado da tela e variação de tom. Sem os arquivos, cai no som sintético */
const SONS=['c0','c1','c2','c3','v0','v1','v2','v3','b0','b1','b2','b3','m00','m01','m02','m10','m11','m12','m20','m21','m22','m30','m31','m32','raio','pena','asa','passo','garra','tornado','tremor','feixe','sopro','dado','moeda','carta','bom','ganhou','perdeu','escudo','morre','toque','firme','compra','engasta','abrir','forja'],BUF={};let mesa=null,fundoSom=null;
// volumes de quem joga: cenário e efeitos, de 0 a 100, guardados no aparelho
const NIV={fundo:50,efeito:80};try{const g=JSON.parse(localStorage.getItem('duelo-som'));for(const k in NIV)if(g?.[k]>=0&&g[k]<=100)NIV[k]=+g[k]}catch(e){}
const vFundo=()=>som?.8*(NIV.fundo/100)**2:0,vEfe=()=>(NIV.efeito/80)**2;
const VOL={toque:.9,firme:.95,compra:.9,engasta:.75,abrir:.85,forja:.8,dado:.5,moeda:.5,carta:.28,bom:.4,ganhou:.6,pena:.35,asa:.6,passo:.8,c0:.45,c1:.45,c2:.45,c3:.5};
function ligaSom(){if(mesa||!som)return;try{ac=ac||new (window.AudioContext||webkitAudioContext)();ac.resume?.();const c=ac.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=5;c.attack.value=.004;c.release.value=.2;c.connect(ac.destination);
 const n=ac.sampleRate*1.7|0,i=ac.createBuffer(2,n,ac.sampleRate);for(const k of[0,1]){const d=i.getChannelData(k);for(let j=0;j<n;j++)d[j]=(Math.random()*2-1)*Math.pow(1-j/n,3.2)}const eco=ac.createConvolver(),ge=ac.createGain();eco.buffer=i;ge.gain.value=.3;eco.connect(ge);ge.connect(c);mesa={c,eco};
 const pega=n=>fetch(`som/${n}.mp3`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>new Promise((s,f)=>ac.decodeAudioData(b,s,f))).then(b=>{BUF[n]=b});for(const n of SONS)pega(n).catch(()=>{});
 pega('ambiente').then(()=>{fundoSom=ac.createGain();fundoSom.gain.value=vFundo();const s=ac.createBufferSource();s.buffer=BUF.ambiente;s.loop=true;s.connect(fundoSom);fundoSom.connect(c);s.start()}).catch(()=>{})}catch(e){}}
addEventListener('pointerdown',ligaSom);addEventListener('keydown',ligaSom);
document.addEventListener('visibilitychange',()=>{if(ac&&mesa)document.hidden?ac.suspend?.():ac.resume?.()});
const tocaSint=toca,SINT={c0:'v0',c1:'v1',c2:'v2',c3:'v3',asa:'pena',garra:'b2',tornado:'v2',tremor:'b3',feixe:'raio',sopro:'v1',carta:'pena',escudo:'bom',morre:'perdeu',firme:'toque',compra:'moeda',engasta:'bom',abrir:'pena',forja:'moeda'};
// x = onde na tela (0 a 1); v = volume; r = tom
toca=function(n,x=.5,v=1,r=1){if(fundoSom)fundoSom.gain.value=vFundo();window.__som?.push([performance.now(),n,x,v*(VOL[n]??.85),r]);if(!som||!NIV.efeito||(n==='toque'&&performance.now()-botao0<90))return;if(!mesa||!BUF[n]){const k=/^m\d\d$/.test(n)?(/m00|m12|m20/.test(n)?'grito':'rugido'):SINT[n]||n;return tocaSint(k)}
 if(ac.state==='suspended')ac.resume();const s=ac.createBufferSource(),g=ac.createGain();s.buffer=BUF[n];s.playbackRate.value=r*(.95+Math.random()*.1);g.gain.value=v*(VOL[n]??.85)*vEfe();s.connect(g);let u=g;if(ac.createStereoPanner){u=ac.createStereoPanner();u.pan.value=(x-.5)*1.1;g.connect(u)}u.connect(mesa.c);if(!/toque|firme|compra|engasta|abrir|forja|dado|moeda|carta|bom/.test(n))u.connect(mesa.eco);s.start()};

// cada botão tem o seu som; o toque comum que vier logo depois do mesmo clique não repete
let botao0=-1e3;
function somBotao(b){const d=b.dataset,p=d.p,x=(b.getBoundingClientRect().left+b.offsetWidth/2)/innerWidth;let n='toque',r=1;
 if(d.bag||d.fecha||d.a==='som'||d.slot)n='abrir';else if(d.a)n='firme';
 else if(b.closest('.quatro,.reparte'))n='engasta';
 else if(p!==undefined&&/^\d|^l$/.test(p)&&b.closest('.carta,.loja'))n=b.getAttribute('aria-pressed')==='true'?'toque':'compra';
 else if(b.closest('.caj'))n='forja';
 else if(d.e!==undefined){toca('c'+d.e,x,.55)}else if(p==='f'||p==='n')r=.85;
 toca(n,x,1,r);botao0=performance.now()}
// ajustes de som: um controle para o cenário e outro para o resto
function abreSom(){let d=$('bolsa');if(!d){d=document.createElement('div');d.id='bolsa';app.append(d)}const L=(k,t,s)=>`<label class="vol"><span>${t}<small>${s}</small></span><input type="range" min="0" max="100" step="5" value="${NIV[k]}" data-v="${k}"></label>`;d.innerHTML=`<div role="dialog" aria-label="Som"><h2>Som</h2>${L('fundo','Cenário','vento e noite ao fundo')}${L('efeito','Efeitos','botões, magias e monstros')}<button class="go2" data-mudo="1">${som?'Silenciar tudo':'Ligar o som'}</button><button class="go2" data-fecha="1">Fechar</button></div>`;
 for(const i of d.querySelectorAll('input')){i.oninput=()=>{NIV[i.dataset.v]=+i.value;if(!som){som=true;pintaSom();d.querySelector('[data-mudo]').textContent='Silenciar tudo'}ligaSom();if(fundoSom)fundoSom.gain.value=vFundo();try{localStorage.setItem('duelo-som',JSON.stringify(NIV))}catch(e){}};i.onchange=()=>{if(i.dataset.v==='efeito')toca('compra')}}
 d.querySelector('[data-mudo]').onclick=()=>{som=!som;ligaSom();if(fundoSom)fundoSom.gain.value=vFundo();pintaSom();abreSom()}}
