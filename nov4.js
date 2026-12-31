const M=require('./nov2.js'),P=eval('('+process.env.P+')');const ap=M.aplica;
M.aplica=function(v,a,b,A,B,...r){const i=A.pos==null?0:A.pos+1,q=ap.call(this,v,a,b,A,B,...r);for(const[X,O,k]of[[A,B,'ele'],[B,A,'eu']])if(X.cam==='nova'){if(i===0)X.eco=q[k]+(q['cou_'+k]||0);if(i===2&&X.eco&&X.vida>0&&O.vida>0){M.EC=M.EC||[0,0];const d=Math.ceil(X.eco*P.f);M.EC[0]+=d;M.EC[1]++;this.tira(O,d);X.eco=0}}return q};
process.on('exit',()=>console.log(process.env.NM,'eco médio',(M.EC[0]/M.EC[1]).toFixed(0)));module.exports=M;
