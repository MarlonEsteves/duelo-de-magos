// cada item contra o que a descrição promete
const M=require('/home/user/duelo/regras.js');Math.random=()=>.5;let ok=0,ruim=[];const V=(n,a,b)=>{if(JSON.stringify(a)===JSON.stringify(b))ok++;else ruim.push([n,'saiu',a,'esperado',b])};
const X=(o={})=>{const m=M.mago();m.max=m.vida=300;for(const k in o)m[k]=typeof o[k]==='object'&&!Array.isArray(o[k])&&o[k]?{...m[k],...o[k]}:o[k];return m};
// 0 água > 1 fogo > 2 ar > 3 terra > 0. troca neutra: água contra ar = metade para os dois
const T=(a,b,A,B,v=4,o={})=>M.aplica(v,a,b,A,B,o.ca||0,o.cb||0,o.vb||v);
let A,B,r;
// roda dos elementos: os quatro pares, vencer soma 25, perder tira 25 (10 no elemento da classe)
for(let e=0;e<4;e++){A=X({atk:[30,30,30,30]});B=X({atk:[30,30,30,30]});r=T(e,(e+1)%4,A,B);V('vencer '+e,[r.ele,r.eu,B.vida,A.vida],[59,9,241,291]);A=X({atk:[30,30,30,30]});B=X({atk:[30,30,30,30]});r=T((e+1)%4,e,A,B);V('perder '+e,[r.ele,r.eu],[9,59]);
 A=X();B=X();r=T(e,e,A,B);V('empate '+e,[r.ele,r.eu],[2,2])}
A=X({cam:'druida',level:3,atk:[30,0,0,0]});B=X({atk:[0,0,0,30]});r=T(0,3,A,B);V('afinidade: perde só 10',r.ele,4+2+30-10);
// cajados
const N={};for(const k of M.CAJADOS)N[k]=[1,2,3,4].map(l=>M.FCAJ[k][l-1]+0);
for(let l=1;l<5;l++){const b=M.BCAJ[l],f=k=>M.FCAJ[k][l-1],c=(k,o={},ob={},v=4)=>{A=X({arma:k,nl:l,atk:[20,20,20,20],...o});B=X({atk:[20,20,20,20],...ob});r=T(0,1,A,B,v)};
 c('vampiro',{vida:100});V('vampiro '+l,[r.ele,r.roubo],[49+b,Math.ceil((49+b)*f('vampiro'))]);
 c('veneno');V('víbora '+l,[B.vf,B.veneno],[f('veneno'),3]);let q=B.vida;for(let i=0;i<4;i++)M.fimRodada(B);V('víbora 3 rodadas '+l,q-B.vida,3*f('veneno')-30);
 c('mercenario',{ouro:0},{ouro:50});V('mercenário '+l,[A.ouro,B.ouro,r.ele],[f('mercenario'),50-f('mercenario'),49+b+M.DUELM[l-1]]);
 c('perfurante',{},{cour:200});V('perfurante couraça '+l,B.vida<300&&r.ele,Math.round((49+b+f('perfurante'))*M.PFU[l-1]));
 c('perfurante',{},{primo:true});V('perfurante primordial '+l,r.ele,Math.round((49+b+f('perfurante'))*M.PFU[l-1]));
 c('critico',{},{},6);V('assassino 6 '+l,r.ele,51+b+Math.round((26+b)*(f('critico')-1)));c('critico',{},{},5);V('assassino 5 '+l,r.ele,50+b);
 c('furia',{vida:150});V('fúria '+l,r.ele,49+b+Math.floor(50/f('furia')));c('oculto');V('oculto '+l,r.ele,49+b+f('oculto'));
 A=X({arma:'cacador',nl:l,atk:[20,0,0,0]});r=M.golpeia(4,0,{el:0,vida:999},A,10);V('caçador monstro '+l,r.dano,Math.ceil((24+b)*f('cacador')))}
// escudos
A=X();B=X({cour:40,atk:[0,20,0,0]});A.atk[0]=10;r=T(0,1,A,B);V('couraça segura',[r.ele,r.cou_ele,B.cour,B.vida],[0,39,1,300]);r=T(0,1,A,B);V('couraça quebra e passa o resto',[r.ele,B.cour,B.vida],[38,0,262]);
A=X({atk:[10,0,0,0]});B=X({primos:1});M.ativa(B);r=T(0,1,A,B);V('primordial',[r.ele,r.pele,B.vida,B.primo],[0,39,300,false]);A=X({atk:[0,0,0,16]});B=X({primo:true});r=T(3,1,A,B);V('primordial deixa até 20',[r.ele,B.primo],[10,true]);
A=X({atk:[17,0,0,0]});B=X({refl:true});r=T(0,1,A,B);V('revide 50%',[r.ele,r.volta.eu,A.vida],[23,23,277]);
A=X({atk:[10,0,0,0]});B=X({pesc:9});M.montaEscudo(B,0);V('selo cala',[M.calado(A,B,0),M.calado(A,B,1)],[true,false]);
// poções
A=X({vida:100,pocoes:[30,60]});M.bebe(A,30);V('fôlego',A.vida,130);V('uma por rodada',M.bebe(A,60),0);M.fimRodada(A);M.bebe(A,60);V('vigor',A.vida,190);
A=X({vida:50,sang:1});M.bebeS(A,2,'atk');V('sangue',[A.vida,A.atk[2]],[250,10]);B=X();r=T(2,3,A,B);V('sangue +30',r.ele,4+30+10+25);M.fimRodada(A);V('sangue acaba',M.sgF(A),0);
A=X({cam:'alquimista',level:3,elx:{fo:2,ca:2,es:1,mu:1}});M.bebeElx(A,'fo');M.bebeElx(A,'fo');V('ataque soma',M.forcaCl(A),10);M.bebeElx(A,'ca');M.bebeElx(A,'ca');V('defesa soma',M.defCl(A),14);M.bebeElx(A,'es',0);V('cinco por rodada',[A.nb,A.bebeu],[5,true]);B=X({atk:[40,0,0,0]});r=T(1,0,A,B);V('proteção 30%',r.eu,Math.ceil((44-14+25)*.3));
A=X({cam:'alquimista',level:3,elx:{fo:0,ca:0,es:0,mu:1}});M.bebeElx(A,'mu');V('mutação',[M.forcaCl(A),M.defCl(A)],[13,-12]);for(let i=0;i<3;i++)M.fimRodada(A);V('mutação 3 rodadas',M.forcaCl(A),0);
// classes
for(let i=0;i<4;i++){const L=3+i,d=L-1;A=X({cam:'feiticeiro',level:L});B=X();r=T(0,1,A,B);V('feiticeiro '+L,r.ele,4+d+25+M.FEIA[i]);A=X({cam:'feiticeiro',level:L});M.sacrifica(A);V('sacrifício custo',300-A.vida,60);r=T(0,1,A,X());V('sacrifício',r.ele,4+d+25+M.FEIA[i]+30);
 B=X({cam:'guardiao',level:L});A=X({atk:[40,0,0,0]});r=T(0,1,A,B);V('guardião '+L,r.ele,69-M.GUA[i]);A=X({cam:'arcanista',level:L});B=X();const g=[0,1,2].map(()=>T(0,1,A,B).ele);V('arcanista '+L,g,[29+d,29+d,29+d+M.ARC3[i]]);
 A=X({cam:'druida',level:L,vida:100});V('druida cura '+L,M.fimRodada(A).cu,M.DRUC[i]);A=X({cam:'necromante',level:L});B=X();for(let k=0;k<3;k++)r=T(0,1,A,B);V('necromante '+L,r.nec_ele,20);
 A=X({cam:'bruxo',level:L});B=X();T(0,1,A,B);T(0,1,A,B);V('bruxo marcas '+L,B.mrc,2);A.est=1;r=T(0,1,A,B);B.vida=3000;V('bruxo estouro '+L,[r.mal_ele,B.mrc,A.est],[45,0,0]);for(let k=0;k<9;k++)T(0,1,A,B);V('bruxo limite',B.mrc,6)}
A=X({cam:'cronomante',level:3});V('cronomante',[0,1,2,3].map(()=>{const f=M.forcaCl(A);M.fimRodada(A);return f}),[4,7,10,13]);A=X({cam:'druida',vida:40});A.max=300;B=X({atk:[99,0,0,0]});r=T(1,0,A,B);V('druida segunda chance',[A.vida,r.vive.eu],[1,true]);r=T(1,0,A,B);V('druida cai na segunda',A.vida,0);A=X({cam:'alquimista',level:3,atk:[0,20,0,0]});V('alquimista mesma força',[0,1,2,3].map(e=>M.forca(A,e)),[20,20,20,20]);
// xamã
const an=(e,a,b,o={})=>{A=X({cam:'xama',level:3,pel:1,esp:e,pos:0,atk:[30,30,30,30],...o});B=X({atk:[30,30,30,30]});return T(a,b,A,B)};A=X({cam:'xama',vida:10});A.max=210;B=X({atk:[50,0,0,0]});T(1,0,A,B);V('xamã volta',[A.pel,A.vida,A.max],[1,270,270]);
r=an(1,1,0);V('lobo',r.ele,4+2+30+10);r=an(3,3,2);V('urso',r.eu,34);r=an(2,2,1,{pos:null});V('águia primeiro',r.eu,0);r=T(2,1,A,B);V('águia segundo',r.eu,59);r=an(0,0,3);r=T(0,1,A,B);V('anaconda',r.eu,Math.ceil(9/2));
// manto
const mt=(e,n,o={})=>{const d=[0,0,0,0];d[e]=n;A=X({def:d,vida:200,...o});B=X();const l=[];for(let i=0;i<2;i++)l.push(T(1,1,A,B).man.eu||null);return l};[4,10,18,30].forEach((n,i)=>{V('manto água '+n,mt(0,n),[null,{e:0,v:M.MPO[0][i]}]);V('manto fogo '+n,[mt(1,n)[1].v,300-B.vida],[M.MPO[1][i],M.MPO[1][i]+4]);mt(2,n);r=T(0,1,A,B);V('manto ar '+n,r.rep.eu,Math.max(1,Math.round(29*M.MPO[2][i])));mt(3,n);r=T(1,0,A,B);V('manto terra '+n,r.eu,Math.ceil(29*(1-M.MPO[3][i])))});
A=X();B=X();M.vigia(Object.assign(A,{def:[5,0,0,0]}));V('manto: +3 de vida por cristal',A.max,315);
// carga, cristal, nível do elemento, mestre
A=X({cargas:[6,5],atk:[10,0,0,0]});V('com duas cargas não solta',[M.gasta(A,0),A.cargas.length],[0,2]);A=X({cargas:[6,5,4],atk:[10,0,0,0]});const ca=M.gasta(A,0);V('carga soma dado e cristais, e 40% a mais com as três',ca,Math.round(1.4*((6+10)+(5+10)+(4+10))));B=X();r=T(0,1,A,B,4,{ca});V('soltar carga',r.ele,14+25+ca);r=T(4,1,X(),X());V('carregar: não bate e leva inteiro',[r.ele,r.eu],[0,4]);
A=X({nv:[3,3,3,3],vida:100});B=X();r=T(0,1,A,B);V('mestre água',r.cura,3);T(1,2,A,B);V('mestre fogo',B.queima,3);T(3,0,A,B);V('mestre terra',A.pedra,true);r=T(1,0,A,X({atk:[20,0,0,0]}));V('pedra: metade',r.eu,25);
A=X({nv:[3,0,0,0],vida:2});r=T(0,1,A,X({atk:[0,90,0,0]}));V('golpe fatal mata mesmo com Água',A.vida,0);
A=X({ouro:50});M.compra(A,{mina:5,v:15});V('veio',[A.ouro,A.renda],[35,M.RENDA+5]);M.compra(A,{escudo:true,v:20});V('comprar couraça',A.cour,40);A=X({esca:3});M.usaEsca(A,1,3);V('escamas dobro',A.solto[1],6);A=X({atk:[9,0,0,0],bag:{trans:1}});M.transmuta(A,0,2);V('transmutar',A.atk,[0,0,9,0]);
// contra monstro
const mo=e=>({el:e,vida:999,dano:20});const c=(o,e,m,f=20,v=4)=>{A=X({atk:[20,20,20,20],...o});return M.golpeia(v,e,mo(m),A,f)};
r=c({},0,1);V('monstro dobro',[r.dano,r.leva],[48,10]);r=c({},1,0);V('monstro metade',[r.dano,r.leva],[12,40]);r=c({cour:15},0,0);V('monstro couraça',[r.leva,r.cou],[5,15]);r=c({primo:true},1,0);V('monstro primordial',[r.leva,r.bl],[0,true]);r=c({refl:true},0,0);V('monstro revide',[r.leva,r.volta],[10,10]);r=c({cam:'guardiao',level:3},0,0);V('monstro guardião',r.leva,8);r=c({pos:2,cam:'necromante',level:3},0,0);V("monstro necromante",r.dano,26+20);r=c({arma:'critico',nl:1},0,0,20,6);V('monstro assassino',r.dano,Math.ceil(29*1.6));r=c({ma:.6},0,0);V('monstro manto ar',[r.dano,r.rep],[38,14]);
console.log('certos',ok,'errados',ruim.length);ruim.forEach(x=>console.log(JSON.stringify(x)));
