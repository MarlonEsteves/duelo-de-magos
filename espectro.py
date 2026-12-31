# Necromante: em vez do espírito de uma criatura, o espectro de um mago morto, que aparece ao lado dele
import re
F='/home/user/duelo/index.html';t=open(F).read()
def r(a,b,n=1):
    global t;assert t.count(a)==n,(t.count(a),a[:150]);t=t.replace(a,b)
r("Traz de volta o espírito de uma criatura morta. Ele ataca junto","Invoca o espectro de um mago morto: o primeiro, além do dragão, a ter o poder do abismo. O espectro fica ao lado dele e ataca junto")
r("companhia: um espírito bate","companhia: o espectro de um mago morto bate")
r("O espírito ${q==='eu'?'que você trouxe':'do Necromante'} atacou","O espectro ${q==='eu'?'que você invocou':'do Necromante'} atacou")
r("'no golpe do espírito'","'no golpe do espectro'");r("O golpe do espírito vai","O golpe do espectro vai");r("O espírito bate mesmo quando","O espectro bate mesmo quando");r("O espírito cobra a conta","O espectro cobra a conta")
assert 'espírito' not in t.replace('espírito esportivo',''),[t[m.start()-40:m.end()+40] for m in re.finditer('espírito',t)]
# lugar de cada espectro, medido na mesma cena dos magos
r("function arruma(st,w,h){",r"""// o espectro é vivo: um desenho só, com fumaça do abismo em volta, manto ondulando e energia nas mãos
const EPX={},EPM={f:[.215,.13,.80,.43],c:[.885,.245,.29,.5]},EPR=[-.3,-.14,1.3,1.1];let EPG=null,EPraf=0,EPt=0;
const EPFS=`#version 300 es
precision highp float;in vec2 v;out vec4 o;uniform sampler2D S;uniform float T,K;uniform vec4 M;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.;a*=.5;}return s;}
vec4 tx(vec2 p){vec2 b=smoothstep(vec2(0),vec2(.03),p)*smoothstep(vec2(0),vec2(.03),1.-p);vec4 c=texture(S,p);return c*b.x*b.y;}
float bl(vec2 p,float l){return textureLod(S,clamp(p,.0,1.),l).a*smoothstep(-.28,.08,p.x)*smoothstep(1.28,.92,p.x)*smoothstep(-.13,.06,p.y);}
void soma(inout vec4 c,vec3 k,float a){c=vec4(k*a,a)+c*(1.-a);}
void main(){vec2 p=v;float t=T;vec4 c=vec4(0);
 vec2 q=vec2(p.x*3.1,p.y*4.);float w1=fb(q+vec2(0,t*.55)),w2=fb(q*1.7+vec2(4.+w1*2.,t*.95));
 vec2 fl=vec2(w1-.47,w2-.47);
 // fumaça preta e roxa subindo em volta do corpo
 float au=bl(p+fl*vec2(.22,.16)+vec2(0,.05),5.2),fo=smoothstep(.10,.62,au*(.55+w2*1.25)),ch=smoothstep(.50,.72,w2+au*.18)*fo;
 soma(c,vec3(.075,.02,.12),fo*(.62+K*.2));soma(c,vec3(.46,.13,.86),ch*(.55+K*.3));
 // corpo: o manto ondula mais embaixo
 float on=smoothstep(.38,1.,p.y);vec2 d=vec2(sin(p.y*9.-t*1.9)*.012+fl.x*.05,fl.y*.035)*on+vec2(sin(t*.8+p.y*2.)*.004,0);
 vec4 b=tx(p+d);float pu=.75+.45*sin(t*2.1+p.y*7.);vec3 bc=b.a>0.?b.rgb/max(b.a,.001):vec3(0);float ra=smoothstep(.16,.42,bc.r-bc.g)*smoothstep(.55,.9,bc.r);
 b.rgb+=vec3(.55,.12,.42)*ra*pu*b.a*(.5+K);c=b*.96+c*(1.-b.a*.96);
 // línguas de energia na frente da barra do manto
 float ba=smoothstep(.62,.98,p.y)*bl(p+fl*vec2(.16,.1),4.5),lg=smoothstep(.45,.74,fb(vec2(p.x*6.+w1,p.y*5.+t*1.1)))*ba;soma(c,mix(vec3(.10,.02,.17),vec3(.60,.20,1.),smoothstep(.5,.85,w2)),lg*.8);
 // energia girando nas mãos
 for(int i=0;i<2;i++){vec2 m=i==0?M.xy:M.zw;vec2 r=(p-m)*vec2(.78,1.);float R=(i==0?.135:.085)*(1.+K*.55+.08*sin(t*3.+float(i)*2.)),D=length(r)/R;if(D<2.2){float an=atan(r.y,r.x),es=fb(vec2(an*1.27+D*3.4-t*2.6,D*2.6-t*1.5)),e2=fb(vec2(r.x,r.y)*26.+vec2(0,t*2.6));
  float nu=smoothstep(1.55,.25,D+(es-.5)*1.5);soma(c,vec3(.06,.01,.10),nu*.8);float br=smoothstep(.47,.68,es)*smoothstep(1.7,.35,D);soma(c,vec3(.62,.20,1.),br*.9);float fa=smoothstep(.6,.78,e2)*smoothstep(2.1,.5,D);soma(c,vec3(.86,.42,1.),fa*.7);float nc=exp(-D*D*7.)*(.75+.25*sin(t*7.+float(i)));c.rgb+=vec3(.75,.38,1.)*nc;c.a=min(1.,c.a+nc*.6);}}
 o=c;}`;
function ligaEP(){if(EPG)return EPG;const cv=document.createElement('canvas'),g=cv.getContext('webgl2',{alpha:true,premultipliedAlpha:true,antialias:false});if(!g)return EPG={ruim:1};const mk=(y,s)=>{const x=g.createShader(y);g.shaderSource(x,s);g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(x));return x};
 try{const P=g.createProgram();g.attachShader(P,mk(g.VERTEX_SHADER,`#version 300 es
out vec2 v;void main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1);v=mix(vec2(${EPR[0]},${EPR[3]}),vec2(${EPR[2]},${EPR[1]}),p);gl_Position=vec4(p*2.-1.,0,1);}`));g.attachShader(P,mk(g.FRAGMENT_SHADER,EPFS));g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))throw Error('link');g.useProgram(P);EPG={cv,g,u:n=>g.getUniformLocation(P,n),t:{}}}catch(e){EPG={ruim:1}}
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();EPG=null});if(!EPG.ruim)for(const k of['f','c']){const i=new Image();i.onload=()=>{if(!EPG||EPG.g!==g)return;const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);g.generateMipmap(g.TEXTURE_2D);for(const[a,b]of[[g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,b);EPG.t[k]=t;rodaEP()};i.src=`arte/esp_${k}.webp`}return EPG}
function pintaEP(n){EPraf=0;const L=Object.values(EPX).filter(d=>d&&d.isConnected);if(!L.length||document.hidden||!EPG||EPG.ruim)return;if(!calmo)EPraf=requestAnimationFrame(pintaEP);if(!calmo&&n-EPt<30)return;EPt=n;const{cv,g,u,t}=EPG;
 for(const d of L){const x=t[d.lado],W=d.width,H=d.height;if(!x||!W)continue;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}d.k+=(d.ka-d.k)*.16;g.viewport(0,0,W,H);g.bindTexture(g.TEXTURE_2D,x);g.uniform1i(u('S'),0);g.uniform1f(u('T'),calmo?3:(n/1000+d.f0)%600);g.uniform1f(u('K'),d.k);g.uniform4fv(u('M'),EPM[d.lado]);g.drawArrays(g.TRIANGLE_STRIP,0,4);const c=d.getContext('2d');c.clearRect(0,0,W,H);c.drawImage(cv,0,0)}}
const rodaEP=()=>{if(!EPraf)EPraf=requestAnimationFrame(pintaEP)};document.addEventListener('visibilitychange',()=>rodaEP());
const temE=q=>{const X=E?.[q];return X?.cam==='necromante'&&X.vida>0&&!E.tut&&(!E.mon||!!E.mon.dr||E.mon.q===q)};let EPp=0;
// a classe pode chegar, ou o mago cair, sem a tela mudar de tamanho
function confereE(){if(EPp||EPG?.ruim||!E)return;if(['eu','ele'].some(q=>!!temE(q)!==!!EPX[q]?.isConnected)){EPp=1;requestAnimationFrame(()=>{EPp=0;if(E&&app.querySelector('.arena'))cenaGL()})}}
function espectros(st,w,h,s){const ar=app.querySelector('.arena');if(!ar)return;let c=ar.querySelector('.espcs');if(!c){c=document.createElement('div');c.className='espcs';ar.append(c)}const dr=!!E.mon?.dr;
 for(const q of['eu','ele']){const vis=temE(q),k=dr&&q==='ele'?'al':E.mon&&!dr?'eu':q,x=vis&&st[k];let d=EPX[q];if(!x){if(d)d.remove(),EPX[q]=null;continue}if(ligaEP().ruim)return;
  const costas=dr||E.mon||q==='eu',H=x.h*s*(dr?.74:costas?.82:1),px=w/2+(x.x-200)*s,py=h-(260-x.y)*s,l=H*.78,dir=q==='ele'&&(dr||!costas)?-1:1,X0=dr?px+dir*w*.17:costas?px+w*.25:Math.min(w-l*.36,px+w*.2),Y0=dr?py-x.h*s*.16:costas?py-x.h*s*.12:py;
  if(!d){d=EPX[q]=document.createElement('canvas');d.className='espc';d.k=0;d.ka=0;d.f0=q==='eu'?0:37}if(d.parentNode!==c)c.append(d);d.lado=costas?'c':'f';d.v=dir;const cw=l*(EPR[2]-EPR[0]),ch=H*(EPR[3]-EPR[1]),z=Math.min(1.6,devicePixelRatio||1),W=Math.min(620,Math.round(cw*z)),K=Math.round(W*ch/cw);if(d.width!==W||d.height!==K){d.width=W;d.height=K}
  d.style.cssText=`left:${X0-cw/2}px;top:${Y0-H+H*EPR[1]}px;width:${cw}px;height:${ch}px;--v:${dir}`}rodaEP()}
// a energia sai das mãos do espectro até o alvo
async function avancaE(q,alvo){const d=EPX[q];if(!d||calmo||!ctx)return;const a=app.getBoundingClientRect(),mao=()=>{const r=d.getBoundingClientRect(),m=EPM[d.lado],u=(m[0]-EPR[0])/(EPR[2]-EPR[0]);return[r.left-a.left+r.width*(d.v<0?1-u:u),r.top-a.top+r.height*(m[1]-EPR[1])/(EPR[3]-EPR[1])]},[x,y]=ponto(alvo);d.ka=1.6;await T(260);toca('v2');const[mx,my]=mao(),L=Math.hypot(x-mx,y-my)||1,ex=-(y-my)/L,ey=(x-mx)/L,roxo='#b050ff',claro='#ecc4ff';let ut=0;
 await anda(520,k=>{const ag=performance.now(),N=Math.min(12,Math.max(2,(ag-ut)/5|0));ut=ag;const[hx,hy]=mao();for(let i=0;i<N;i++){const fa=R(0,6.28),am=R(6,20),w=R(8,20),c=Math.random()<.28?claro:roxo,pr=Math.random()<.34;poe({k:'x',x:hx,y:hy,t:i/N*3,n:R(15,22),fn(p,r){const g=1-r,e=g*g*.35+g*.65,s=Math.sin(fa+g*10)*am*Math.sin(g*3.14),X=hx+(x-hx)*e+ex*s,Y=hy+(y-hy)*e+ey*s;if(pr){modo(0);luz('#1a0628',X,Y,w*(.7+g),Math.min(.8,r*1.6))}else{modo(1);luz(c,X,Y,w*(.5+g*.9),Math.min(1,r*2)*.5)}}})}window.Cena?.magia(hx+(x-hx)*k,hy+(y-hy)*k,'#b050ff',1.3)});window.Cena?.magia(0,0,'#b050ff',0);onda(x,y,'#c77bff',90);faisca(x,y,'#b050ff',22,8);d.ka=0}
function arruma(st,w,h){""")
r("if(o){const p=x.orbe||[x.x,x.y-x.h*.6];o.setAttribute('cx',p[0]);o.setAttribute('cy',p[1])}}}","if(o){const p=x.orbe||[x.x,x.y-x.h*.6];o.setAttribute('cx',p[0]);o.setAttribute('cy',p[1])}}espectros(st,w,h,s)}")
# golpe do espectro no duelo
r("faisca(X,Y-30,'#7df0b0',26,8);await T(260);","faisca(X,Y-30,'#7df0b0',26,8);if(EPX[q])await avancaE(q,o);else await T(260);")
# monstro e dragão: o golpe dele entra junto do terceiro dado
# cor do abismo nos golpes do espectro (a cor da classe continua a mesma)
i=t.index("if(nc){msg(");j=t.index("await T(760)}",i);t=t[:i]+t[i:j].replace("#7df0b0","#d77bff")+t[j:]
r("await voa(e,q,1,r.dano/2,'mon');toca('b'+e);","if(i===2&&X.cam==='necromante')avancaE(q,'mon');await voa(e,q,1,r.dano/2,'mon');toca('b'+e);")
r("await voa(e,q,1,dn/2,'mon');const v=tot[k]=","if(i===2&&X.cam==='necromante')avancaE(q,'mon');await voa(e,q,1,dn/2,'mon');const v=tot[k]=")
r("function vidas(){naLuta();","function vidas(){naLuta();confereE();")
r("</style>",""".espcs{position:absolute;inset:0;pointer-events:none;overflow:hidden}.espc{position:absolute;opacity:.94;transform:scaleX(var(--v,1));animation:espc 5s ease-in-out infinite}@keyframes espc{50%{transform:scaleX(var(--v,1)) translateY(-2.5%)}}@media (prefers-reduced-motion:reduce){.espc{animation:none}}
</style>""")
open(F,'w').write(t)
