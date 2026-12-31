const {chromium}=require('playwright'),http=require('http'),fs=require('fs');
const srv=http.createServer((q,r)=>{const f=q.url==='/motor.js'?'motor.js':'index.html';r.setHeader('content-type',f.endsWith('js')?'text/javascript':'text/html;charset=utf-8');r.end(fs.readFileSync('/home/user/padaria/'+f))}).listen(8124);
(async()=>{const b=await chromium.launch();const errs=[];
const go=async(sel,wait,old)=>{const c=await b.newContext({viewport:{width:390,height:700}});const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.clock.install();
 if(old)await p.addInitScript(()=>localStorage.setItem('padaria30:partida3',JSON.stringify({cod:'ABCD',pid:'eu',nome:'x',tempo:20,online:false,log:[],fim:1,D:{o:null,c:0,x:0,b:[0,0,0]}})));
 await p.goto('http://localhost:8124/');if(!old){if(sel!=null)await p.selectOption('#tempo',sel);await p.click('[data-a=solo]')}
 const s=await p.textContent('#seg');await p.clock.runFor(wait*1000);return [sel,old,s,await p.$eval('#app h2',e=>e.textContent)]};
console.log(await Promise.all([go(null,50),go(null,62),go('0',900),go('45',47),go('90',80),go(null,50,true)]),errs);await b.close();srv.close()})();
