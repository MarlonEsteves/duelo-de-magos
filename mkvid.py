g=open('golpe.js').read()
i=g.index('await p.evaluate(()=>{EV("Cena.fixa');g=g[:i]+r'''
fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});
await p.addStyleTag({content:'.arena .mg,.topo,.placar,.niv,.hp,.nums,.bag{opacity:1}'}).catch(()=>{});
await p.evaluate(()=>{EV("Cena.fixa&&Cena.fixa(1)");__liga();EV("window.OLHA=[];chegaDrg(E.mon,'ele');0")});
const A=+process.env.A||62,N=+process.env.N||124;const q=Buffer.from('');for(let i=0;i<N;i++){if(i===A)await p.evaluate(()=>EV("bote(E.mon,'eu',12);0"));await p.evaluate(()=>__anda(16.7));await p.evaluate(()=>__anda(16.7));await p.screenshot({path:`${d}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:93,clip:cx})}
console.log('ok',el,er);await b.close()})().catch(e=>console.log('FALHA',e.message.slice(0,300)))'''
g=g.replace('d=`t46/g${el}`','d=`t46/v${el}`');open('dragvid.js','w').write(g)
