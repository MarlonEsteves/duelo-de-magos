// um lance só: node esp1.js LxA pref duelo|dragao
const[W,H]=process.argv[2].split('x').map(Number),pr=process.argv[3],dg=process.argv[4]==='dragao';(async()=>{const{b,p,X,V}=await require('./base.js')(W,H,{f:9});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('console',m=>m.type()==='error'&&er.push(m.text().slice(0,200)));const w=ms=>p.waitForTimeout(ms);let n=0;const ph=()=>p.screenshot({path:`e1_${pr}_${n++}.png`});await w(300);await X("lutar(1)");await w(1800);
await X("GER++;toque=null;tiraBal();for(const X of[E.eu,E.ele]){Object.assign(X,{level:5,atk:[2,22,2,2],cam:'necromante',cargas:[]});X.max=X.vida=900}E.rod=9;E.mon=null;"+(dg?"E.rod=11;E.drag='abissal';lutaDragao()":"rola().then(joga)"));
for(let k=0;k<30&&!await p.$('.golpes [data-e="1"]:not([disabled])');k++){if(dg){const g=await p.$('.pe .go:not(:disabled)');if(g)await g.click().catch(()=>{})}await w(300)}
await ph();await X("window.AV=0;{const f=T;}0");for(let i=0;i<3;i++){await p.click('[data-e="1"]');await w(60)}await p.click('.pe .go');await w(1300);await ph();
for(let i=0;i<120&&!await V("!!(EPX.eu&&EPX.eu.ka>1)");i++)await w(70);for(let i=0;i<4;i++){await w(110);await ph()}
console.log(pr,'erros',er,await V("[!!EPG&&!EPG.ruim,EPX.eu&&EPX.eu.width,EPX.ele&&EPX.ele.width]+''"));await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,300));process.exit(1)})
