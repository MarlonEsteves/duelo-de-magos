import subprocess,os,json,sys
from clrun import P
from concurrent.futures import ThreadPoolExecutor
def um(a):
    n,o,h,N=a;r=subprocess.run(['node','dur4.js',str(N),h,'1'],env={**os.environ,'NOVA':'1','RG':os.getcwd()+'/clsac.js','OP':o},capture_output=True,text=True,timeout=58)
    return n,[json.loads(x[2:]) for x in r.stdout.split('\n') if x.startswith('PW')][0]
def roda(V,N,h='.7',rep=1):
    S={}
    with ThreadPoolExecutor(4) as e:
        for n,d in e.map(um,[(n,o,h,N) for n,o in V.items() for _ in range(rep)]):
            s=S.setdefault(n,{})
            for k,(a,b) in d.items():
                q=s.setdefault(k,[0,0]);q[0]+=a;q[1]+=b
    C=['feiticeiro','druida','guardiao','arcanista']
    for n,s in S.items():
        print('==',n,h);
        for c in C:
            l=[s.get(c+'>'+d,[0,1]) for d in C if d!=c];print('  ',c[:5],'%.1f'%(100*sum(x[0] for x in l)/sum(x[1] for x in l)),'n',sum(x[1] for x in l),' '.join(d[:4]+' %.0f'%(100*s[c+'>'+d][0]/s[c+'>'+d][1]) for d in C if d!=c and c+'>'+d in s))
