const M=require('/home/user/duelo/regras.js');
const j=M.jornadaDe(12,'a');j.cam='xama';j.dom=[];let r=0;for(let k=0;k<200&&!r;k++)r=M.doma(j,{el:3,c:1,s:1,dom:1,nivel:2});console.log('doma',!!r,JSON.stringify(j.dom));
const j2=M.limpaJ?M.limpaJ(JSON.parse(JSON.stringify(j))):null;console.log('guarda',JSON.stringify(j2&&j2.dom));M.vb=[1,0,1,0,1,0,1,0,1,0,1,0];console.log(M.monstro(1,2,3).s,M.monstro(2,2,3).s);M.vb=null;console.log(M.monstro(1,2,3).s)
