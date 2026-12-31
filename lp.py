import json,sys
S={}
for l in open(sys.argv[1] if len(sys.argv)>1 else 'pel_out.jsonl'):
    for k,v in json.loads(l).items():
        s=S.setdefault(k,dict.fromkeys(v,0))
        for a in v:s[a]+=v[a]
for k,s in sorted(S.items()):
    n=s['n'];print(f"{k:18} dados {n:7} vence {100*s['g']/n:4.0f}% perde {100*s['p']/n:4.0f}% bate {s['bate']/n:5.1f} leva {s['leva']/n:5.1f}")
