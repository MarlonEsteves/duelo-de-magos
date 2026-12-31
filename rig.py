p='/home/user/duelo/cena.js';c=open('antes_rig_cena.js').read()
def r(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]);c=c.replace(a,b)
r("uniform vec4 Br;\n","uniform vec4 Br;\nuniform vec4 Oa[9];uniform vec3 Ob[9];uniform vec4 Rz,Bc;uniform sampler2D Bo;\n")
i=c.index("  u.x=.5+dx*(1.-.022*re");j=c.index("  if(fo>.5)u+=vec2(no(")
c=c[:i]+"""  // esqueleto: cada junta gira a sua parte em volta de um ponto (pescoço, ombro, raiz da asa, da cauda). Os pés não saem do lugar
  {float q=smoothstep(.06,.62,u.y);u.x-=Rz.x*q;u.y/=1.+Rz.y*smoothstep(0.,.3,u.y)+.02;u.y*=1.02;u.x=.5+(u.x-.5)*(1.-Rz.z*smoothstep(.3,.55,u.y)*smoothstep(.95,.62,u.y)*smoothstep(.45,.1,abs(u.x-.5)));
   vec2 z=vec2(u.x*E.y,u.y);for(int i=0;i<9;i++){vec4 a=Oa[i];vec3 b=Ob[i];if(b.x<=0.)continue;vec2 d=a.zw-a.xy;float k=dot(z-a.xy,d)/dot(d,d);float f=length(z-a.xy-d*clamp(k,0.,1.));float w=smoothstep(b.x,b.x*.45,f)*smoothstep(-.05,.75,k);if(w<=0.)continue;float g=-(b.y+b.z*(k-.5))*w,C=cos(g),S=sin(g);vec2 v=z-a.xy;z=a.xy+vec2(C*v.x-S*v.y,S*v.x+C*v.y);}u=vec2(z.x/E.y,z.y);}
  if(kd>1.5){float o2=smoothstep(.14,.4,abs(u.x-.5));u.x+=sin(T*1.5+u.y*8.+dx*7.)*.02*o2;u.y+=sin(T*1.8+dx*13.)*.02*o2*smoothstep(.02,.3,u.y);}
"""+c[j:]
r("int e=int(E.x);vec4 c=tl(X,t);","int e=int(E.x);vec4 c=tl(X,t);if(E.x<-1.5&&Rz.w>.004){vec2 w=(t-Bc.xy)/Bc.zw;if(w.x>0.&&w.x<1.&&w.y>0.&&w.y<1.)c=mix(c,tl(Bo,w),Rz.w);}")
# a ligeira variação de altura geral não serve para monstro (pé fixo)
r("Bc;uniform sampler2D Bo;","Bc;uniform sampler2D Bo;")
r("Ds={eu:[0,0,1],ele:[0,0,1]},","Ds={eu:[0,0,1],ele:[0,0,1]},Rg={boca:0,asa:0,b:0,a:0,vb:0,va:0,t:0},")
r("const nomes=e=>[","const temBoca=e=>['eu','ele'].map(q=>e[q].boca&&e[q].img+'b.webp').find(Boolean);\nconst nomes=e=>[")
r("gl.uniform1i(u('Kb'),6);","gl.uniform1i(u('Kb'),6);gl.uniform1i(u('Bo'),7);juntas(T);")
r("function pintaCena(){","""// posição de cada junta agora: um vaivém lento e irregular, cada parte no seu tempo, mais o que o golpe pede (boca e asas)
const osA=new Float32Array(36),osB=new Float32Array(27);
function juntas(T){const x=['eu','ele'].map(q=>est[q]).find(x=>x.manto<-1.5);osB.fill(0);let bo=0;if(x&&x.rig){const p=tex[x.img+'.webp'].p,dt=Math.min(.05,Math.max(0,T-Rg.t));Rg.t=T;
 // mola: vai um pouco além e volta, como um corpo de verdade
 for(let n=0;n<3;n++){const h=dt/3;Rg.va+=((Rg.asa-Rg.a)*160-Rg.va*15)*h;Rg.a+=Rg.va*h;Rg.vb+=((Rg.boca-Rg.b)*320-Rg.vb*30)*h;Rg.b+=Rg.vb*h}
 const L=x.lento||1,on=(w,f)=>Math.sin(T*w*L+f)*.72+Math.sin(T*w*L*.618+f*2.3)*.28;
 x.rig.forEach((j,i)=>{const[px,py,tx,ty,r,am,w,f,tipo]=j;osA.set([px*p,py,tx*p,ty],i*4);let a=1.5*am*on(w,f);const s=Math.sign(am);if(tipo===1)a+=.13*Rg.b;if(tipo===2)a+=s*.34*Rg.a;osB.set([r,a,am*.8*Math.cos(T*w*L+f)*.7],i*3)});
 bo=Math.max(0,Math.min(1,Rg.b));gl.uniform4f(u('Rz'),.03*on(1.05,0)*(x.peso||1),.011*Math.sin(T*2.1*L)-.016*Math.abs(on(1.05,0)),.03*Math.sin(T*2.1*L-.5),x.boca&&tex[x.img+'b.webp']?bo:0);
 if(x.boca&&tex[x.img+'b.webp']){gl.uniform4fv(u('Bc'),x.boca);gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,tex[x.img+'b.webp'].t)}}else gl.uniform4f(u('Rz'),0,0,0,0);
 gl.uniform4fv(u('Oa'),osA);gl.uniform3fv(u('Ob'),osB)}
function pintaCena(){""")
r("Promise.all(nomes(e).map(carrega))","{const b=temBoca(e);b&&carrega(b).then(roda,()=>{})}Promise.all(nomes(e).map(carrega))")
r("{Ds[q]=[0,0,1];Gs[q]=[0,0,0]}est=e;","{Ds[q]=[0,0,1];Gs[q]=[0,0,0];Rg.boca=Rg.asa=0}est=e;")
r(" gesto(q,a,dx,dy)"," // o que o monstro faz com o corpo: boca 0 a 1; asa 1 = erguida, -1 = batida\n monstro(boca,asa){if(boca!=null)Rg.boca=boca;if(asa!=null)Rg.asa=asa;roda()},\n gesto(q,a,dx,dy)")
c=c.replace("gl.uniform4fv(u('Bc'),x.boca)","gl.uniform4fv(u('Bc'),x.boca.length?x.boca:[0,0,1,1])")
open(p,'w').write(c)
