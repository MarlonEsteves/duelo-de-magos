// saves antigos, ordem das vilas e texto de todas as fichas
(async()=>{let mau=0;const er=[];const ok=(n,c,x)=>{if(!c){mau++;console.log('MAU',n,x)}};
await Promise.all([[0,0],[4,4],[5,5],[7,5],[9,11],[12,11],[13,19],[17,21],[21,23],[24,23],[25,28]].map(async([v,e])=>{}));
const{b,p}=await require('./baseI.js')(390,780,{f:0});p.on('pageerror',e=>er.push(e.message));const ev=s=>p.evaluate(s=>EV(s),s);
console.log('ultimas',await ev("[0,1,2,3,4].map(k=>ultima(k))+' chefe1 '+FASES.findIndex(f=>f.t==='cidade')+' '+FASES.length"));
for(let v=0;v<=25;v++){const r=await ev(`H={f:0,j:null,nome:'T'};junta({f:${v},rep:1});const q=[H.f,H.vl,H.pe,faltaV(),feitasN(),[0,1,2,3,4].filter(k=>H.f>ultima(k)).length,M.podeCamJ(pegaJ()),JSON.stringify(dadosH())];JSON.stringify(q)`);const q=JSON.parse(r);const ins=v>=25?5:Math.max(0,(v-5)>>2);if(v%4===1||v<6)console.log(v,r.slice(0,150));ok('insígnias '+v,q[5]===ins,q);
 // salvar e ler de novo dá o mesmo
 const r2=await ev(`const D=JSON.parse(JSON.stringify(dadosH()));H={f:0,j:null,nome:'T'};junta(D);JSON.stringify([H.f,H.vl,H.pe])`);ok('volta '+v,JSON.stringify([q[0],q[1],q[2]||[]])===JSON.stringify(JSON.parse(r2).map(x=>x||[])),[r,r2])}
const O=[];const pm=(a,r=[])=>a.length?a.forEach((x,i)=>pm(a.filter((_,j)=>j!==i),[...r,x])):O.push(r);pm([5,6,7,8,9,10,11]);
for(const o of O.filter((_,i)=>i%6===0)){const r=JSON.parse(await ev(`H={f:5,j:null,vl:[],nome:'T'};const a=[];for(const i of ${JSON.stringify(o)}){a.push([pJ(FASES[i]),venceF(i),venceF(i),H.f,faltaV()])}JSON.stringify([a,H.vl.length,aberta(12),aberta(13),venceF(15)])`));ok('ordem '+o,r[1]===7&&r[2]&&!r[3]&&!r[4]&&r[0].map(x=>x[0])+''==='0,0,1,1,1,1,1'&&r[0].every(x=>x[1]&&!x[2])&&r[0][6][3]===12,JSON.stringify(r))}
// conta em dois aparelhos: junta as vilas
const V4=['vter','var','vfog','vagu'],V5=[...V4,'vpir'];for(const[f,vg,vl,e]of[[7,1,['vter','var'],7],[9,1,V4,12],[10,1,V4,13],[28,1,V4,31],[8,2,V4,9],[9,2,V4,9],[10,2,V5,12],[11,2,V5,13],[29,2,V5,31],[11,3,[...V5,'vcle'],12],[12,3,[...V5,'vcle'],13],[12,4,[...V5,'vcle','vtem'],12]]){const g=await ev(`H={f:0,j:null,nome:'T'};junta({f:${f},vg:${vg},vl:${JSON.stringify(vl)}});JSON.stringify([H.f,aberta(12)])`);ok('versão '+vg+' '+f,g===JSON.stringify([e,e>=12]),g)}
ok('classe fechada e aberta',(await ev("H={f:14,j:null,vl:[],nome:'T'};const a=apC().includes('piromante');H.vl=['vpir'];a+' '+apC().includes('piromante')"))==='false true');
ok('dois aparelhos',await ev("H={f:7,vg:1,vl:['vter','var'],nome:'T'};junta({f:7,vg:1,vl:['vfog','vter']});H.f===8&&H.vl.length===3"));
for(const f of[0,5,12,15,21,26,31])for(let i=0;i<31;i++){const t=await ev(`H={f:${f},vl:${f>5?"['vter','var','vfog','vagu','vpir','vcle','vtem']":'[]'},fl:[],pe:[],j:null,nome:'T'};mapa(${i});app.querySelector('.ficha').innerText`);ok('ficha '+f+' '+i,!/undefined|NaN|null|\[object/.test(t),t);if(f===31&&i>4||f===0&&i>4)console.log(t.replace(/\n+/g,' / ').slice(0,250))}
for(const s of["perfil()","muralJ()","praca?.()"]){try{const t=await ev(s+";app.innerText");ok(s,!/undefined|NaN/.test(t),t.slice(0,300))}catch(e){console.log(s,e.message.slice(0,80))}}
console.log('maus',mau,er);await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,500));process.exit(1)})
