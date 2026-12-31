import json
for l in open('an_out.jsonl'):
    d=json.loads(l);print(d['E'],round(100*d['w']/d['n'],1),d['n'],'rod',round(d['dur']/d['n']/3,1),{a:round(100*b[0]/b[1],1) for a,b in d['cla'].items() if b[1]>200},'|',{a:round(100*b[0]/b[1]) for a,b in d['mat'].items() if b[1]>150 and b[0]*2>b[1]})
