require('/home/user/padaria/motor.js');const M=Motor;let ruim={},n=0;const d1={};
for(let i=0;i<20000;i++){const R=M.novo('r'+i).rot;if(R.length!==30||new Set(R).size!==30||R.includes(undefined))throw 'roteiro '+i;R.forEach((e,k)=>{if(e!==M.RUMO&&(k+1<e.de||k+1>e.ate)){n++;ruim[e.t]=(ruim[e.t]||0)+1}});d1[R[0].t]=(d1[R[0].t]||0)+1}
console.log('fora da janela',n,ruim,d1);
