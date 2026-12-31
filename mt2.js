// despertar no último dado, cada elemento, jogo real na história: node mt2.js elemento
const e=+process.argv[2],nv=+(process.argv[3]||1);(async()=>{const er=[];const{b,p}=await require('./base.js')(390,700,{f:15});p.on('pageerror',x=>er.push(x.message));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t);
await ev(`abreArena({luta:1,riv:{nome:'Baltar',n:1},fig:9}).then(()=>{E.rod=6;M.segueCam(E.eu,'guardiao');E.eu.vida=200;E.eu.max=400;E.eu.def=[0,0,0,0];E.eu.def[${e}]=M.MLV[${nv}-1];E.eu.mm=M.MMK-1;E.ele.atk=[0,20,0,0];pinta();vidas();rola()})`);
await p.waitForFunction("EV(\"E.fase==='escolhe'\")",null,{timeout:20000});await W(400);await p.screenshot({path:`mt2_${e}_0.png`});
await ev('E.dele=[4,4,1];M.especial=()=>({m:[4,4,1],s:-1});M.ordSo=(X,d,m,s)=>({m,s,o:[0,1,2]})');
await p.click('[data-e="0"]');await p.click('[data-e="0"]');await p.click('[data-e="2"]');await p.click('.pe .go');
await p.waitForFunction("/despertou/.test(document.querySelector('#msg').textContent)",null,{timeout:30000,polling:30}).catch(()=>console.log('NAO DESPERTOU'));await W(350);await p.screenshot({path:`mt2_${e}_1.png`});await W(700);await p.screenshot({path:`mt2_${e}_2.png`});
await p.waitForFunction("EV(\"E.vez===9\")",null,{timeout:20000});await W(300);await p.screenshot({path:`mt2_${e}_3.png`});console.log(e,await ev('JSON.stringify([E.eu.vida,E.eu.mm,E.eu.ma,E.eu.mt,E.ele.vida])'));
await p.click('.pe .go');await W(1500);await p.screenshot({path:`mt2_${e}_4.png`});console.log(e,await ev('JSON.stringify(["depois",E.rod,E.eu.mm,E.eu.ma,E.eu.mt])'),er);await b.close()})().catch(x=>console.log('FALHA',x.message.slice(0,300)))
