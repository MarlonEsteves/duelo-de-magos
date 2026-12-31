// node mdt.js LxA real|local : mundo simulado
const [w,h]=process.argv[2].split('x').map(Number),real=process.argv[3]==='real';(async()=>{const er=[];const{chromium}=require('playwright');const base=require('./baseS.js');const{b,p}=await base(w,h);p.on('pageerror',e=>er.push(e.message));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t);let n=0;const sh=()=>p.screenshot({path:`md_${process.argv[3]}_${w}_${++n}.png`});
await p.addInitScript(r=>{if(!sessionStorage.i2){sessionStorage.i2=1;localStorage.removeItem('duelo-mundo');localStorage.setItem('duelo-hist',JSON.stringify({f:16,nome:'Fantasma'}))}
 if(r){const D=window.BD=JSON.parse(localStorage.bd||'{}'),g=()=>{localStorage.bd=JSON.stringify(D)},S=(p)=>({id:p.split('/').pop(),exists:p in D,data:()=>D[p],metadata:{}}),db={doc:p=>({get:async()=>S(p),set:async v=>{D[p]=JSON.parse(JSON.stringify(v));g()},delete:async()=>{delete D[p];g()},acquire:async()=>({acquired:true})}),collection:c=>{const o={orderBy:()=>o,limit:()=>o,get:async()=>({docs:Object.keys(D).filter(k=>k.startsWith(c+'/')).map(S)})};return o}};window.claude={use:async n=>n==='db'?db:n==='user'?{id:async()=>'u_eu12345678'}:null}}},real);
await p.goto('http://d/');await W(700);
await ev("voltaR='mapa';ranking()");await W(900);await sh();console.log('rank',await p.$$eval('.lista li',l=>l.map(x=>x.textContent)));
// vender: primeira venda
await ev("(()=>{H.j.ped.critico=9;H.j.cr.v=6;H.j.moedas=300;H.j.gd=[{c:'drag',el:0,f:0,v:3,a:2,d:0}];H.j.primos=3;H.j.bag.refl=3;salvaJ();lojaJ()})()");await W(800);await sh();
console.log('ofertas',await ev('JSON.stringify(OFER.map(x=>[x.nome,x.k,x.q,x.p]))'));
const m0=await ev('H.j.moedas'),of=await ev('JSON.stringify(OFER[0])');await p.click('[data-cp="0"]');await W(700);console.log('comprei',of,m0,'->',await ev('H.j.moedas'),await p.textContent('.avl'),'saiu',await ev(`!OFER.some(x=>x.i===${JSON.stringify(JSON.parse(of).i)})`));
await p.click('[data-lj=venda]');await p.click('[data-vk=critico]');await sh();await p.click('[data-a=anuncia]');await W(300);console.log('minha loja',await ev('JSON.stringify(H.j.loja)'));await ev('recolhe()');await W(600);console.log('vendeu',await ev('H.j.moedas'),await ev('H.j.loja.length'),await p.textContent('.avl'));await sh();
// visita e invasão
await ev('ranking()');await W(800);await p.click('.lista li:has(.simt):last-child');await W(700);await sh();await p.click('.irr');await W(500);await sh();const mm=await ev('H.j.moedas'),g=await ev('VIZ.g');await p.click('[data-a=invade]');await p.waitForFunction("EV('!!E&&!!E.inv&&!!E.fera&&!!toque')",null,{timeout:20000});await W(500);await sh();await ev('fimInv(true)');await W(1500);await sh();console.log('invadi',mm,g,await ev('H.j.moedas'),await ev("JSON.stringify(Object.keys(MU.d))"));
await p.click('.fim .go');await W(500);
// o invadido perde moeda e reergue
const k=await ev("Object.keys(MU.d).find(k=>/^saque.sim/.test(k))");await ev('MU.t-=3*36e5');await ev('avancaM()');await W(200);console.log('reergueu',await ev(`!MU.d['${k}']`));
// ser invadido
await ev("MU.ata=0;MU.t-=PASM;window.R0=Math.random;Math.random=()=>.001;0");await ev('recolhe()');await W(500);await ev('Math.random=R0;0');await ev('reinoJ()');await W(600);await sh();console.log('fui invadido',await ev('JSON.stringify(H.j.inv)'),await ev('H.j.moedas'));if(await p.$('[data-a=reergue]')){await p.click('[data-a=reergue]');await W(300);console.log('reergui',await ev('H.j.inv'))}
// duas semanas
const t0=Date.now();for(let d=0;d<14;d++){await ev('MU.t-=864e5;MU.ata-=864e5;0');await ev('avancaM()')}
console.log('14 dias',Date.now()-t0,'ms',await ev("JSON.stringify(Object.values(MU.s).map(s=>[s.nome,s.f,s.v,s.j.nj,s.j.moedas,s.j.loja.length,s.j.gd.map(g=>M.nvG(g)+'/'+g.f),s.u[0]]))"),'docs',await ev('Object.keys(MU.d).length'),'bytes',await p.evaluate(()=>localStorage['duelo-mundo'].length));
if(real)console.log('banco real',await p.evaluate(()=>Object.keys(BD)));
console.log('inválidos',await ev("JSON.stringify(Object.values(MU.s).flatMap(s=>[...s.j.loja.filter(x=>!M.itemV(x.k)||!(x.q>0)||!(x.p>0)),...Object.values(s.j.cr).filter(v=>v<0),...Object.values(s.j.ped).filter(v=>v<0),...(s.j.moedas<0?[s.j.moedas]:[])]))"));
await p.reload();await W(700);console.log('recarregou',await ev('MU.s["sim-otto"].f'),er);await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,500));process.exit(1)})
