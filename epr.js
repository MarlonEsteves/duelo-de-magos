const M=require('/home/user/duelo/regras.js');let n=0,bad=0;const V=(k,a,b)=>{n++;if(JSON.stringify(a)!==JSON.stringify(b)){bad++;console.log('ERRADO',k,a,b)}},R=x=>Math.random()*x|0;
const N=(o={})=>Object.assign(M.mago(),{cam:'necromante',level:4,atk:[9,9,9,9],vida:500,max:500},o);
// sorte 25% e 25%
let c=0,v=0;for(let i=0;i<40000;i++){const X=N();c+=M.comecaEp(X);X.epv=1;v+=M.feriEp(X,5)===2}console.log('cobre',(c/400).toFixed(1)+'%','volta',(v/400).toFixed(1)+'%');
for(let t=0;t<30000;t++){const A=N({primo:R(2)>0,refl:R(2)>0,cour:R(3)*20,vida:200+R(300)}),B=Object.assign(M.mago(),{cam:M.CAMINHOS?.[R(M.CAMINHOS.length)]||'bruxo',level:4,atk:[9,9,20,9],vida:500,max:500,arma:[null,...M.CAJADOS][R(1+M.CAJADOS.length)],nl:2});if(B.cam==='necromante')B.cam='bruxo';
 A.epc=1;A.epq=[.9,.9,.9];A.epv=30+R(71);let morto=0;for(let i=0;i<3&&A.vida>0&&B.vida>0;i++){const a0={v:A.vida,p:A.primo,r:A.refl,c:A.cour,e:A.epv,m:A.epm},r=M.aplica(1+R(6),R(5),R(5),A,B);
  if(!a0.m){V('vida intacta',A.vida>=a0.v,true);V('escudos',[A.primo,A.refl,A.cour],[a0.p,a0.r,a0.c]);V('vida do espectro',A.epv,Math.max(0,a0.e-r.epd_eu));V('soma',r.epd_eu,r.eu+(r.mal_eu||0)+(r.nec_eu||0)+(r.rep.ele||0)+(r.man.ele?.e===1?r.man.ele.v:0)+(r.volta.eu||0));if(A.epm)V('caiu',[r.epz_eu,A.epc],[1,0])}else V('sem ataque',r.nec_ele,undefined)}}
{const X=N();for(let k=1;k<5;k++){X.epq=[.1];V('volta '+k,[M.feriEp(X,999),X.epv,M.forcaEp(X)],[2,100,20+10*k])}X.epq=[.3];V('caiu',[M.feriEp(X,999),M.forcaEp(X),M.comecaEp(X,()=>0)],[1,0,0])}
{const X=N({epc:1,epq:[.9],primo:true}),mo=M.monstro(1,0,7),r=M.golpeia(3,1,mo,X,60);V('monstro',[r.leva,r.epl>0,X.primo],[0,true,true])}
console.log('testes',n,'errados',bad);
