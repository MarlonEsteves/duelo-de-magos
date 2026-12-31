D='/home/user/duelo/'
def s(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a);return t.replace(a,b)
r=open(D+'regras.js').read()
r=s(r,"tempestade: da rodada 9 em","tempestade: da rodada 13 em")
r=s(r,"Math.max(0,rod-8)*2","Math.max(0,rod-12)*2")
r=s(r,"monstros nas rodadas 3, 5, 7 e 9.","monstros a partir da rodada 5, uma sim, uma não.")
r=s(r,"return rod>2&&rod%2===1","return rod>4&&rod%2===1")
r=s(r,"VIDAL:10","VIDAL:15");r=s(r,"Cada level dá +10 de vida","Cada level dá +15 de vida")
open(D+'regras.js','w').write(r)
t=open(D+'index.html').read()
t=s(t,"Nas rodadas 3, 5, 7 e 9. O rival","A partir da rodada 5, uma sim, uma não. O rival")
open(D+'index.html','w').write(t)
