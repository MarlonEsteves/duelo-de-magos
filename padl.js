// mesma fase na hora do golpe: node padl.js LxA de ate
const[W,H]=process.argv[2].split('x').map(Number),A=+process.argv[3],B=+process.argv[4];(async()=>{const{b,p,X,V}=await require('./baseI.js')(W,H,{f:31});const w=ms=>p.waitForTimeout(ms);
await X("raca='mago';H={f:31,j:null,vl:['vter','var','vfog','vagu','vpir','vcle','vtem'],pe:[],fl:[],nome:'Teste'};H.j=M.jornadaDe(5,FORTES());H.j.cam='guardiao'");
for(let i=A;i<B;i++){const t=await V(`FASES[${i}]?.t`);if(!t)break;await X(`GER++;toque=null;fase(${i})`);await w(1700);await X("E.fase='revela';pinta()");await w(500);await p.screenshot({path:`pl${W}_${String(i).padStart(2,0)}.png`})}
await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,300));process.exit(1)})
