# calibra as 12 classes: python3 calib.py voltas
import subprocess,json,os,sys,re,math
L=["feiticeiro","druida","guardiao","arcanista","xama","alquimista","necromante","cronomante","bruxo","piromante","clerigo","tempestario"]
K=json.load(open("calibd.json")) if os.path.exists("calibd.json") else {c:[1,1,1] for c in L}
P=open("pasd.js").read();cfg=[("14","1"),("23","12"),("30","1"),("30","16")]
best=None
for it in range(int(sys.argv[1])):
    ps=[subprocess.Popen(["node","raiop.js",a,"50",g],env={**os.environ,"P":P,"KK":json.dumps(K)},stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True) for a,g in cfg]
    W={};n=[]
    for j,p in enumerate(ps):
        o=p.communicate()[0]
        for m in re.finditer(r"^(\w+) +vence +(\d+)%",o,re.M):W.setdefault(m[1],[0,0,0,0])[j]=int(m[2])
    med=[sum(W[c][j] for c in L)/12 for j in range(4)]
    err=max(abs(W[c][j]-med[j]) for c in L for j in range(4));menor=min(W[c][j]-med[j] for c in L for j in range(4))
    print(it,"pior desvio %.1f menor %.1f"%(err,menor)," ".join(f"{c[:5]}:{W[c]}" for c in L),flush=True)
    if best is None or err<best[0]:best=(err,json.loads(json.dumps(K)),W);json.dump(best,open("calibd_melhor.json","w"))
    for c in L:
        d=[med[j]-W[c][j] for j in range(4)];d=[d[0],(d[1]+d[2])/2,d[3]]
        for j in range(3):K[c][j]=round(min(2.2,max(.6,K[c][j]*math.exp((.9 if it<4 else .45)*d[j]/50))),3)
    json.dump(K,open("calibd.json","w"))
print(json.dumps(K))
