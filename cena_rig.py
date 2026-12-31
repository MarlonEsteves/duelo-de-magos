# cada figura da cena com o seu próprio esqueleto (antes só uma por vez), e figura que voa
F='/home/user/duelo/cena.js';t=open(F).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]);t=t.replace(a,b)
r("uniform vec4 Oa[9];uniform vec3 Ob[9];uniform vec4 Rz,Bc;","uniform vec4 Oa[27];uniform vec3 Ob[27];uniform vec4 Rq[3],Bc;int Jo=0;vec4 Rz;")
r("vec4 a=Oa[i];vec3 b=Ob[i];","vec4 a=Oa[i+Jo*9];vec3 b=Ob[i+Jo*9];")
r("vec4 x=fig(A,Am,Ka,Ja,Ha,Pa,Ga,Ta,Ca,s,Br.xy,ga),y=fig(","Jo=0;Rz=Rq[0];vec4 x=fig(A,Am,Ka,Ja,Ha,Pa,Ga,Ta,Ca,s,Br.xy,ga);Jo=1;Rz=Rq[1];vec4 y=fig(")
r("vec4 y=fig(C0,","Jo=2;Rz=Rq[2];vec4 y=fig(C0,")
r("uniform vec2 Al2;","uniform vec3 Al2;")
r("b*=1.-.72*toque(C1,Pc,Tc,s,0.);","{vec4 qc=Pc;qc.y+=Al2.z;b*=1.-.72*toque(C1,qc,Tc,s,Al2.z);}")
i=t.index("const osA=");j=t.index("function pintaCena()")
t=t[:i]+"""const osA=new Float32Array(108),osB=new Float32Array(81),rzQ=new Float32Array(12),QQ=['eu','ele','al'],Rs={};
function juntas(T){osB.fill(0);rzQ.fill(0);QQ.forEach((q,n)=>{const x=est[q];if(!x||!x.rig||!(x.manto<-1.5))return;const p=tx(x.img+'.webp').p,mon=x.id==='mon',A=mon?Rg:Rs[q]||(Rs[q]={boca:0,asa:0,b:0,a:0,vb:0,va:0,t:T}),dt=Math.min(.05,Math.max(0,T-A.t));A.t=T;
 // mola: vai um pouco além e volta, como um corpo de verdade
 for(let n=0;n<3;n++){const h=dt/3;A.va+=((A.asa-A.a)*160-A.va*15)*h;A.a+=A.va*h;A.vb+=((A.boca-A.b)*320-A.vb*30)*h;A.b+=A.vb*h}
 const L=x.lento||1,on=(w,f)=>Math.sin(T*w*L+f)*.72+Math.sin(T*w*L*.618+f*2.3)*.28;
 x.rig.forEach((j,i)=>{const[px,py,tx,ty,r,am,w,f,tipo]=j;osA.set([px*p,py,tx*p,ty],(n*9+i)*4);let a=tipo===3?am*(Math.sin(T*w+f)-.6):1.5*am*on(w,f);const s=Math.sign(am);if(tipo===1)a+=.13*A.b;if(tipo===2)a+=s*.34*A.a;osB.set([r,a,am*.8*Math.cos(T*w*L+f)*.7],(n*9+i)*3)});
 const bo=Math.max(0,Math.min(1,A.b)),tb=x.boca&&tex[x.img+'b.webp'];rzQ.set([.03*on(1.05,0)*(x.peso||1),.011*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),.03*Math.sin(T*2.1*L-.5),tb?bo:0],n*4);
 if(tb){gl.uniform4fv(u('Bc'),x.boca.length?x.boca:[0,0,1,1]);gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,tb.t)}});
 gl.uniform4fv(u('Rq'),rzQ);gl.uniform4fv(u('Oa'),osA);gl.uniform3fv(u('Ob'),osB)}
// quem voa fica acima do piso, sobe quando a asa bate e a sombra fica no chão
const alto=(x,T)=>x?.voa?x.h*(x.voa+.022*Math.sin(T*(x.bate||5)+2.2)+.014*Math.sin(T*.9)):0;
"""+t[j:]
r("gl.uniform4f(u(P),x.x+Ds[q][0],x.y+Ds[q][1],","gl.uniform4f(u(P),x.x+Ds[q][0],x.y+Ds[q][1]-alto(x,T),")
r("gl.uniform4f(u('Pc'),x.x,x.y,","gl.uniform4f(u('Pc'),x.x,x.y-alto(x,T),")
r("gl.uniform2f(u('Al2'),Math.max(0,-Ds.eu[1]),Math.max(0,-Ds.ele[1]))","gl.uniform3f(u('Al2'),Math.max(0,alto(est.eu,T)-Ds.eu[1]),Math.max(0,alto(est.ele,T)-Ds.ele[1]),alto(est.al,T))")
open(F,'w').write(t)
