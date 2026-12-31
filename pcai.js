const {chromium}=require('playwright'),fs=require('fs'),D='/home/user/duelo_site/';(async()=>{const b=await chromium.launch({args:['--disable-features=LocalNetworkAccessChecks,LocalNetworkAccessChecksWebSockets,LocalNetworkAccessChecksWebRTC,WebRtcHideLocalIpsWithMdns']}),cx=await b.newContext();await cx.addInitScript(()=>{window.PONTE={host:'127.0.0.1',port:9123,path:'/',secure:false,debug:0,config:{iceServers:[]}}});
await cx.route('http://localhost:9124/**',r=>{const f=new URL(r.request().url()).pathname.slice(1);r.fulfill({contentType:f.endsWith('js')?'text/javascript':'text/html',body:f?fs.readFileSync(D+f):'<script src=/peerjs.min.js></script><script>{const O=Peer;window.PS=[];window.Peer=function(...a){const p=new O(...a);PS.push(p);return p}}</script><script src=/ponte.js></script>'})});
const ps=[await cx.newPage(),await cx.newPage()];for(const[i,p]of ps.entries()){p.on('pageerror',e=>console.log(i,'E',e.message));p.on('requestfailed',r=>console.log(i,'F',r.url(),r.failure().errorText));await p.goto('http://localhost:9124/')}
const j=p=>p.evaluate(async()=>{try{const r=await claude.use('room');window.R=await r.join('sala-1');await R.presence({a:Math.random()});return 'ok'}catch(e){return String(e.code)+' '+e.tipo+' '+e.stack}});
const w=n=>new Promise(r=>setTimeout(r,n)),ve=async(n,q)=>{const t0=Date.now();for(;;){const l=await Promise.all(ps.map(p=>p.evaluate(()=>window.R?R.peers().filter(x=>!x.sameTab).length+(R.connected()?'':'x'):'-')));if(l.join()===q||Date.now()-t0>28000){console.log(n,l.join(),((Date.now()-t0)/1000).toFixed(1)+'s',l.join()===q?'certo':'FALHOU');return}await w(200)}};
const u="PS.filter(p=>!p.destroyed).at(-1)";
await j(ps[0]);await ps[0].evaluate(u+'.disconnect()');await w(4000);await j(ps[1]);await ve('dono foi mandar o código e voltou','1,1');
await ps[0].evaluate(`Object.values(${u}.connections).flat().forEach(c=>c.close())`);await w(400);await ve('fio caiu','1,1');
await ps[0].evaluate(u+'.destroy()');await w(800);await ve('dono da sala caiu','1,1');
await ps[1].evaluate(u+'.destroy()');await w(800);await ve('o outro caiu','1,1');
await ps[1].evaluate(()=>R.leave());await w(600);await ve('saiu','0,0x');
await b.close()})()