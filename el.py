import json
b=None;L=[]
for l in open('an_out.jsonl'):
    d=json.loads(l);L.append((d['E'],d['w'],d['n']))
from collections import defaultdict
S=defaultdict(lambda:[0,0])
for e,w,n in L:S[e][0]+=w;S[e][1]+=n
for e,(w,n) in sorted(S.items(),key=lambda x:-x[1][0]/x[1][1]):print(f"{e:22}{100*w/n:6.1f} ±{50/n**.5:.1f} n{n}")
