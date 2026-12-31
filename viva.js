/* pinturas vivas: a mesma imagem, com água, folhas, nuvens e fumaça em movimento, e figuras recortadas por cima.
 máscara dupla: na metade esquerda água/balanço/nuvem, na direita fumaça/fogo/luz */
const VV=`attribute vec2 p;uniform vec4 Q;varying vec2 u;void main(){u=p;gl_Position=vec4((Q.xy+p*Q.zw)*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}`,
VF=`precision highp float;varying vec2 u;uniform sampler2D I,K;uniform vec4 C;uniform float T,G,P;uniform vec3 S,D;uniform vec2 O;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 fluxo(vec2 v,vec2 d,float r){float a=fract(T*r),b=fract(T*r+.5);return mix(texture2D(I,v-d*(a-.5)).rgb,texture2D(I,v-d*(b-.5)).rgb,abs(a*2.-1.));}
void main(){vec2 v=C.xy+u*C.zw;vec3 a=texture2D(K,vec2(v.x*.5,v.y)).rgb,b=texture2D(K,vec2(.5+v.x*.5,v.y)).rgb;vec2 q=v;
 float vento=sin(T*1.15+v.x*7.)*.6+sin(T*2.1+v.x*17.+v.y*9.)*.4;q.x+=a.g*vento*.0085;q.y+=a.g*sin(T*1.7+v.x*13.)*.0018;
 q.x+=a.r*(sin(v.y*170.+T*2.6)*.0026+sin(v.y*61.-T*1.7+v.x*20.)*.0026);q.y+=a.r*sin(v.x*70.+T*2.)*.0016;
 vec3 c=texture2D(I,q).rgb;
 if(a.b>.02)c=mix(c,fluxo(v+vec2(0.,(n(v*9.+T*.1)-.5)*.006),vec2(-.045,.003),.055),a.b);
 if(b.r>.02)c=mix(c,fluxo(v+vec2((n(vec2(v.x*22.,v.y*22.+T*1.2))-.5)*.02,0.),vec2(.006,.05),.16),b.r);
 if(b.g>.02){float f=n(vec2(v.x*30.,v.y*24.+T*4.5));c+=b.g*vec3(1.,.5,.13)*(f-.3)*.85;}
 float br=n(vec2(v.x*34.+T*.35,v.y*150.-T*1.6))*n(vec2(v.x*52.-T*.5,v.y*210.+T));c+=a.r*vec3(.9,1.,1.)*smoothstep(.42,.72,br)*.55;
 c+=b.b*vec3(1.,.86,.55)*(.10+.09*sin(T*.7+v.x*8.)+.05*sin(T*1.9));
 float w=C.w/C.z*D.z;for(int i=0;i<18;i++){float k=float(i),s=.3+h(vec2(k,3.));vec2 o=vec2(fract(h(vec2(k,1.))+T*.012*s*D.x+sin(T*s*.7+k)*.02),fract(h(vec2(k,2.))+T*.03*s*D.y));vec2 d=(u-o)*vec2(1.,w);c+=S*exp(-dot(d,d)*26000./(1.+s))*(.45+.55*sin(T*s*2.+k*4.));}
 c+=vec3(1.,.82,.45)*G*exp(-dot((v-O)*vec2(1.,1.5),(v-O)*vec2(1.,1.5))*(60./(1.+G*2.)))*1.3;
 gl_FragColor=vec4(c*P,1.);}`,
VS=`precision highp float;varying vec2 u;uniform sampler2D I;uniform float T,A,F,P;uniform vec2 B;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){vec2 q=u;if(F>2.5){vec2 d=(u-.5)*2.;float m=smoothstep(1.,.15,length(d)),a=n(u*vec2(5.,3.)+vec2(T*.35,-T*.12))*.6+n(u*vec2(11.,7.)+vec2(-T*.3,-T*.25))*.4;a=smoothstep(.12,.75,a*m+m*.28)*m*A;gl_FragColor=vec4(vec3(.93,.97,1.)*P,1.)*a;return;}
 if(F>.5&&F<1.5){float w=abs(q.x-B.x)/max(B.x,1.-B.x);q.y+=(sin(T*2.7)*.13+.03)*pow(w,1.5);q.x=B.x+(q.x-B.x)*(1.+.05*cos(T*2.7)*w);}
 if(F>1.5){float w=smoothstep(.2,.7,q.y)*smoothstep(.8,.7,q.y);q.x+=sin(T*3.5+q.y*5.)*.02*w;}
 if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)discard;vec4 c=texture2D(I,q);gl_FragColor=vec4(c.rgb*P,1.)*c.a*A;}`;
let cenaV=null;
function paraViva(){if(!cenaV)return;cenaV.fim=1;cancelAnimationFrame(cenaV.r);cenaV.g?.getExtension('WEBGL_lose_context')?.loseContext();cenaV=null}
// c = {img, sp:[{img,tipo,eixo,em(t)->[x,y,altura,alfa]}], cam(t)->[x,y,zoom], po:cor e rumo dos pontinhos, luz(t)}
async function viva(cv,c){paraViva();if(calmo||!temPlaca())return false;const g=cv.getContext('webgl',{alpha:false,antialias:false});if(!g)return false;const eu=cenaV={g,fim:0};
 const pg=(v,f)=>{const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]]){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.warn(g.getShaderInfoLog(o));g.attachShader(p,o)}g.bindAttribLocation(p,0,'p');g.linkProgram(p);const m={};return{p,u:n=>m[n]??=g.getUniformLocation(p,n)}},
 tx=n=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{if(eu.fim)return no();const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);ok({t,r:i.width/i.height})};i.onerror=no;i.src=`arte/${n}.webp`});
 let I,K,sp;try{[I,K,...sp]=await Promise.all([tx(c.img),tx(c.img+'v'),...(c.sp||[]).map(s=>s.nevoa?{r:s.nevoa}:tx(s.img))])}catch(e){return false}if(eu.fim)return false;
 const F=pg(VV,VF),B=pg(VV,VS),bf=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,bf);g.bufferData(g.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);
 const t0=performance.now();const quadro=()=>{if(eu.fim||!cv.isConnected){if(cenaV===eu)paraViva();return}eu.r=requestAnimationFrame(quadro);const t=(performance.now()-t0)/1000,d=Math.min(devicePixelRatio||1,2),W=Math.round(cv.clientWidth*d),H=Math.round(cv.clientHeight*d);if(!W||!H)return;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}g.viewport(0,0,W,H);
  const[cx,cy,z]=c.cam(t),a=W/H,sx=Math.min(1,a/I.r)/z,sy=Math.min(1,I.r/a)/z,x0=Math.min(1-sx,Math.max(0,cx-sx/2)),y0=Math.min(1-sy,Math.max(0,cy-sy/2)),P=Math.min(1,t/.9);
  g.disable(g.BLEND);g.useProgram(F.p);g.uniform4f(F.u('Q'),0,0,1,1);g.uniform4f(F.u('C'),x0,y0,sx,sy);g.uniform1f(F.u('T'),t+20);g.uniform1f(F.u('P'),P);g.uniform1f(F.u('G'),c.luz?Math.max(0,c.luz(t)):0);g.uniform2f(F.u('O'),...(c.foco||[.535,.485]));g.uniform3f(F.u('S'),...c.po[0]);g.uniform3f(F.u('D'),...c.po[1],1/I.r);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,K.t);g.uniform1i(F.u('K'),1);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,I.t);g.uniform1i(F.u('I'),0);g.drawArrays(g.TRIANGLE_STRIP,0,4);
  g.enable(g.BLEND);g.useProgram(B.p);(c.sp||[]).forEach((s,i)=>{const[x,y,h,al,vi=1]=s.em(t),w=h*sp[i].r/I.r;if(al<=0)return;g.uniform4f(B.u('Q'),(x-vi*w*s.eixo[0]-x0)/sx,(y-h*s.eixo[1]-y0)/sy,vi*w/sx,h/sy);g.uniform1f(B.u('T'),t+(s.fase||0));g.uniform1f(B.u('A'),al);g.uniform1f(B.u('P'),P);g.uniform1f(B.u('F'),s.tipo);g.uniform2f(B.u('B'),...s.eixo);g.bindTexture(g.TEXTURE_2D,sp[i].t||I.t);g.drawArrays(g.TRIANGLE_STRIP,0,4)})};quadro();return true}
