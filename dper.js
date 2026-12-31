const ZD={};let tpD;{const o=M.dragao;M.dragao=function(t,A,B){tpD=t;return o.call(this,t,A,B)}}
const mk=(X)=>{const z=ZD[tpD]=ZD[tpD]||[0,0,0,0];return z};
{const o=M.pagaDragao;M.pagaDragao=function(A,B,mo,...r){const z=mk();z[0]++;z[1]++;z[2]+=(A.vida/A.max+B.vida/B.max)/2;return o.call(this,A,B,mo,...r)}}
{const o=M.perdeDragao;M.perdeDragao=function(...r){const z=mk();z[1]++;return o.apply(this,r)}}
process.on('exit',()=>require('fs').appendFileSync('dg_out.txt',process.env.NM+' '+Object.entries(ZD).map(([k,z])=>`${k}: vencem ${(100*z[0]/z[1]).toFixed(0)}% sobra ${(100*z[2]/z[0]).toFixed(0)}% de vida n${z[1]}`).join(' | ')+'\n'));
