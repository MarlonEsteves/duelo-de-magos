// node arr.js LxA pref : arrastar com o dedo de verdade (toque pelo CDP) e com o mouse
const[w,h]=process.argv[2].split('x').map(Number),pre=process.argv[3];(async()=>{const er=[];const{b,p}=await require('./baseI.js')(w,h,{f:16});p.on('pageerror',e=>er.push(e.message+(e.stack||'').split('\n')[1]));p.on('response',r=>r.status()>=400&&er.push(r.status()+r.url().slice(-40)));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t);p.setDefaultTimeout(4000);let n=0;const sh=async()=>p.screenshot({path:`cid_${pre}_${String(++n).padStart(2,0)}.png`});
await p.addInitScript(()=>{if(!sessionStorage.i2){sessionStorage.i2=1;localStorage.setItem('duelo-hist',JSON.stringify({f:16,nome:'Fantasma'}))}});await p.reload();await W(600);
await ev(`raca='mago';{const j=H.j=M.jornadaDe(H.f-LIC,FORTES());pegaJ();j.cam='guardiao';for(const[k,n]of[['chapeu0',3],['chapeu1',1],['colar1',7],['bota1',2],['roupaguardiao',1],['chapeuguardiao',1],['anelguardiao',1],['livrovampiro',1],['colarvampiro',1],['roupa1',1],['anel1',1],['livro1',1]])M.ganhaQ(j,k,n);j.eq.colar1=6;j.us={chapeu:'chapeu0'};j.caj={vampiro:3,cacador:2,critico:6};j.arma='vampiro';j.primos=4;j.pesc=5;j.pocoes=[30,30,60];j.bag.refl=2;j.moedas=230;salvaJ();vistoI={}}voltaBg='capa';abaG='bag';bolsaJ();0`);await W(500);await sh();
const c=await p.context().newCDPSession(p),cx=async s=>{const e=await p.$(s);await e.scrollIntoViewIfNeeded();const b=await e.boundingBox();return[b.x+b.width/2,b.y+b.height/2]},T=(t,x,y)=>c.send('Input.dispatchTouchEvent',{type:t,touchPoints:t==='touchEnd'?[]:[{x,y}]});
const est=()=>ev("JSON.stringify([H.j.us,H.j.arma,M.totB(H.j),H.j.lv])");
const arr=async(de,pa,foto)=>{const[x,y]=await cx(de),[X,Y]=typeof pa==='string'?await cx(pa):pa;await T('touchStart',x,y);for(let i=1;i<=12;i++){await T('touchMove',x+(X-x)*i/12,y+(Y-y)*i/12);await W(14);if(foto&&i===10)await sh()}await T('touchEnd');await W(450)};
await ev("app.querySelector('.rolo').scrollTop=0;0");
console.log('antes',await est());await arr('[data-iv="q:roupaguardiao"]','.vsq .heroi',1);console.log('vestiu roupa',await est());await arr('[data-iv="c:critico"]','.vsq .heroi',1);console.log('trocou cajado',await est());await sh();
await arr('.vsq [data-lq=chapeu]','.nvj');console.log('tirou chapéu',await est());
await arr('[data-iv="q:anel1"]','.nvj');console.log('soltou fora',await est());
// rolar de lado não pega a peça
{const[x,y]=await cx('.ban .ci');const s0=await ev("app.querySelector('.ban').scrollLeft");await T('touchStart',x+150,y);for(let i=1;i<=10;i++){await T('touchMove',x+150-i*16,y);await W(16)}await T('touchEnd');await W(500);console.log('rolou',s0,await ev("app.querySelector('.ban').scrollLeft"),!!(await p.$('.arrg')))}
await ev("app.querySelector('.ban').scrollLeft=0;0");await p.click('[data-iv="q:chapeu1"]');await W(200);await sh();await p.click('[data-a=iusa]');console.log('toque e usar',await est());
await p.click('[data-a=sets]');await W(500);await sh();await p.click('[data-vs="1"]');await W(400);await sh();console.log('vestir set',await est(),await ev("JSON.stringify(M.somaQ(H.j))"));await p.click('.xq');
await p.click('[data-iw=luta]');await W(200);const a=await est();await arr('.lev .ci','.ban');await sh();console.log('guardou',a,await est());await arr('.ban .ci','.lev');console.log('levou',await est());
{const[x,y]=await cx('.lev .ci');await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x,y+60,{steps:5});await p.mouse.move(...(await cx('.ban')),{steps:5});await p.mouse.up();await W(300);console.log('mouse',await est())}
await ev("abaG='dep';abaI='eq';bolsaJ();0");await W(300);await sh();await ev("fichaTeste=0;mapa(LIC+7);0");await W(700);await sh();
console.log(pre,n,'erros',er);await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,500));process.exit(1)})
