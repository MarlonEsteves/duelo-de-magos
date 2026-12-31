const V=process.env.V,NN=+process.env.NN||3;let usos={r:0,mx:0,g:0};
if(V){const nb=['bufCl','bonCl','ataCl'].find(k=>M[k])||Object.keys(M).find(k=>typeof M[k]==='function'&&/case'cronomante':return Math.min/.test(M[k].toString()));
const b0=M[nb];M[nb]=function(X,...a){return b0.call(this,X,...a)+(this.alq(X)&&X.tr?(X.nfo||0)*this.XFO:0)};
const d0=M.defCl;M.defCl=function(X){return d0.call(this,X)+(this.alq(X)&&X.tr?(X.nca||0)*this.XCA:0)};
const s0=M.bebeSo;M.bebeSo=function(X,O){if(!X.tr||!this.alq(X)||!O||X.antesD)return s0.call(this,X,O);let g=0;X.bebeu=false;
 if(this.podeSang(X)&&X.max-X.vida>=this.SGM){g+=this.bebeS(X,this.forte(X),'atk');X.bebeu=false}
 if(V==='uma'||V==='duas'){const n=X.elx.fo,cura=()=>this.podeBeber(X)&&X.max-X.vida>=this.cu(this.qual(X),X);
 if(V==='duas'&&cura()){g+=this.bebe(X);X.bebeu=false}
 if(n&&(n>=NN||O.vida<=3*(35+10*n))&&!(V==='uma'&&cura()&&X.vida<X.max*.35)){if(V==='uma'){X.nfo=n;X.elx.fo=0;X.bebeu=true;return g}}
 const h=X.elx.fo;if(V==='uma')X.elx.fo=0;this.bebeElxSo(X,O);if(V==='uma')X.elx.fo=h;if(V==='uma'&&cura())g+=this.bebe(X);return g}
 while(this.podeBeber(X)&&X.max-X.vida>=this.cu(this.qual(X),X)){g+=this.bebe(X);X.bebeu=false}
 if(this.podeElx(X,'mu')&&(V==='sem'||O.vida<220)){this.bebeElx(X,'mu');X.bebeu=false}
 if(V==='sem'){for(const k of['fo','ca'])if(X.elx[k]){X.elx[k]--;X[k==='fo'?'nfo':'nca']=1}}
 else{const n=X.elx.fo;if(n&&(n>=NN||O.vida<=3*(35+10*n)||X.vida<90)){X.nfo=n;X.elx.fo=0;usos.mx=Math.max(usos.mx,n)}const c=X.elx.ca;if(c&&(c>=2||X.vida<150)){X.nca=c;X.elx.ca=0}}
 if(X.elx.es){this.bebeElx(X,'es',this.forte(this.visto(O)));X.bebeu=false}return g};
const f0=M.fimRodada;M.fimRodada=function(X,...a){X.nfo=X.nca=0;return f0.call(this,X,...a)}}
