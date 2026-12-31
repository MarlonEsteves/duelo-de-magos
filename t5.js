const {chromium}=require('playwright'),http=require('http'),fs=require('fs');const O='/tmp/claude-0/s/806285010649/scratchpad/';
// banco falso compartilhado entre as duas "telas", com atraso
const DB=new Map(),pages=[];
const srv=http.createServer((q,r)=>{const f=q.url==='/motor.js'?'motor.js':'index.html';r.setHeader('content-type',f.endsWith('js')?'text/javascript':'text/html;charset=utf-8');r.end(fs.readFileSync('/home/user/padaria/'+f))}).listen(8123);
const init=()=>{const subs=[];window.__ch=()=>subs.forEach(f=>f());const J=JSON.stringify;
 const doc=p=>({id:p.split('/').pop(),get:async()=>{const v=await __get(p);return{exists:!!v,data:()=>v,id:p.split('/').pop()}},set:v=>__set(p,v),update:async v=>__set(p,{...(await __get(p)),...v}),onSnapshot(n){let l;const f=async()=>{const v=await __get(p);if(J(v)!==l){l=J(v);n({exists:!!v,data:()=>v})}};subs.push(f);f();return()=>subs.splice(subs.indexOf(f),1)}});
 window.claude={use:async n=>n==='db'?{doc,collection:p=>({onSnapshot(n){let l;const f=async()=>{const v=await __list(p);if(J(v)!==l){l=J(v);n({docs:v.map(([id,d])=>({id,data:()=>d}))})}};subs.push(f);f();return()=>subs.splice(subs.indexOf(f),1)}})}:null}};
(async()=>{const b=await chromium.launch();const errs=[];
 async function tel(tema){const c=await b.newContext({viewport:{width:390,height:700},colorScheme:tema});await c.exposeFunction('__get',p=>DB.get(p)||null);await c.exposeFunction('__list',p=>[...DB].filter(([k])=>k.startsWith(p+'/')).map(([k,v])=>[k.split('/').pop(),v]));await c.exposeFunction('__set',async(p,v)=>{await new Promise(r=>setTimeout(r,30));DB.set(p,v);for(const x of pages)x.evaluate(()=>__ch()).catch(()=>{})});await c.addInitScript(init);const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));await p.goto('http://localhost:8123/');pages.push(p);return p}
 const A=await tel('light'),B=await tel('dark');const k=(p,a)=>p.click(`[data-a="${a}"]`);
 await A.fill('#nome','Ana');await B.fill('#nome','<b>Bia</b>');await A.screenshot({path:O+'1.png'});await k(A,'criar');const cod=(await A.textContent('.cod')).trim();await B.fill('#cod',cod.toLowerCase());await k(B,'entrar');await A.waitForSelector('[data-a=comecar]:not([disabled])');await A.screenshot({path:O+'2.png'});await k(A,'comecar');
 for(let d=1;d<=13;d++){for(const [p,o] of [[A,0],[B,d%3]]){await p.waitForSelector('[data-a=op0]');if(d%4===3||d===1)await k(p,'b1');if(d%4===1)await k(p,'b0');if(await p.$('[data-a=recomecar]'))errs.push('recomecar na sala d'+d);if(d===5)await k(p,'mais');await k(p,'op'+o);if(d===5)await p.screenshot({path:O+(p===A?'3a.png':'3b.png')});
   if(d===6&&p===A){await p.reload();await p.waitForSelector('[data-a=op0][aria-pressed=true]');}
   await k(p,'fechar');if(d===5&&p===A){await p.waitForSelector('text=Esperando');}}
  if(d<30){for(const p of[A,B])await p.waitForSelector('[data-a=proximo]');if(d===12){await A.screenshot({path:O+'4.png'});await B.screenshot({path:O+'4b.png',fullPage:true})}
   const v=await Promise.all([A,B].map(p=>p.$$eval('.card:first-of-type table:not(.ext) tbody tr',r=>r.map(x=>x.cells[1].textContent).join())));if(v[0]!==v[1])errs.push('placar difere d'+d+v);
   for(const p of[A,B]){if(await p.$('[data-a=recomecar]'))errs.push('recomecar no resultado');await k(p,'proximo')}}}
 console.log('largura',await A.evaluate(()=>document.documentElement.scrollWidth),errs);await b.close();srv.close();process.exit()
 console.log('largura',await A.evaluate(()=>document.documentElement.scrollWidth));
 await k(A,'revanche');await B.waitForSelector('text=Entrar na revanche');await k(B,'revanche');await A.waitForSelector('[data-a=comecar]:not([disabled])');await k(A,'comecar');await B.waitForSelector('[data-a=op0]');if(1){console.log('erros',errs);await b.close();srv.close();return}
 // tempo esgotado
 const t=Date.now();await A.waitForSelector('[data-a=proximo]',{timeout:30000});console.log('esgotou em',Date.now()-t);
 console.log('erros',errs);await b.close();srv.close()})().catch(e=>{console.error(e);process.exit(1)});
