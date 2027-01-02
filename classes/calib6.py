# calibra as 12 classes em 6 pontos da evolução: python3 calib6.py voltas
import subprocess,json,os,sys,re,math
L=["feiticeiro","druida","guardiao","arcanista","xama","alquimista","necromante","cronomante","bruxo","piromante","clerigo","tempestario"]
cfg=[("14","1"),("14","7"),("18","9"),("20","5"),("23","12"),("30","1"),("26","14"),("30","16")];NO=[[0],[1],[2,3],[4,5],[6],[7]]
def le(txt):
    return {m[1]:int(m[2]) for m in re.finditer(r"^(\w+) +vence +(\d+)%",txt,re.M)}
def mexe(K,W,g):
    med=[sum(w.values())/12 for w in W]
    for c in L:
        D=lambda a,b:(W[a][c]-med[a])-(W[b][c]-med[b])
        if len(K[c])<7:K[c].append(0)
        K[c][6]=round(max(-.5,min(.5,K[c][6]-1.6*g*(D(2,3)*28+D(4,5)*77)/(28**2+77**2)*1)),3)
        for j,ix in enumerate(NO):
            d=sum(med[i]-W[i][c] for i in ix)/len(ix);K[c][j]=round(min(2.4,max(.5,K[c][j]*math.exp(g*d/50))),3)
if __name__=="__main__":
    P=open("hkp.js").read()
    if os.path.exists("kk6.json"):K=json.load(open("kk6.json"))
    else:
        o=json.load(open("kkc.json"));N=[325,500,605]
        def f(k,n): return k[0] if n<=325 else k[2] if n>=605 else k[0]+(k[1]-k[0])*(n-325)/175 if n<500 else k[1]+(k[2]-k[1])*(n-500)/105
        K={c:[round(f(o[c],n),3) for n in (315,360,418,500,550,610)] for c in L}
        W=[{} for _ in cfg]
        for i,(a,g) in enumerate(cfg):
            x=[json.load(open(f"fie/{a}_{g}_{l}.json")) for l in "ab"]
            for c in L:
                n=w=0
                for r in x:
                    for k,q in r.items():
                        p,s=k.split(">")
                        if c==p:n+=sum(q);w+=q[0]
                        elif c==s:n+=sum(q);w+=q[1]
                W[i][c]=100*w/n
        mexe(K,W,.5);json.dump(K,open("kk6.json","w"))
    for it in range(int(sys.argv[1])):
        W=[]
        for b in (0,4):
            ps=[subprocess.Popen(["node","raiof.js",a,"45",g],env={**os.environ,"P":P,"RG":os.getcwd()+"/rb59.js","KK":json.dumps(K)},stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True) for a,g in cfg[b:b+4]]
            W+=[le(p.communicate()[0]) for p in ps]
        med=[sum(w.values())/12 for w in W];D=[W[i][c]-med[i] for i in range(8) for c in L]
        print(it,"desvio medio %.1f pior %.1f"%((sum(d*d for d in D)/96)**.5,max(map(abs,D)))," ".join(f"{c[:5]}:{[w[c] for w in W]}" for c in L),flush=True)
        mexe(K,W,[.4,.3,.25,.2,.16,.13,.1][it+int(sys.argv[2])]);json.dump(K,open("kk6.json","w"))
    print("FIM")
