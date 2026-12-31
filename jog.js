// joga a viagem no automático, acelerada, adversário com pouca vida: node jog.js fase0 [vl] limite
const F=+process.argv[2],LIM=+process.argv[3]||45;(async()=>{const er=[];const{b,p}=await require('./baseI.js')(390,780,{f:0});p.on('pageerror',e=>er.push(e.message));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t);
await p.addInitScript(F=>{localStorage.setItem('duelo-hist',JSON.stringify({f:F,vg:1,vl:F>8?['vter','var','vfog','vagu']:[],nome:'Teste'}));const s=setTimeout;window.setTimeout=(f,m,...a)=>s(f,m>20?m/12:m,...a)},F);await p.reload();await W(500);
await ev(`raca='mago';H.j=pegaJ();fase(${F});0`);const L=[];let ult='',t0=Date.now(),falas=[],par=0;
while(Date.now()-t0<LIM*1000){await W(120);const r=JSON.parse(await ev(`const o={f:H.f,vl:(H.vl||[]).length,fs:E?.fs,t:app.querySelector('.falaq')?'fala':app.querySelector('.fim')?'fim':app.querySelector('.mapa')?'mapa':app.querySelector('.cls,.classe')?'classe':'?',tx:(app.querySelector('.falaq,.fim')?.innerText||'').replace(/\\n+/g,' / ').slice(0,230),cam:H.j?.cam,pb:H.j?.pb};if(E&&E.ele&&!E.boss){if(E.ele.vida>25)E.ele.vida=25;if(E.eu.vida<400)E.eu.vida=400;for(const m of[E.mon].flat())if(m&&m.vida>20)m.vida=20}JSON.stringify(o)`));
 const k=r.t+r.fs+r.f+r.vl+r.tx;if(k!==ult&&r.t!=='?'){ult=k;console.log(Math.round((Date.now()-t0)/1000)+'s',JSON.stringify(r));}
 if(r.t==='?'){await ev("Object.assign(AUC,{vel:14});if(!AU)auLiga(true);0").catch(()=>{});}
 else if(r.t==='fala'){await W(80);await p.click('.falaq .go',{timeout:800}).catch(()=>{})}
 else if(r.t==='fim'){await p.click('.fim .go',{timeout:500}).catch(()=>{})}
 else if(r.t==='mapa'){const cl=await ev("!!app.querySelector('[data-cam],.escolha')");if(par++>3){par=0;await ev("fase(faltaV());0")}}
}
await p.screenshot({path:`jog_${F}.png`});console.log('fim',F,await ev("JSON.stringify([H.f,H.vl,H.pe,H.fl,H.j.cam,H.j.pb,H.j.lv,Object.keys(H.j.eq)])"),er);await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,500));process.exit(1)})
