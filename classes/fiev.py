import json,glob,re,collections
L=["feiticeiro","druida","guardiao","arcanista","xama","alquimista","necromante","cronomante","bruxo","piromante","clerigo","tempestario"]
T=collections.defaultdict(lambda:collections.defaultdict(lambda:[0,0]));D=collections.defaultdict(lambda:[0,0])
for f in glob.glob('fie/*.json'):
    e=re.match(r'fie/(\d+_\d+)_',f)[1]
    for k,(a,b,c) in json.load(open(f)).items():
        x,y=k.split('>')
        for u,w in((x,a),(y,b)):T[e][u][0]+=w+c/2;T[e][u][1]+=a+b+c
        D[x,y][0]+=a+c/2;D[x,y][1]+=a+b+c;D[y,x][0]+=b+c/2;D[y,x][1]+=a+b+c
E=sorted(T,key=lambda e:tuple(map(int,e.split('_'))));print(' '*12,*E)
for c in L:print(c.ljust(12),*[f"{100*T[e][c][0]/T[e][c][1]:5.1f}" for e in E])
print('n',*[T[e]['druida'][1] for e in E])
for c in L:print(c.ljust(12),'sofre com',', '.join(f"{d} {v:.0f}%" for d,v in sorted(((d,100*D[d,c][0]/D[d,c][1]) for d in L if d!=c),key=lambda x:-x[1])[:3]),'| vai bem contra',*[f"{d} {100-v:.0f}%" for d,v in sorted(((d,100*D[d,c][0]/D[d,c][1]) for d in L if d!=c),key=lambda x:x[1])[:1]],D[c,L[0] if c!=L[0] else L[1]][1])
