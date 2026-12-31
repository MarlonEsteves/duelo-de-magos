# terceiro personagem na cena (o outro mago ao lado, contra o dragão). Roda depois do aura.py
p='/home/user/duelo/cena.js';t=open(p).read()
if 'uniform vec4 Pc' in t: raise SystemExit
def s(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
s("uniform vec4 Pa,Pb,Au,Av;","uniform vec4 Pc,Jc,Hc,Aw,Ae;uniform vec2 Tc;uniform vec3 Cc;uniform sampler2D C0,C1,C2;uniform vec4 Pa,Pb,Au,Av;")
s(" // brilho no ar em volta de cada luz"," if(Pc.z>0.){float gc;b*=1.-.72*toque(C1,Pc,Tc,s,0.);vec4 y=fig(C0,C1,C2,Jc,Hc,Pc,vec4(0),Tc,Cc,s,vec2(0),gc);vec3 u=aura(s,Aw,Ae);b=1.-(1.-min(b,1.))*(1.-min(u,.9));b=mix(b,y.rgb+u*.3,y.a)+Cc*gc*.6;}\n // brilho no ar em volta de cada luz")
s("const nomes=e=>[`fundo${e.luta}.webp`,...['eu','ele'].flatMap(","const nomes=e=>[`fundo${e.luta}.webp`,...(e.al?['eu','ele','al']:['eu','ele']).flatMap(")
s("gl.activeTexture(gl.TEXTURE0+i)","gl.activeTexture(gl.TEXTURE0+(i>6?i+1:i))")
s("gl.uniform1i(u('Bo'),7);","gl.uniform1i(u('Bo'),7);gl.uniform1i(u('C0'),8);gl.uniform1i(u('C1'),9);gl.uniform1i(u('C2'),10);")
s("g=Gs[q],D=Ds[q],an=c.mao[2]","g=Gs[q]||[0,0,0],D=Ds[q]||[0,0,1],an=c.mao[2]")
s(" // duas luzes fixas nos cajados",""" {const x=est.al;if(!x)gl.uniform4f(u('Pc'),0,0,0,1);else{const c=x.caj,o=c&&x.aura?orbe('al'):0,z=o&&orbe('al',1);gl.uniform4f(u('Pc'),x.x,x.y,x.h,x.lado);gl.uniform4fv(u('Jc'),c?c.mao:[0,0,0,1]);gl.uniform4fv(u('Hc'),c?[tex[c.img+'.webp'].p,c.pega,c.brilho||0,1]:[1,0,0,0]);gl.uniform2f(u('Tc'),x.manto,tex[N[7]].p);gl.uniform3fv(u('Cc'),x.manto<0?[0,0,0]:hex(['#2f9dff','#ff6a1f','#bff5e6','#e0a03c'][x.manto]));gl.uniform4fv(u('Aw'),o?[...z,...o]:[0,0,0,1]);gl.uniform4fv(u('Ae'),o?[...hex(x.cor),x.aura]:[0,0,0,0])}}
 // duas luzes fixas nos cajados""")
open(p,'w').write(t)
