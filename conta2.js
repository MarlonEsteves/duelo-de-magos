const M=require('/home/user/duelo/regras.js');const N=['Água','Fogo','Ar','Terra'];
// você investe em Terra (+8) com manto de Ar (4); ele investe em Fogo (+8) com manto de Terra (5). Dado 5
const mk=()=>{const A=M.mago(),B=M.mago();A.atk=[0,0,0,8];A.def=[0,0,4,0];B.atk=[0,8,0,0];B.def=[0,0,0,5];return[A,B]};
for(const[a,b]of[[3,1],[3,0],[3,2],[1,2],[0,1],[2,1]]){const[A,B]=mk(),r=M.choque1(5,a,b,A,B),va=[A.vida,B.vida],z=M.aplica(5,a,b,A,B,0,0);console.log('você',N[a],'x ele',N[b],'| ele perde',r.ele,'você perde',r.eu,'| de verdade',va[1]-B.vida,va[0]-A.vida,'absorveu',JSON.stringify(z.abs))}
