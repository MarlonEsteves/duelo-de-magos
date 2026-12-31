// telas da viagem: node via.js LxA pref
const[w,h]=process.argv[2].split('x').map(Number),pre=process.argv[3];(async()=>{const er=[];const{b,p}=await require('./baseI.js')(w,h,{f:5});p.on('pageerror',e=>er.push(e.message));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t),S=n=>p.screenshot({path:`vi_${pre}_${n}.png`});
await ev("H.fl=['chamado'];mapa();0");await W(900);await S(1);await p.click('.falaq .go');await W(900);await S(2);
await ev("venceF(8);0");await ev("mapa();0");await W(2300);await S(3);await p.click('.falaq .go');await W(800);await S(4);await W(3600);await S(5);
await ev("for(const i of[5,6,7,9])venceF(i);H.fl=[];H.an=null;mapa(10);0");await W(900);await S(6);
await ev("H.vl=['vter','var','vfog','vagu'];H.f=28;H.fl=[];H.an=null;H.pe=['car'];H.j=null;mapa();0");await W(900);await S(7);
await ev("muralJ();0");await W(800);await S(8);
console.log(pre,await ev("JSON.stringify([H.f,H.vl,H.pe,faltaV(),feitasN(),M.podeCamJ(pegaJ())])"),er);await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,500));process.exit(1)})
