# o corpo do mago ganha um halo na cor da classe, que cresce a cada level. Roda depois do trio.py
p='/home/user/duelo/cena.js';t=open(p).read()
if 'vec3 porte(' in t: raise SystemExit
def s(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
s("uniform vec4 Pc,Jc,Hc,Aw,Ae;","uniform vec4 Pc,Jc,Hc,Aw,Ae,Ra,Rb,Rc;")
s("vec3 luz(vec2 s,vec3 n,float k){","""// q = pé e altura do mago; c = cor da classe e força
vec3 porte(vec2 s,vec4 q,vec4 c){if(c.w<.01)return vec3(0);float h=(q.y-s.y)/q.z;if(h<-.1||h>1.5)return vec3(0);float x=(s.x-q.x)/q.z,a=x*9.,on=sin(a+h*7.-T*2.3+sin(h*5.-T*1.3)*1.4)*.5+.5,lg=.235*(1.-.42*smoothstep(.35,1.15,h))*(.86+.3*on*c.w),f=x/lg,topo=smoothstep(1.02+.3*c.w*on+.06,.7,h)*smoothstep(-.06,.12,h);
 return c.rgb*c.w*topo*(exp(-f*f*1.5)*.8+exp(-f*f*.45)*.22*(.5+on));}
vec3 luz(vec2 s,vec3 n,float k){""")
s("{vec3 u=aura(s,Av,Ad);","{b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pb,Rb),.9));vec3 u=aura(s,Av,Ad);")
s("{vec3 u=aura(s,Au,Ac);","{b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pa,Ra),.9));vec3 u=aura(s,Au,Ac);")
s("vec3 u=aura(s,Aw,Ae);","b=1.-(1.-min(b,1.))*(1.-min(porte(s,Pc,Rc),.9));vec3 u=aura(s,Aw,Ae);")
s(" {const x=est.al;if(!x)"," for(const[q,k]of[['eu','Ra'],['ele','Rb'],['al','Rc']]){const x=est[q];gl.uniform4fv(u(k),x?.classe?[...hex(x.classe),x.porte]:[0,0,0,0])}\n {const x=est.al;if(!x)")
open(p,'w').write(t)
