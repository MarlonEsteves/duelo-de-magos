# teto: quem vence nunca toma mais do que causou; tetoc: a carga solta passa por cima; meia: perdeu no elemento = sempre metade
export TETO='const c1=M.choque1;M.choque1=function(v,a,b,A,B,ca=0,cb=0,vb=v){const r=c1.call(this,v,a,b,A,B,ca,cb,vb);if(r.g==="eu")r.eu=Math.min(r.eu,r.ele);if(r.g==="ele")r.ele=Math.min(r.ele,r.eu);return r}'
export TETOC='const c1=M.choque1;M.choque1=function(v,a,b,A,B,ca=0,cb=0,vb=v){const r=c1.call(this,v,a,b,A,B,ca,cb,vb);if(r.g==="eu")r.eu=Math.min(r.eu,r.ele+cb);if(r.g==="ele")r.ele=Math.min(r.ele,r.eu+ca);return r}'
export MEIA='M.fraco=function(v,c,e,A,B){if(A.fin)return 0;const t=this.bate(v,c,e,A,B),s=this.bate(v,0,e,A,B);return Math.ceil(s*.5-1e-9)+t-s}'
