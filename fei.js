const[W,H]=process.argv[2].split('x').map(Number);(async()=>{const{b,p,X,V}=await require('./base.js')(W,H,{f:9});const w=ms=>p.waitForTimeout(ms);await w(300);await X("lutar(1)");await w(2500);
console.log(W,await V("JSON.stringify([400,24,23,1].map(v=>{const A=M.mago();A.cam='druida';A.vida=v;const r=M.tira(A,999),v1=A.vida;M.tira(A,1);return[v,r,v1,A.vida]}))"),'vida ao virar druida',await V("(()=>{const A=M.mago();A.level=3;M.segueCam(A,'druida',0);return A.vida})()"));
const fn=await V("[typeof caminho,typeof caminhos,typeof escolheCaminho].join()");console.log(fn);
await X("GER++;toque=null;tiraBal();Object.assign(E.eu,{level:3,nv:[0,4,0,0],nc:[0,5,0,0],atk:[0,6,0,0],vida:300});caminhos()");await w(1200);await p.click('[data-p=feiticeiro]').catch(e=>console.log('sem botao'));await w(300);await p.screenshot({path:`fei_${W}_1.png`});
await X("GER++;toque=null;E.eu.cam='druida';E.eu.vida=1;segunda('eu')");await w(400);await p.screenshot({path:`fei_${W}_2.png`});await b.close()})()
