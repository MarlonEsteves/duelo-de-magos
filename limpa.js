// node limpa.js LxA prefixo : telas da batalha na história, com auto ligado
const [w,h]=process.argv[2].split('x').map(Number),pre=process.argv[3];(async()=>{const er=[];const{b,p}=await require('./base.js')(w,h,{f:15});p.on('pageerror',e=>er.push(e.message));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t);let n=0;const sh=()=>p.screenshot({path:`${pre}_${w}_${++n}.png`});
await p.evaluate(()=>localStorage.setItem('duelo-hist','{}'));
await ev(`(()=>{H.f=LIC+8;H.nome='Ana';H.j=M.jornadaDe(7,FORTES());H.j.cam='guardiao';H.j.primos=4;H.j.bag.refl=4;H.j.pesc=6;H.j.pocoes=[30,60,30];Object.assign(AUC,{vel:1});fase(LIC+7)})()`);
await p.waitForFunction("EV(\"!!E&&!!E.eu.jo&&!!toque\")",null,{timeout:20000});await W(700);await sh();await ev('auLiga(true)');
const es=async c=>p.waitForFunction(`EV(${JSON.stringify(c)})`,null,{timeout:26000,polling:50}).catch(()=>console.log('nao veio',c));
await es("E.fase==='escolhe'&&!E.mon");await W(300);await sh();
await es("E.fase==='revela'&&!E.mon&&E.vez===0&&!!document.querySelector('.conf')");await W(700);await sh();await W(900);await sh();
await ev('AUC.vel=8');await es("!!E.mon&&E.fase==='revela'&&E.vez===0");await ev('AUC.vel=1');await W(900);await sh();await p.click('.rdb');await W(300);await sh();await p.click('[data-sai=nao]');await ev('AUC.vel=8;0');await es("!E.mon&&E.fase==='revela'&&E.vez===9");await ev('AUp=1e9');await W(500);await sh();console.log(w,'erros',er);await b.close()})()
