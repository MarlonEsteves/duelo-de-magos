const p=ps[0];const L=process.env.T;p.on('pageerror',e=>console.log('ERRO',e.message));
await p.evaluate(()=>{const R=Math.random;window.VEL=40;setInterval(()=>{if(document.querySelector('.fim')||document.querySelector('#sai')||!document.querySelector('.jogo .rdb')||!EV("!!toque||E.fase==='escolhe'"))return;const g=document.querySelector('.go');if(!g)return;if(EV("E.fase==='escolhe'")){if(!g.disabled)return g.click();const c=[...document.querySelectorAll('[data-e]:not([disabled])')];return c[R()*c.length|0]?.click()}const c=[...document.querySelectorAll('#cols button:not([disabled]):not([aria-disabled=true])')].filter(b=>b.dataset.p!=='x'&&!b.matches('.prat *'));if(c.length&&(g.disabled||R()<.5))c[R()*c.length|0].click();else if(!g.disabled)g.click()},14)});
let ok=0,acabou=0,n=0;const t0=Date.now(),fas={};while(Date.now()-t0<34000){n++;
 await X(p,L==='livre'?'lutar(1)':`(()=>{H.f=30;H.nome='Ana';H.j=M.jornadaDe(5,['critico','perfurante','mercenario','oculto','veneno','furia','vampiro','cacador','mercenario','veneno']);fase(${L==='aula'?n%3:`FASES.findIndex(f=>f.t==='${L}'&&pJ(f)>=2)`})})()`);
 await p.waitForSelector('.jogo .rdb i',{timeout:20000});await w(300+Math.random()*3300);const s=await X(p,"E.fase+(E.mon?.dr?' dragão':E.mon?' monstro':'')");
 if(await p.$('.fim')){acabou++;continue}
 const a=await p.evaluate(()=>{const b=document.querySelector('.rdb');b.click();return !!document.querySelector('#sai')});if(!a){if(await p.$('.fim')){acabou++;continue}console.log('não abriu',s);continue}
 if(n%3===0){await p.click('[data-sai=nao]').catch(()=>{});await w(150);if(await p.$('.fim')){acabou++;continue}await p.evaluate(()=>document.querySelector('.rdb').click())}
 const cl=await p.evaluate(()=>{const b=document.querySelector('[data-sai=sim]');b?.click();return !!b});if(!cl){acabou++;continue}await w(350);
 const fim=await p.evaluate(()=>[!!document.querySelector('.mapa'),!!document.querySelector('#sai,#bolsa,#bal,.jogo')]);if(fim[0]&&!fim[1]){ok++;fas[s]=(fas[s]||0)+1}else console.log('RUIM',s,fim)}
console.log(L,'vezes',n,'saiu certo',ok,'já tinha acabado',acabou,JSON.stringify(fas));await b.close()})()
