// equilíbrio proposto (só quem tem jornada: história e torneio). C = números em teste
const C=Object.assign({dr:1.6,dg:.5,an:1.8,ec:.35,ev:1.5,g:1,ra:1,mt:.5,gu:1.15,gg:.4,cl:1,clg:.5,cx:1,al:1,cr:.4},JSON.parse(process.env.C||'{}'));
const G=X=>C.g&&X.jo?Math.max(1,M.vidaJ(X.jo.nj)/M.vidaJ(10)):1,rr=Math.round,GH=(X,c)=>1+(G(X)-1)*c;
const o={};for(const k of['tirM','forcaMt','forcaRa','forcaEp','vidaAn','comecaEp'])o[k]=M[k];
M.tirM=function(X,n){return rr(o.tirM.call(M,X,n)*G(X))};M.forcaMt=function(X,n){return rr(o.forcaMt.call(M,X,n)*GH(X,C.mt))};M.forcaRa=function(X){return rr(o.forcaRa.call(M,X)*G(X)*C.ra)};
M.forcaEp=function(X){return rr(o.forcaEp.call(M,X)*G(X))};M.vidaAn=function(X){return rr(o.vidaAn.call(M,X)*C.an)};
M.comecaEp=function(X,r){if(X.jo&&X.cam==='necromante'&&!X.epI){X.epI=1;X.epv=rr(100*G(X)*C.ev)}const s=M.EPCH;M.EPCH=C.ec;const z=o.comecaEp.call(M,X,r);M.EPCH=s;return z};
const fe=M.feriEp;M.feriEp=function(X,d){const z=fe.call(M,X,d);if(z===2&&X.jo)X.epv=rr(100*G(X)*C.ev);return z};
const rg=M.pcl;M.pcl=function(X,l){const v=rg.call(M,X,l);if(!X.jo)return v;return l===M.DRUC?rr(v*C.dr*GH(X,C.dg)):l===M.GUA?rr(v*C.gu*GH(X,C.gg)):l===M.CLC?rr(v*C.cl*GH(X,C.clg)):v};
const cu=M.curaL;M.curaL=function(X){const s=M.CLX;if(X.jo)M.CLX=rr(s*C.cx*GH(X,C.clg));const z=cu.call(M,X);M.CLX=s;return z};
const fc=M.forcaCl,dc=M.defCl,qa=X=>X.jo&&(X.cam==='alquimista')?GH(X,C.al):X.jo&&X.cam==='cronomante'?GH(X,C.cr):1;M.forcaCl=function(X){return rr(fc.call(M,X)*qa(X))};M.defCl=function(X){const v=dc.call(M,X);return X.cam==='alquimista'&&v>0?rr(v*qa(X)):v};
