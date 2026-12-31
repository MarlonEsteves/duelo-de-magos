// uma captura por etapa: node tel.js LxA fase pref
const[W,H]=process.argv[2].split('x').map(Number),F=+process.argv[3],pf=process.argv[4];(async()=>{const{b,p,X,V}=await require('./baseI.js')(W,H,{f:45});const w=ms=>p.waitForTimeout(ms);
await X("raca='mago';H={f:45,j:null,vl:['vter','var','vfog','vagu','vpir','vcle','vtem'],pe:[],fl:[],nome:'Teste'};H.j=M.jornadaDe(9,FORTES());H.j.cam='guardiao'");
await X(`fase(${F})`);await w(1800);await X("Object.assign(AUC,{vel:2});auLiga(true)");const vi={};for(let i=0;i<260&&Object.keys(vi).length<9;i++){const k=await V("(E.fase||'?')+(E.mon?'_m':'')");if(!vi[k]){vi[k]=1;await w(250);await p.screenshot({path:`${pf}_${k}.png`})}await w(110)}
console.log(pf,Object.keys(vi).join(' '));await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,300));process.exit(1)})
