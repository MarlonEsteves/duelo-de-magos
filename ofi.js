// regras do ofício: conservação de valor, custo, bag/depósito, venda
const M=require('/home/user/duelo/regras.js'),R=n=>Math.floor(Math.random()*n);let n=0,mau=0;const ok=(c,m)=>{n++;if(!c&&mau++<8)console.log('MAU',m)};
const ks=[...Object.keys(M.EQP).filter((_,i)=>i%7===0),...M.CAJADOS.slice(0,4),'escudo','refl','primo'];
const rico=()=>{const j=M.jornada();j.moedas=1e6;j.ce=[1e4,1e4,1e4,1e4];return j},val=(j,k)=>M.EQP[k]?M.valeG(j.eq[k]||0)+(j.eqp[k]||0):M.FCG[k]?M.valeG(j.caj[k]||0)+(j.ped[k]||0):M.valeG(j.mel[k])+M.temE(j,k);
const faz=(j,k)=>M.EQP[k]?M.melhoraQ(j,k):M.FCG[k]?M.podeJ(j,k)&&M.forjaJ(j,k):M.melhoraE(j,k),gr=(j,k)=>M.grauF(j,k);
for(const k of ks)for(let g=2;g<=12;g++){for(const d of[0,-1]){const j=rico(),q=2**(g-1)+d;if(M.EQP[k])M.ganhaQ(j,k,q);else if(M.FCG[k])j.ped[k]=q;else{const v=q-M.valeG(j.mel[k]);if(k==='primo')j.primos=v;else j.bag[k]=v}const a=val(j,k);while(faz(j,k));ok(gr(j,k)===g+d,k+' '+q+' cópias deram '+gr(j,k)+' e não '+(g+d));ok(val(j,k)===a,k+' valor mudou')}}
// sem moeda ou sem cristal não faz, e não gasta nada
for(const k of ks){const j=rico();if(M.EQP[k])M.ganhaQ(j,k,4);else if(M.FCG[k]){j.ped[k]=4;M.forjaJ(j,k)}else{j.mel[k]=1;j.bag[k]=4;j.primos=4}const p=M.pagaF(j,k);for(const f of[()=>j.moedas=p.m-1,()=>{j.moedas=p.m;j.ce[p.e]=p.c-1}]){f();const s=JSON.stringify(j);ok(!faz(j,k)&&JSON.stringify(j)===s,k+' fez sem pagar')}j.ce[p.e]=p.c;ok(faz(j,k)&&j.moedas===0&&j.ce[p.e]===0,k+' cobrou errado')}
// ações ao acaso: valor total (na mão + à venda) não muda, uso e guardado nunca juntos
const V=[...ks.filter(k=>M.itemV(k)),...M.VENDA];for(let t=0;t<3000;t++){let j=rico();for(const k of ks)if(M.EQP[k])M.ganhaQ(j,k,1+R(9));else if(M.FCG[k]){j.ped[k]=1+R(9);while(R(3)&&M.forjaJ(j,k));}
 j.pocoes=[M.CURA1,M.CURA2,M.CURA2];j.sang=2;j.pesc=5;j.rac=4;j.bag={escudo:3,refl:2,trans:1};j.primos=2;
 const tot=k=>(M.EQP[k]||M.FCG[k]?val(j,k):M.qtdV(j,k))+j.loja.filter(x=>x.k===k).reduce((a,x)=>a+(x.g?M.valeG(x.g):x.q),0),uk=[...new Set(V)].filter(k=>!['e0','e1','e2','e3','escudo','refl','primo'].includes(k)),a=uk.map(tot);
 for(let i=0;i<25;i++){const k=uk[R(uk.length)],it=M.EQP[k]||M.FCG[k];switch(R(6)){case 0:it&&faz(j,k);break;case 1:it&&M.guardaU(j,k);break;case 2:it&&M.pegaU(j,k);break;case 3:it&&(M.EQP[k]?M.usaQ(j,k):M.usaJ(j,k));break;case 4:{const g=it&&R(2)?gr(j,k):undefined;M.anuncia(j,'i'+i,k,1,5,g||undefined);break}case 5:if(j.loja.length)M.retira(j,j.loja[R(j.loja.length)].i)}
  if(!R(5))j=M.jornada(JSON.parse(JSON.stringify(j)));for(const k of ks)if(j.gu[k]&&(M.emUso(j,k)||!(M.EQP[k]?j.eq:j.caj)[k]))ok(0,'guardado e em uso ou inexistente '+k);if(j.arma)ok(j.caj[j.arma]>0,'arma sem cajado');for(const s in j.us)ok(j.eq[j.us[s]]>0,'veste o que não tem')}
 uk.forEach((k,i)=>ok(tot(k)===a[i],`${k} ${a[i]} -> ${tot(k)}`));M.veste(j)}
console.log('ofício',n,'testes',mau,'erradas');const T=[2,5,6,10,11,15,16].map(g=>GR(g)+': '+2**(g-1));function GR(g){return g>15?'EX':M.CLN[M.classeR(g)]+M.nivelR(g)}console.log('cópias para',T.join(', '))
