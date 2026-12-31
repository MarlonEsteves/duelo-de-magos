const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const O='/tmp/claude-0/s/806285010649/scratchpad/';
const srv=http.createServer((q,r)=>{const f=q.url==='/regras.js'?'regras.js':'index.html';r.setHeader('content-type',f.endsWith('js')?'text/javascript':'text/html;charset=utf-8');r.end(fs.readFileSync('/home/user/tabuleiro/'+f))}).listen(8130);
(async()=>{const b=await chromium.launch();const errs=[],fim={};
async function um(n){const p=await(await b.newContext({viewport:n===1?{width:360,height:600}:{width:390,height:700},reducedMotion:'reduce'})).newPage();p.on('pageerror',e=>errs.push(e.message));p.setDefaultTimeout(6000);
 await p.goto('http://localhost:8130/');if(!n)await p.screenshot({path:O+'j0.png'});await p.click('[data-a=novo]');const vistos={};let foto=async k=>{if(!vistos[k]&&(n===0||n===1)){vistos[k]=1;await p.screenshot({path:O+'j'+n+k+'.png'})}};await foto('mapa');
 for(let i=0;i<260;i++){await p.waitForFunction(()=>!document.querySelector('.pe button[disabled].go')&&!document.querySelector('.pe').textContent.includes('Andando'));
  const as=await p.$$eval('.pe [data-a]:not([disabled])',x=>x.map(y=>y.dataset.a));const h2=await p.$eval('.pe',e=>e.textContent);
  if(as.includes('mesmo')){fim[n]=h2.slice(0,40);await foto('fim');return}
  if(as.includes('atacar')){if(i%9===5)await foto('luta');const t=await p.textContent('.pe [data-a=atacar]'),leva=+(t.match(/leva (\d+)/)||[0,0])[1];if(i%25===7){await p.reload();await p.click('[data-a=continua]')}const vida=+(await p.textContent('.topo b')).split(' ')[0];await p.click(`[data-a=${as.includes('pocao')&&vida<=leva+4?'pocao':leva>=7?'defender':'atacar'}]`)}
  else if(as.includes('fase'))await p.click('[data-a=fase]');
  else if(as.includes('seguir')){await foto('ferreiro');const l=as.find(a=>a==='loja0'||a==='loja1');await p.click(`[data-a=${l||'seguir'}]`)}
  else if(as.some(a=>/^(fonte|bau)/.test(a))){await foto('bau');await p.click(`[data-a=${as[0]}]`)}
  else{const c=await p.$$('.casa.pode');await c[(n+i)%c.length].dispatchEvent('click');await foto('sel');await p.click('[data-a=ir]')}}
 errs.push('nao terminou '+n)}
await Promise.all([0,1,2,3].map(n=>um(n).catch(e=>errs.push(n+': '+e.message))));console.log(fim,errs);await b.close();srv.close()})();
