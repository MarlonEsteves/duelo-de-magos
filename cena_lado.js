// Cena do duelo: pinturas iluminadas ao vivo pela placa gráfica. Coordenadas da cena: 400 de largura, y de -140 a 260 (chão), as mesmas do SVG por cima.
// Sem WebGL2 ou sem as imagens, Cena.ok fica falso e o jogo usa o desenho em SVG.
const Cena=(()=>{
const VS=`#version 300 es
in vec2 p;out vec2 q;void main(){q=p;gl_Position=vec4(p*2.-1.,0,1);}`;
const FS=`#version 300 es
precision highp float;in vec2 q;out vec4 O;
uniform vec2 R;uniform float T,L,Es;uniform vec4 V;uniform sampler2D F,A,B,Am,Bm,Ka,Kb;uniform vec4 Ha,Hb,Ja,Jb;
uniform vec4 Pa,Pb;uniform vec4 Ga,Gb;uniform vec2 Ta,Tb;uniform vec3 Ca,Cb;uniform vec4 Lu[4];uniform vec3 Lc[4];uniform vec4 Cl;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*no(p);p=p*2.03+17.;a*=.5;}return s;}
vec2 vo(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y),o=vec2(h1(i+g),h1(i+g+7.7))-f+g;float d=dot(o,o);if(d<a){b=a;a=d;}else if(d<b)b=d;}return vec2(sqrt(a),sqrt(b));}
// luzes da cena sobre um ponto s com normal n
vec3 luz(vec2 s,vec3 n,float k){vec3 c=vec3(0);for(int i=0;i<4;i++){if(Lu[i].w<.01)continue;vec3 d=vec3(Lu[i].xy-s,Lu[i].z);float r=length(d);c+=Lc[i]*Lu[i].w*max(0.,dot(n,d/r)*.75+.25)/(1.+r*r/k);}return c;}
// o elemento vivo dentro do manto. v = claro e escuro pintado das dobras; devolve cor e, em a, o quanto brilha sozinho
vec4 elem(int e,vec2 u,float v){float d=smoothstep(.02,.85,v);
 if(e==0){vec2 w=u*vec2(5.,6.);w.y-=T*.32;w+=vec2(fb(w+T*.25),fb(w-T*.2))*1.3;float c=1.-vo(w*1.5).x;c=pow(max(c,0.),5.);vec3 k=mix(vec3(.01,.07,.22),vec3(.06,.42,.85),d);k+=vec3(.45,.85,1.)*c*(.35+d*.9);k+=vec3(.8,.95,1.)*smoothstep(.72,1.,v)*.5;return vec4(k,.25+c*.4);}
 if(e==1){vec2 w=u*vec2(6.,4.);w.y+=T*1.15;float f=fb(w+fb(w*1.7+T*.4)*1.5);float g=f*.75+(1.-u.y)*.55+d*.25-.28;vec3 k=mix(vec3(.12,.012,.01),vec3(.85,.13,.02),smoothstep(.12,.5,g));k=mix(k,vec3(1.,.5,.06),smoothstep(.45,.74,g));k=mix(k,vec3(1.,.9,.5),smoothstep(.74,1.,g));return vec4(k*(.45+d*.8),.35+smoothstep(.35,.8,g)*.65);}
 if(e==2){vec2 w=u*vec2(3.2,5.5);float a=T*.5;w+=vec2(sin(w.y*1.4+a*2.),0.)*.55;float s=fb(vec2(w.x*1.2-a*1.6,w.y*3.+sin(w.x*2.+a)));float l=smoothstep(.5,.62,s)*smoothstep(.78,.6,s);vec3 k=mix(vec3(.1,.3,.31),vec3(.72,.95,.89),d);k+=vec3(.8,1.,.95)*l*.75;return vec4(k,.18+l*.55);}
 vec2 c=vo(u*vec2(7.,9.));float r=smoothstep(.03,.12,c.y-c.x),n=fb(u*24.);vec3 k=mix(vec3(.13,.08,.04),vec3(.72,.5,.25),d)*(.65+n*.7);k=mix(k,vec3(.3,.42,.14),smoothstep(.56,.7,fb(u*7.+3.))*.6*d);float p=.6+.4*sin(T*1.6+u.y*9.);vec3 g=vec3(1.,.62,.15)*p;return vec4(mix(g,k*(.55+.45*r),r),(1.-r)*.8);}
// cajado: pintura à parte, presa na mão. J: mão (x, altura), inclinação, tamanho; I: largura/altura, onde a mão segura, brilho do cristal, 1 se houver
vec4 caj(sampler2D K,vec4 J,vec4 I,vec2 p){if(I.w<.5)return vec4(0);vec2 d=p-J.xy;float c=cos(J.z),e=sin(J.z);d=vec2(c*d.x+e*d.y,-e*d.x+c*d.y)/J.w;vec2 k=vec2(d.x/I.x+.5,1.-(d.y+I.y));if(k.x<.01||k.x>.99||k.y<.005||k.y>.995)return vec4(0);return texture(K,k);}
vec4 fig(sampler2D X,sampler2D M,sampler2D K,vec4 J,vec4 I,vec4 P,vec4 G,vec2 E,vec3 ce,vec2 s,out float ag){
 // P: x, chão, altura, lado (1 olha para a direita). G: empurrão, clarão, respiro, inclinação
 ag=0.;vec2 l=vec2((s.x-P.x-G.x)*P.w,P.y-s.y);l.x-=l.y*G.w*.01;float H=P.z*(1.+.012*sin(T*1.7+P.x));vec2 u=vec2(l.x/(H*E.y)+.5,l.y/H);
 if(u.x<-.15||u.x>1.15||u.y<-.05||u.y>1.2)return vec4(0);
 float bx=1.-u.y,m0=texture(M,vec2(u.x,bx)).r,at=smoothstep(.62,.02,u.y);
 u.x+=(sin(T*1.5+u.y*7.+P.x)*.007+sin(T*2.3+u.y*12.)*.003)*at*(.35+m0);u.x+=sin(T*1.1+P.x)*.0035*u.y;
 vec2 t=vec2(u.x,bx);if(t.x<.002||t.x>.998||t.y<.002)t=vec2(0.);
 int e=int(E.x);vec4 c=texture(X,t);vec4 m=texture(M,t);if(t.y>.999)c.a=0.;
 float k=.012;vec2 pc=vec2((u.x-.5)*E.y,u.y);vec4 cj=caj(K,J,I,pc);vec3 n=normalize(vec3((texture(M,t-vec2(k,0)).g-texture(M,t+vec2(k,0)).g)*P.w,texture(M,t-vec2(0,k)).g-texture(M,t+vec2(0,k)).g,.55));n.xy+=vec2((texture(M,t-vec2(.004,0)).b-texture(M,t+vec2(.004,0)).b)*P.w,texture(M,t-vec2(0,.004)).b-texture(M,t+vec2(0,.004)).b)*.8;n=normalize(n);
 vec3 al=c.a>.01?c.rgb/c.a:vec3(0);float br=0.;
 if(m.r>.02){float v=m.b;vec4 f=e<0?vec4(mix(vec3(.07,.06,.12),vec3(.47,.43,.62),smoothstep(.02,.9,v)),0.):elem(e,vec2(u.x,u.y),v);al=mix(al,f.rgb,m.r);br=f.a*m.r;}
 vec3 am=L<.5?vec3(.6,.75,.92):L<1.5?vec3(1.,.8,.7):vec3(.85,.6,.62);vec3 o=al*(am*.92+luz(s,n,2600.)*1.15);o=mix(o,al*1.25,br*.75);
 float ri=pow(1.-clamp(n.z,0.,1.),2.)*max(0.,-n.y*.6+.5);o+=(L<.5?vec3(.35,.75,.9):L<1.5?vec3(1.,.6,.3):vec3(1.,.32,.15))*ri*.55;
 // contorno do elemento fora do corpo: labaredas, névoa, brisa
 float a=c.a;if(e>=0&&m.a<2.){float w=0.;for(int i=1;i<6;i++){float z=float(i)*.022;vec2 d=e==1?vec2((no(vec2(u.x*16.+float(i),u.y*9.-T*2.6))-.5)*.05,z*1.15):e==2?vec2(sin(T*1.5+u.y*9.+z*20.)*z*1.1,z*.25):vec2(sin(float(i)*2.4+T)*z*.55,cos(float(i)*2.4+T)*z*.5);vec2 y=t+d;if(y.y<1.&&y.x>0.&&y.x<1.)w=max(w,texture(M,y).r*(1.-float(i)/6.5));}
  w*=1.-a;float nz=fb(vec2(u.x*11.,u.y*8.-T*(e==1?2.1:.5)));if(e==1)w*=smoothstep(.28,.62,nz+w*.35);else w*=.45*nz;ag=w;vec3 kc=e==1?mix(vec3(.9,.14,.02),vec3(1.,.72,.2),w):ce;o=mix(kc*1.1,o,a);a=max(a,min(1.,w*(e==1?1.25:.8)));if(e==1)ag=w*.7;}
 if(cj.a>.01){vec3 kk=cj.rgb/cj.a,kn=normalize(vec3(dot(caj(K,J,I,pc-vec2(.004,0)).rgb-caj(K,J,I,pc+vec2(.004,0)).rgb,vec3(.53))*P.w,0.,.8));vec3 ko=kk*(am*.95+luz(s,kn,2600.)*.9);float mao=smoothstep(.043,.034,length((pc-J.xy)*vec2(1.,1.15)))*c.a;float ka=cj.a*(1.-mao);o=mix(o,ko,ka);a=max(a,ka);}
 o=mix(o,vec3(1.25),G.y*max(c.a,cj.a));return vec4(o,a);}
float vulto(sampler2D M,vec4 P,vec2 E,vec2 s){float y=(s.y-P.y+5.)/P.z*3.1;if(y<-.03||y>1.)return 0.;vec2 u=vec2((s.x-P.x-y*26.*P.w*-1.)*P.w/(P.z*E.y)+.5,1.-max(y,0.));if(u.x<0.||u.x>1.)return 0.;return texture(M,u).a*(1.-y*.75);}
void main(){vec2 s=vec2(V.x+q.x*V.z,V.y+(1.-q.y)*V.w);
 vec2 f=vec2((s.x)/400.,(s.y+140.)/400.);f=(f-.5)*.965+.5+Cl.xy*.006;
 vec3 b=texture(F,clamp(f,.001,.999)).rgb;
 // névoa e nuvens que andam, tremor de calor no vulcão
 float ch=smoothstep(196.,238.,s.y);if(L>1.5)b=texture(F,clamp(f+vec2(0,(no(vec2(f.x*40.,f.y*30.-T*2.))-.5)*.0035*(1.-ch)),.001,.999)).rgb;
 float ne=fb(vec2(s.x*.012+T*.05,s.y*.03-T*.01));b+=(L<.5?vec3(.25,.5,.55):L<1.5?vec3(.65,.38,.2):vec3(.5,.13,.06))*smoothstep(.42,.85,ne)*smoothstep(120.,205.,s.y)*.4;
 // chão recebe a luz das magias e a sombra dos magos
 vec3 g=luz(s,normalize(vec3(0,-.75,.66)),1700.);b*=.82+g*mix(.35,1.5,ch);b+=g*.05*ch;
 b*=1.-.62*max(vulto(Am,Pa,Ta,s),vulto(Bm,Pb,Tb,s));
 // círculo mágico no chão
 vec2 c=(s-vec2(200.,238.))/vec2(168.,15.);float r=length(c),an=atan(c.y,c.x);float w=fwidth(r)*1.3;float ri=smoothstep(w,0.,abs(r-1.)-.004)+smoothstep(w,0.,abs(r-.84)-.002)*.7+step(.86,r)*step(r,.98)*smoothstep(.55,.7,no(vec2(an*17.+T*.35,3.)))*.45;b+=(L<.5?vec3(.25,.95,.85):L<1.5?vec3(1.,.72,.25):vec3(1.,.3,.1))*ri*(.33+.14*sin(T*1.4)+Cl.w);
 float ga,gb;vec4 x=fig(A,Am,Ka,Ja,Ha,Pa,Ga,Ta,Ca,s,ga),y=fig(B,Bm,Kb,Jb,Hb,Pb,Gb,Tb,Cb,s,gb);b=mix(b,x.rgb,x.a)+Ca*ga*.6;b=mix(b,y.rgb,y.a)+Cb*gb*.6;
 // brilho no ar em volta de cada luz
 for(int i=0;i<4;i++)if(Lu[i].w>.01){float d=length(Lu[i].xy-s);b+=Lc[i]*Lu[i].w*(.17*exp(-d*d/900.)+.06*exp(-d*.028));}
 // partículas soltas no ar: vagalumes, poeira, brasas
 for(int i=0;i<16;i++){float k=float(i),v=.35+h1(vec2(k,1.))*.7;vec2 o=vec2(mod(h1(vec2(k,2.))*400.+sin(T*v+k)*22.+T*3.*v,400.),L>1.5?mod(260.-T*15.*v-k*37.,400.)-140.:150.+sin(T*v*.7+k*2.)*46.+h1(vec2(k,3.))*50.);float d=length(s-o);b+=(L<.5?vec3(.7,1.,.55):L<1.5?vec3(1.,.8,.45):vec3(1.,.42,.12))*exp(-d*d/2.2)*(.4+.6*sin(T*v*3.+k*5.));}
 b=mix(b,b*b*(3.-2.*b),.35);vec2 z=q-.5;b*=1.-.5*dot(z,z);b=mix(b,Lc[3],Cl.z);O=vec4(b,1);}`;
let gl,cv,pr,U={},tex={},ok=false,vivo=0,est=null,t0=performance.now(),raf=0,ul=0,res=1,mede=[],pronto={};
const lz=[[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[0,0,0,0,0,0,0]],G={eu:[0,0,0,0],ele:[0,0,0,0]},Al={eu:[0,0,0,0],ele:[0,0,0,0]};let clar=0,circ=0,treme=[0,0];
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)/255);
const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x};
function liga(){cv=document.createElement('canvas');gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl)return false;
 try{pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr))}catch(e){console.warn('cena',e.message);return false}
 gl.useProgram(pr);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();ok=false;document.dispatchEvent(new Event('cena'))});return true}
const u=n=>U[n]??(U[n]=gl.getUniformLocation(pr,n));
const carrega=n=>pronto[n]||(pronto[n]=new Promise((r,j)=>{const i=new Image();i.onload=()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!/m\.webp$/.test(n));gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);for(const w of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,w,gl.CLAMP_TO_EDGE);tex[n]={t,p:i.width/i.height};r()};i.onerror=j;i.src='arte/'+n}));
const nomes=e=>[`fundo${e.luta}.webp`,...['eu','ele'].flatMap(q=>[e[q].img+'.webp',e[q].img+'m.webp',(e[q].caj?.img||'caj0')+'.webp'])];
// região da cena que aparece: igual ao preserveAspectRatio do SVG (xMidYMax slice)
const vista=(w,h)=>{const s=Math.max(w/400,h/400);return[200-w/s/2,260-h/s,w/s,h/s]};
function pintaCena(){if(!ok||!est||!cv.isConnected)return;const w=cv.clientWidth,h=cv.clientHeight;if(!w||!h)return;const d=Math.min(devicePixelRatio||1,2)*res,W=Math.round(w*d),H=Math.round(h*d);if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}if(est.w!==w||est.hh!==h){est.w=w;est.hh=h;est.mede?.(w,h)}
 const N=nomes(est);if(N.some(n=>!tex[n]))return;const T=calmo?1.5:(performance.now()-t0)/1000;gl.viewport(0,0,W,H);N.forEach((n,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,tex[n].t)});gl.uniform1i(u('F'),0);gl.uniform1i(u('A'),1);gl.uniform1i(u('Am'),2);gl.uniform1i(u('Ka'),3);gl.uniform1i(u('B'),4);gl.uniform1i(u('Bm'),5);gl.uniform1i(u('Kb'),6);
 gl.uniform2f(u('R'),W,H);gl.uniform1f(u('T'),T%600);gl.uniform1f(u('L'),est.luta);gl.uniform4fv(u('V'),vista(w,h));
 for(const[q,P,GG,Ta,Ca,n]of[['eu','Pa','Ga','Ta','Ca',1],['ele','Pb','Gb','Tb','Cb',4]]){const x=est[q];gl.uniform4f(u(P),x.x,x.y,x.h,x.lado);gl.uniform4fv(u(GG),G[q]);{const c=x.caj;gl.uniform4fv(u(q==='eu'?'Ja':'Jb'),c?c.mao:[0,0,0,1]);gl.uniform4fv(u(q==='eu'?'Ha':'Hb'),c?[tex[c.img+'.webp'].p,c.pega,c.brilho||0,1]:[1,0,0,0])}gl.uniform2f(u(Ta),x.manto,tex[N[n]].p);gl.uniform3fv(u(Ca),x.manto<0?[0,0,0]:hex(['#2f9dff','#ff6a1f','#bff5e6','#e0a03c'][x.manto]))}
 // duas luzes fixas nos cajados, uma na magia que voa, uma no clarão do golpe
 const l=lz.map(z=>[...z]);for(const[i,q]of[[0,'eu'],[1,'ele']]){const x=est[q];l[i]=x.orbe?[x.orbe[0],x.orbe[1],26,(x.brilho||.5)*(1+.12*Math.sin(T*5+i*2)),...hex(x.cor)]:[0,0,1,0,0,0,0]}
 gl.uniform4fv(u('Lu'),new Float32Array(l.flatMap(z=>z.slice(0,4))));gl.uniform3fv(u('Lc'),new Float32Array(l.flatMap(z=>z.slice(4))));gl.uniform4f(u('Cl'),treme[0]+Math.sin(T*.25)*.6,treme[1],clar*.32,circ);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
function passo(){raf=0;if(!ok||!cv.isConnected||calmo||document.hidden)return;const n=performance.now(),mov=lz[2][3]>.01||lz[3][3]>.01||G.eu.some(x=>Math.abs(x)>.01)||G.ele.some(x=>Math.abs(x)>.01);
 if(mov||n-ul>30){const dt=Math.min(3,(n-ul)/16.7);if(ul&&n-ul<400){mede.push(n-ul);if(mede.length>40){mede.sort((a,b)=>a-b);const m=mede[20];if(m>42&&res>.45)res*=.8;mede=[]}}ul=n;for(const q of['eu','ele'])for(const i of[0,1,3])G[q][i]+=(Al[q][i]-G[q][i])*Math.min(1,.25*dt);for(const q of['eu','ele'])for(const i of[0,1,3])Al[q][i]*=Math.pow(.8,dt);clar*=Math.pow(.84,dt);circ*=Math.pow(.95,dt);lz[3][3]*=Math.pow(.88,dt);treme=treme.map(x=>-x*.78);pintaCena()}raf=requestAnimationFrame(passo)}
const roda=()=>{if(calmo)requestAnimationFrame(pintaCena);else if(!raf)raf=requestAnimationFrame(passo)};document.addEventListener('visibilitychange',roda);
return{get ok(){return ok},get res(){return res},
 async prepara(lista){if(!cv&&!liga())return false;try{await Promise.all(lista.map(carrega));ok=true}catch(e){ok=false}return ok},carrega,
 // põe a cena dentro da arena e atualiza quem está nela
 poe(onde,e){if(!ok)return;est=e;if(cv.parentNode!==onde){cv.className='gl';onde.prepend(cv)}Promise.all(nomes(e).map(carrega)).then(roda,()=>{});roda()},
 tela(x,y){const v=vista(cv.clientWidth,cv.clientHeight);return[v[0]+x/cv.clientWidth*v[2],v[1]+y/cv.clientHeight*v[3]]},
 magia(x,y,c,f){if(!ok)return;if(!f){lz[2][3]=0;return}const p=this.tela(x,y);lz[2]=[p[0],p[1],30,f,...hex(c)];roda()},
 golpe(q,x,y,c,d){if(!ok)return;const p=this.tela(x,y);lz[3]=[p[0],p[1],34,1.4+d*.09,...hex(c)];clar=Math.min(1,.3+d*.05);circ=.6;if(Al[q]){Al[q][0]=(q==='eu'?-1:1)*Math.min(34,9+d*2);Al[q][1]=.95;Al[q][3]=(q==='eu'?-1:-1)*Math.min(16,4+d)}treme=[Math.min(3,d*.25),Math.min(2,d*.15)];roda()},
 conjura(q){if(Al[q]){Al[q][3]=9;circ=.5}roda()}}})();
