// liga o sacrifício do computador nas simulações
module.exports=M=>{const es=M.especial,ap=M.aplica;M.especial=function(X,O,v,m,mo,rod,n,...r){const z=es.call(this,X,O,v,m,mo,rod,n,...r);if(!mo){X._s=this.sacSo(X,O,v,z.m,n);X._i=0}else X._s=-1;return z};
M.aplica=function(v,a,b,A,B,...r){for(const X of[A,B]){if(X._i!==undefined&&X._i++===X._s)this.sacrifica(X)}return ap.call(this,v,a,b,A,B,...r)}};
