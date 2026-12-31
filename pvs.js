// casos de erro da sala: usa o mesmo canal de mentira
const src=require('fs').readFileSync('pv.js','utf8');const i=src.indexOf("const ph=async"),corpo=src.slice(0,i).replace("const ps=[await cx.newPage(),await cx.newPage()]","const ps=[await cx.newPage(),await cx.newPage(),await cx.newPage()]").replace("process.argv[4]","1");
eval(corpo+`
const [A,B,C]=ps,av=p=>p.textContent('.aviso');
await B.click('[data-a=pvp]');await B.click('#entra');console.log('curto:',await av(B));await B.fill('#cod','1111');await B.click('#entra');await w(400);await B.screenshot({path:'v/pvs_proc.png'});await B.waitForSelector('#cod',{timeout:20000});console.log('sem sala:',await av(B));await B.screenshot({path:'v/pvs_nao.png'});
await A.click('[data-a=pvp]');await A.click('#cria');await A.waitForSelector('.cod');await w(1800);const cod=await A.textContent('.cod');await B.fill('#cod',cod);await B.click('#entra');await A.waitForFunction("EV('E.rod>0&&!!PV')",null,{timeout:30000});
await C.click('[data-a=pvp]');await C.fill('#cod',cod);await C.click('#entra');await w(1500);console.log('cheia:',await av(C));
await w(1500);console.log('nomes',await X(A,'riv().nome'));await X(A,"escolheMon&&0");await A.screenshot({path:'v/pvs_merc.png'});await A.click('.go');await w(1200);await A.screenshot({path:'v/pvs_esp.png'});console.log('espera:',await A.textContent('#msg'));
await B.click('[data-a=som]');await w(200);await B.click('[data-a=sair]');await w(300);console.log('B saiu para',await B.textContent('h2'));await w(9500);console.log('caiu:',await A.textContent('#msg'),'|',await A.textContent('.go'));await A.screenshot({path:'v/pvs_caiu.png'});await A.click('.go');await w(300);console.log('A em',await A.textContent('h2'));
await C.evaluate(()=>{SEMSALA=1});await C.click('#cria');await C.waitForSelector('#cod',{timeout:20000});console.log('sem conta:',await av(C));await C.screenshot({path:'v/pvs_sem.png'});
await C.evaluate(()=>localStorage.setItem('duelo-hist','{"f":1}'));await C.reload();await w(500);await C.click('[data-a=pvp]');await w(200);console.log('escola:',await C.textContent('.salap p'));await C.screenshot({path:'v/pvs_esc.png'});await X(C,"voltaR='capa',ranking()");await C.click('[data-aba=pvp]');await w(400);
await X(C,"lutar(1)");await w(2500);console.log('solo ok',await X(C,'E.rod+" "+PV+" "+M.pvp'));await b.close()})()`);
