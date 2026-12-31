# aura do cajado mais visível: maior, com fundo escurecido atrás para a cor aparecer, e fagulhas subindo. Roda depois do porte.py
p='/home/user/duelo/cena.js';t=open(p).read()
if 'aura forte' in t: raise SystemExit
def s(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
s("r=t*.085;","r=t*c.w*.17;/* aura forte */")
s("return c.rgb*c.w*(exp(-f*f*1.15)*.95+exp(-f*.9)*.22)*(.55+.45*h);}","return c.rgb*(exp(-f*f*1.15)*1.05+exp(-f*.9)*.34)*(.6+.4*h);}\nvec3 sobre(vec3 b,vec3 u){float m=min(1.,max(u.r,max(u.g,u.b)));b*=1.-.8*m;return 1.-(1.-min(b,1.))*(1.-min(u,.97));}")
for a in("Av,Ad","Au,Ac","Aw,Ae"):s("vec3 u=aura(s,%s);b=1.-(1.-min(b,1.))*(1.-min(u,.9));"%a,"vec3 u=aura(s,%s);b=sobre(b,u);"%a)
open(p,'w').write(t)
p='/home/user/duelo/index.html';t=open(p).read()
s("const CORB=['#5cc4ff','#ff7a2a','#c9fff0','#ffc561'];","const CORB=['#2f8dff','#ff5a14','#eafff8','#ffb01f'];")
s("aura:e<0?0:.5+.14*m.nv[e]","aura:e<0?0:(q==='eu'?.62:.8)+.07*m.nv[e]")
open(p,'w').write(t)
