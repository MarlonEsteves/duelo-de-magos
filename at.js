// quadros do ataque: node at.js elemento
(async()=>{const e=+process.argv[2],{b,p,X,V}=await require('./base2.js')(390,844,{f:15});p.setDefaultTimeout(15000);const T=n=>p.waitForTimeout(n);
await X(`abreArena({luta:1,riv:{nome:'Rival',n:1}}).then(()=>{E.rod=6;E.eu.level=4;E.ele.level=4;M.segueCam(E.eu,'xama');M.viraAn(E.eu);E.eu.esp=${e};E.pveu=1;${process.argv[3]||''};pinta();vidas();window.PR=1})`);await p.waitForFunction('window.PR===1');await X('rola()');await p.waitForFunction("EV(\"E.fase==='escolhe'\")");await T(900);
const de=process.argv[4]||'eu';await p.evaluate(()=>{const pn=performance.now.bind(performance),b=pn(),st=setTimeout;performance.now=()=>b+(pn()-b)/14;window.setTimeout=(f,ms,...a)=>st(f,(ms||0)*14,...a)});
X(`window.AT=0;voa(${e},'${de}',1,20).then(()=>{window.AT=1;return fere('${de==='eu'?'ele':'eu'}',30,${e})})`);
for(let i=0;i<16;i++){await p.screenshot({path:`at_${e}${de}_${i}.png`,clip:{x:0,y:0,width:390,height:362}});await T(60)}
await b.close()})().catch(e=>{console.log('FALHA',e.message);process.exit(1)})
