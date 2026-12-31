// seleção: cada geração testa 20 cabeças, as 5 melhores viram a base da próxima
const {Worker,isMainThread,parentPort}=require('worker_threads'),fs=require('fs');const M=require('./regf.js');
const cj=['vampiro','mercenario','perfurante','veneno','cacador','critico'],cm=['feiticeiro','druida','guardiao','arcanista'];
const K=['at','foc','lc','pc','sob','dw','dab','pec','pn','up','cur','esc','ref','pri','sel','lim','lr','min','rs','ra','cm','cv','sv','xp','fe','mon','md'];
const base=[...K.map(k=>M.IA0[k]),...cj.map(()=>1),...cm.map(()=>0)],sg0=[...K.map(k=>k==='foc'||k==='mon'||k==='md'?1.2:Math.max(.12,Math.abs(M.IA0[k])*.35)),...cj.map(()=>.7),...cm.map(()=>.7)];
const nome=v=>{const o={...M.IA0,ler:.8,caj:{},cam:{}};K.forEach((k,i)=>o[k]=+v[i].toFixed(3));cj.forEach((k,i)=>o.caj[k]=+v[K.length+i].toFixed(2));cm.forEach((k,i)=>o.cam[k]=+v[K.length+6+i].toFixed(2));return o};
if(!isMainThread){const J=require('./ia.js');parentPort.on('message',({i,v,riv,N})=>{const a=J(N,nome(v),1,null,1)[0],b=riv?J(N>>1,nome(v),1,nome(riv),1)[0]:50;parentPort.postMessage({i,s:a*.65+b*.35,a,b})})}
else(async()=>{const W=[0,1,2].map(()=>new Worker(__filename)),roda=(L,riv,N)=>new Promise(r=>{const out=[];let k=0,f=0;W.forEach(w=>{w.removeAllListeners('message');const go=()=>{if(k<L.length)w.postMessage({i:k,v:L[k++],riv,N})};w.on('message',m=>{out[m.i]=m;if(++f===L.length)r(out);else go()});go()})});
 const g=()=>Math.sqrt(-2*Math.log(1-Math.random()))*Math.cos(6.283*Math.random());let mu=[...base],sg=[...sg0],hist=[];const t0=Date.now();
 for(let G=0;G<60&&Date.now()-t0<+process.argv[2]*1000;G++){const L=Array.from({length:20},()=>mu.map((m,i)=>i<K.length?Math.max(0,m+g()*sg[i]):m+g()*sg[i]));const riv=hist.length>3?hist.at(-3):null,R=await roda(L,riv,500);const E=R.map((r,i)=>[r.s,i]).sort((a,b)=>b[0]-a[0]).slice(0,5).map(x=>L[x[1]]);
  mu=mu.map((m,i)=>.4*m+.6*E.reduce((a,e)=>a+e[i],0)/5);sg=sg.map((x,i)=>Math.max(sg0[i]*.12,.5*x+.5*Math.sqrt(E.reduce((a,e)=>a+(e[i]-mu[i])**2,0)/5)));hist.push([...mu]);
  if(G%4===3){const c=await roda([mu],null,1500);console.log(G,'média da geração',(R.reduce((a,r)=>a+r.a,0)/20).toFixed(1),'centro contra o antigo',c[0].a.toFixed(1),((Date.now()-t0)/1000|0)+'s')}fs.writeFileSync('evo.json',JSON.stringify(nome(mu)))}process.exit()})()
