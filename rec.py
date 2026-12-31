import json
c=None
for l in open('/root/.claude/projects/-home-user/74ac432c-88e6-568e-8ac9-a806f82fbd3c.jsonl'):
    if 'hudq' not in l:continue
    try:d=json.loads(l)
    except:continue
    m=d.get('message',{}).get('content')
    if isinstance(m,list):
        for x in m:
            if x.get('type')=='tool_use' and '\n# html\n' in x['input'].get('command','') and not c:c=x['input']['command']
s=c[c.index("python3 - <<'E'\n")+16:];s=s[:s.index("\nE\n")]
a='r(".nvb button{",""".gph';assert a in s
s=s.replace(a,'r("""\n.x""",""".gph') if 0 else s.replace(a,'r(".nvb button{position:relative;",""".gph',1)
b='.nvb button{box-shadow:0 3px 0 #0009,inset 0 0 0 2px #0007;"""';assert b in s
s=s.replace(b,b[:-3]+'position:relative;"""',1)
open('lob.py','w').write(s)
