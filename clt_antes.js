const er=[],M=require('/home/user/duelo/regras.js');(async()=>{const[w,h]=(process.argv[2]||'390x700').split('x').map(Number),{b,p,X,V}=await require('./base.js')(w,h,{f:15});p.on('pageerror',e=>er.push(e.message));p.setDefaultTimeout(9000);const sh=n=>p.screenshot({path:`cl_${w}_${n}.png`});await X("H.nome='Teste';H.j=M.jornada({rg:2,nj:10,arma:'furia',caj:{furia:7},primos:2,mel:{primo:8}});H.j.xp=M.xpJ(10)+5;H.f=15;capa()");
await p.click('[data-a=historia]');await p.waitForSelector('.clj');await p.waitForTimeout(900);await sh(1);await p.click('[data-cj=arcanista]');await p.waitForTimeout(500);await sh(2);
await p.click('.dj [data-adia]');await p.waitForSelector('.terra');await p.click('[data-a=bolsa]');await p.waitForTimeout(500);await sh(3);await p.click('[data-cja]');await p.click('[data-cj=druida]');await p.click('[data-cjok]');await p.waitForTimeout(500);await sh(4);
console.log(await V("JSON.stringify([H.j.cam,H.j.tc,!!document.querySelector('[data-cja]')])"));
await X('H.j.tc=1;bolsaJ()');await p.click('[data-cja]');await p.waitForTimeout(500);await sh(5);await p.click('[data-cj=feiticeiro]');await p.click('[data-cjok]');console.log(await V("JSON.stringify([H.j.cam,H.j.tc,JSON.parse(localStorage.getItem('duelo-hist')).j.cam])"));
await p.click('[data-j=primo]');await p.waitForTimeout(300);await sh(6);
await X('selC=null;mapa(16)');await p.waitForTimeout(700);await sh(7);
// fim de fase com mestre
await X("abreArena({eu:M.veste(pegaJ()),ele:M.rivalJ(11),luta:2,fs:16,riv:{nome:'Nerus',n:1}}).then(()=>{H.f=16;E.rod=5;fimH(true)})");await p.waitForSelector('.fim.hist',{timeout:20000});await p.waitForTimeout(600);await sh(8);console.log(await V('JSON.stringify([H.j.tc,E.ele.cam,E.eu.cam,E.eu.nl])'));
await X("abreArena({luta:1,riv:{nome:'Rival',n:1}}).then(()=>{E.rod=5;E.eu.level=3;E.eu.atk=[8,0,0,0];caminhos()})");await p.waitForSelector('.cols .cam, #cols .cam',{timeout:20000});await p.waitForTimeout(500);await sh(9);await p.click('[data-p=arcanista]');await p.waitForTimeout(300);await sh(10);
console.log('erros',er);await b.close()})().catch(e=>{console.log('FALHA',e.message);process.exit(1)})
