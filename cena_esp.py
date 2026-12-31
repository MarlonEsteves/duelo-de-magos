# espírito do Xamã desenhado atrás do mago (parte de antigas/cena_antes/cena.js)
t=open('antigas/cena_antes/cena.js').read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
r("uniform vec2 Al2;\n","""uniform vec2 Al2;uniform sampler2D Sa,Sb;uniform vec4 Ea,Eb;uniform vec4 Ez;
// espírito: grande, translúcido, ondulando como fumaça; some para baixo e nas pontas
vec3 espi(vec3 b,sampler2D M,vec4 P,float pr,float fo,vec2 s){if(P.z<=0.)return b;float y=(P.y-s.y)/P.z;vec2 u=vec2((s.x-P.x)*P.w/(P.z*pr)+.5,1.-y);float k=1.-u.y;u.x+=sin(u.y*9.+T*1.3+P.x)*.012*(.3+u.y);u.y+=sin(u.x*7.-T*1.1)*.009;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)return b;Lz=0.;vec4 c=texture(M,u);float n=fb(vec2(u.x*5.+T*.12,u.y*5.+T*.22));float a=fo*(.72+.28*n)*smoothstep(0.,.22,k);a*=.93+.07*sin(T*1.7+P.x);vec3 q=c.rgb*a*1.06;return b*(1.-c.a*a*.94)+q;}
""")
r("{b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pb,Rb),.9));vec3 u=aura(s,Av,Ad);","{b=espi(b,Sb,Eb,Ez.y,Ez.w,s);b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pb,Rb),.9));vec3 u=aura(s,Av,Ad);")
r("{b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pa,Ra),.9));vec3 u=aura(s,Au,Ac);","{b=espi(b,Sa,Ea,Ez.x,Ez.z,s);b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pa,Ra),.9));vec3 u=aura(s,Au,Ac);")
r(" {const x=est.al;if(!x)"," {const z=[0,0,0,0];[['eu','Ea','Sa',11],['ele','Eb','Sb',12]].forEach(([q,U1,S1,n],i)=>{const e=Fe[q],k=e&&tex[e.img+'.webp'];gl.activeTexture(gl.TEXTURE0+n);gl.bindTexture(gl.TEXTURE_2D,(k||Vazio()).t);gl.uniform1i(u(S1),n);if(!k){gl.uniform4f(u(U1),0,0,0,1);z[i]=1;return}const x=est[q],p=caixa(q);z[i]=k.p;z[i+2]=e.fo;gl.uniform4f(u(U1),p[0],p[1],p[2],q==='eu'?1:-1)});gl.uniform4fv(u('Ez'),z)}\n {const x=est.al;if(!x)")
r("function pintaCena(){","""const Fe={eu:null,ele:null},caixa=q=>{const x=est[q],e=Fe[q],h=x.h*e.t;return[x.x+(q==='eu'?1:-1)*x.h*e.dx+e.vx,x.y+x.h*e.dy+e.vy,h]};
function pintaCena(){""")
r(" desloca(q,dx,dy,s){"," // espírito atrás do mago: o que mostrar e onde ele está na tela\n espirito(q,o){if(!o)Fe[q]=null;else{const e=Fe[q];Fe[q]={vx:0,vy:0,fo:.9,...o};if(e&&e.img===o.img){Fe[q].vx=e.vx;Fe[q].vy=e.vy}carrega(o.img+'.webp').then(roda,()=>{})}roda()},\n espVai(q,vx,vy,fo=.9){if(Fe[q])Object.assign(Fe[q],{vx,vy,fo});roda()},\n espCaixa(q){if(!est||!Fe[q]||!cv)return null;const p=caixa(q),v=vista(cv.clientWidth,cv.clientHeight),f=cv.clientWidth/v[2];return[(p[0]-v[0])*f,(p[1]-v[1])*f,p[2]*f]},\n desloca(q,dx,dy,s){")
open('/home/user/duelo/cena.js','w').write(t)
