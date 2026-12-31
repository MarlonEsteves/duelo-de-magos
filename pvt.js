const[W,H]=process.argv[2].split('x').map(Number),pr=process.argv[3];(async()=>{const{b,p,X,V}=await require('./baseI.js')(W,H,{f:5});const w=ms=>p.waitForTimeout(ms),ph=n=>p.screenshot({path:`pvt_${pr}_${n}.png`});await p.evaluate(()=>localStorage.setItem('duelo-viagem',1));
const I=await V("FASES.findIndex(f=>f.id==='vtem')");await X("raca='mago';H={f:11,j:null,vl:['vter','var','vfog','vagu','vpir','vcle'],pe:[],fl:[],nome:'Teste'};H.j=M.jornadaDe(1,FORTES());mapa()");await w(1500);await ph('mapa');
await X(`fase(${I})`);await w(3500);await ph('arena');
await X("E.ele.vida=0;fimH(true)");await w(2500);await ph('fim');await X("mapa()");await w(1500);await ph('fala');await X("mapa()");await w(3500);await ph('mapa2');await X("muralJ()");await w(900);await ph('mural');
await X("H.j.pb=1;escolheCl?.()").catch(e=>console.log(e.message.slice(0,90)));await w(900);await ph('classe');
console.log(await V("JSON.stringify([H.f,H.vl,H.j.lc,H.j.eqp,H.j.eq,H.j.pb])"));await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,400));process.exit(1)})
