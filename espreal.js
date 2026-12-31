// sorteia o espectro como a tela faz: por rodada no duelo, por leva no monstro e no dragão
module.exports=M=>{const S={rod:0,cob:0,mor:0,vol:0};const ap=M.aplica,go=M.golpeia,so=M.sofre,fe=M.feriEp,co=M.comecaEp;
M.comecaEp=function(X,f){const r=co.call(this,X,f);if(this.temEp(X)){S.rod++;S.cob+=r}return r};M.feriEp=function(X,d){const z=fe.call(this,X,d);S.mor+=z>0;S.vol+=z===2;return z};
M.aplica=function(v,a,b,A,B,...z){for(const X of[A,B])if(X.pos==null)this.comecaEp(X);return ap.call(this,v,a,b,A,B,...z)};
M.golpeia=function(v,e,mo,X,f,c){if(!X.pos)this.comecaEp(X);const r=go.call(this,v,e,mo,X,f,c);if(r.epl)this.feriEp(X,r.epl);return r};
M.sofre=function(X,f){if(!X.pos)this.comecaEp(X);const r=so.call(this,X,f);if(r.epl)this.feriEp(X,r.epl);return r};process.on('exit',()=>console.log('ESP',JSON.stringify(S)))};
