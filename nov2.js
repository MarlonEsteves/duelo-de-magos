const M=require('./nov.js');const Z=[];const cs=M.camSo;M.camSo=function(X,...a){const r=cs.call(this,X,...a);if(X.tr)Z.push(X);return r};
if(process.env.VD)M.VIDA=Math.round(M.VIDA*process.env.VD);
process.on('exit',()=>{const T={};for(const X of Z){const k=X.r0<=3?'1 ate 3':X.r0<=5?'2 4-5':X.r0<=7?'3 6-7':X.r0<=9?'4 8-9':'5 10+';const t=T[k]=T[k]||[0,0];t[1]++;t[0]+=X.vida>0}console.log(process.env.NM,'| rodadas com a classe:',Object.keys(T).sort().map(k=>k.slice(2)+': '+(100*T[k][0]/T[k][1]).toFixed(0)+'% ('+T[k][1]+')').join('  '))});module.exports=M;
