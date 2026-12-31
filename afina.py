import json,re,sys
A={'CID guardiao':(3,62),'CID druida':(5,59),'CID arcan':(7,56),'CID feitic':(9,53)}
for i,n in enumerate('OSSIAN BALTAR DRUIDA GUARDIAO NERUS FEITICEIRO ARCANISTA ISOLDA PIROMANTE TEMPEST CLERIGO GORAN'.split()):A[n]=(11+2*i,[45,43,41,39,37,35,33,31,29,27,25,21][i])
V=json.load(open('dif.json'));k=float(sys.argv[1])
for L in sys.stdin:
    n=L[:12].strip();m=re.search(r'media +(\d+)',L)
    if m and n in A:
        p,a=A[n];v=V.get(str(p),1);w=max(.35,min(1,v+k*(int(m[1])-a)));V[str(p)]=round(w,3);print(n,int(m[1]),'alvo',a,v,'->',round(w,2),end=' | ')
json.dump(V,open('dif.json','w'))
