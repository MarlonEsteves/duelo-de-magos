const M=require('./nov2.js'),P=eval('('+process.env.P+')');const e=M.extra;M.extra=function(A){return e.call(this,A)+(A.cam==='nova'?P.b0||0:0)};module.exports=M;
