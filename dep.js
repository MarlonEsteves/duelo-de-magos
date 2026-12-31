// node dep.js LxA pref : bag, depósito, missões e troca de classe
const[w,h]=process.argv[2].split('x').map(Number),pre=process.argv[3];(async()=>{const er=[];const{b,p}=await require('./baseI.js')(w,h,{f:16});p.on('pageerror',e=>er.push(e.message+(e.stack||'').split('\n')[1]));p.on('response',r=>r.status()>=400&&er.push(r.status()+r.url().slice(-40)));const ev=s=>p.evaluate(s=>EV(s),s),W=t=>p.waitForTimeout(t);p.setDefaultTimeout(4000);let n=0;const sh=async()=>{await W(250);await p.screenshot({path:`cid_${pre}_${String(++n).padStart(2,0)}.png`})},ck=async s=>{try{await p.click(s)}catch(e){console.log('NAO CLICOU',s)}await W(200)};
await p.addInitScript(()=>{if(!sessionStorage.i2){sessionStorage.i2=1;localStorage.setItem('duelo-hist',JSON.stringify({f:16,nome:'Fantasma'}))}});await p.reload();await W(600);
await ev(`raca='mago';{const j=H.j=M.jornadaDe(H.f-LIC,FORTES());pegaJ();j.cam='guardiao';for(const[k,n]of[['chapeu0',3],['chapeu3',1],['colar2',7],['bota1',2]])M.ganhaQ(j,k,n);j.caj={vampiro:3,cacador:2,mercenario:6};j.arma='vampiro';j.ped={vampiro:4,cacador:2,furia:1,doma:3};j.moedas=230;j.rac=6;j.ce=[4,11,2,7];j.esca=3;j.bag={escudo:2,refl:3,trans:1};j.primos=4;j.pesc=5;j.pocoes=[30,30,60,60,30];j.elx={fo:1,ca:0,es:2,mu:0};j.sang=1;salvaJ();vistoI={}}capa();0`);await W(400);
const est=()=>ev("JSON.stringify([H.j.lv,M.totB(H.j),H.j.lc,H.j.ce,H.j.mi,H.j.cam])");
await ck('[data-a=bolsa]');await sh();console.log('bag',await est());
await ck('[data-iw=luta]');await ck('.lev .ci[data-iv^="l:"]');await sh();await ck('[data-a=tirab]');console.log('tirou',await est());
await ck('.ban [data-iv="l:pesc"]');await sh();await ck('[data-a=poeb]');console.log('pôs',await est());await ck('[data-ib=dep]');
for(const g of['ped','caj','eq','cri','liv']){await ck(`[data-ig=${g}]`);if(g==='ped')await ck('.ci');if(g==='eq')await ck('.ci');if(g==='cri')await ck('.ci:nth-child(2)');if(g==='liv')await ck('.ci');await sh()}
await ck('[data-a=estudo]');await sh();await ck('[data-cj=feiticeiro]');await sh();await ck('[data-a=estuda]');await sh();console.log('estuda',await est());await ck('[data-cj=bruxo]');await sh();await ck('[data-cj=alquimista]');await sh();
await ev(`M.fezM(H.j,'caca',0);for(let i=0;i<8;i++)M.fezM(H.j,'caca',1);M.fezM(H.j,'caj','critico');M.fezM(H.j,'caj','critico');M.fezM(H.j,'mestre');salvaJ();0`);console.log('missões',await est());
await ck('[data-cj=feiticeiro]');await sh();await ck('[data-a=trocacl]');await sh();await ck('[data-a=trocaclok]');await sh();console.log('trocou',await est());
await ev('escolaJ();0');await sh();
// entra e sai de luta: nada se perde
const tot="JSON.stringify([H.j.pocoes.slice().sort(),H.j.bag,H.j.primos,H.j.pesc,H.j.elx,H.j.sang])";const a=await ev(tot);await ev("window.X=M.veste(H.j);X.pocoes.pop();X.bag.refl++;M.despe(X);0");console.log('luta:',a,'\n  volta:',await ev(tot),await est());
// recarrega: continua igual
const s=await est();await ev('salvaJ();0');await p.reload();await W(500);console.log('recarregou',s,await ev("pegaJ();JSON.stringify([H.j.lv,M.totB(H.j),H.j.lc,H.j.ce,H.j.mi,H.j.cam])"));
console.log(pre,n,'erros',er);await b.close()})().catch(e=>{console.log('FALHA',e.message.slice(0,500));process.exit(1)})
