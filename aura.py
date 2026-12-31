# aura em volta do cajado, na cor do elemento em que o mago investe. Roda depois do rig.py
p='/home/user/duelo/cena.js';t=open(p).read()
if 'vec3 aura(' in t: raise SystemExit
def s(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
s("uniform vec4 Pa,Pb;","uniform vec4 Pa,Pb,Au,Av;uniform vec4 Ac,Ad;")
s("vec3 luz(vec2 s,vec3 n,float k){","""// l = pé e ponta do cajado; c = cor e força (o tamanho vem do cajado)
vec3 aura(vec2 s,vec4 l,vec4 c){if(c.w<.01)return vec3(0);vec2 e=l.zw-l.xy,q=s-l.xy;float t=length(e),h=clamp(dot(q,e)/(t*t),0.,1.),r=t*.085;vec2 d=q-e*h;float w=sin(h*17.-T*3.1+sin(h*7.+T*1.7)*1.6)*.5+.5,f=length(d)/(r*(.55+.55*w*(1.-h*.35)+.75*smoothstep(.72,1.,h)));
 return c.rgb*c.w*(exp(-f*f*1.15)*.95+exp(-f*.9)*.22)*(.55+.45*h);}
vec3 luz(vec2 s,vec3 n,float k){""")
s("b=mix(b,y.rgb,y.a)+Cb*gb*.6;","{vec3 u=aura(s,Av,Ad);b=1.-(1.-min(b,1.))*(1.-min(u,.9));b=mix(b,y.rgb+u*.3,y.a);}b+=Cb*gb*.6;")
s("b=mix(b,x.rgb,x.a)+Ca*ga*.6;","{vec3 u=aura(s,Au,Ac);b=1.-(1.-min(b,1.))*(1.-min(u,.9));b=mix(b,x.rgb+u*.3,x.a);}b+=Ca*ga*.6;")
s("function orbe(q){const x=est?.[q],c=x?.caj;if(!c)return x?.orbe;","function orbe(q,pe){const x=est?.[q],c=x?.caj;if(!c)return x?.orbe;")
s("dx=(k.orb[0]-.5)*k.lar*tam,dy=(k.orb[1]-c.pega)*tam,co=Math.cos(an)","dx=pe?0:(k.orb[0]-.5)*k.lar*tam,dy=(pe?.04-c.pega:k.orb[1]-c.pega)*tam,co=Math.cos(an)")
s("gl.uniform2f(u(Ta),x.manto,","{const o=x.caj&&x.aura?orbe(q):0,z=o&&orbe(q,1);gl.uniform4fv(u(q==='eu'?'Au':'Av'),o?[...z,...o]:[0,0,0,1]);gl.uniform4fv(u(q==='eu'?'Ac':'Ad'),o?[...hex(x.cor),x.aura]:[0,0,0,0])}gl.uniform2f(u(Ta),x.manto,")
open(p,'w').write(t)
