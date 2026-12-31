import json
c=None
for l in open('/root/.claude/projects/-home-user/74ac432c-88e6-568e-8ac9-a806f82fbd3c.jsonl'):
    if 'BRAS=' not in l:continue
    try:d=json.loads(l)
    except:continue
    m=d.get('message',{}).get('content')
    if isinstance(m,list):
        for x in m:
            if x.get('type')=='tool_use' and 'cp equipa.py equipa_2.py' in x['input'].get('command','') and not c:c=x['input']['command']
s=c[c.index("python3 - <<'E'\n")+16:];s=s[:s.index("\nE\n")]
s=s.replace('r(".casa .pe{","""','r("\\n.casa .pe{text-align","""\n',1).replace('\n.casa .pe{""")','\n.casa .pe{text-align""")',1)
open('tit.py','w').write(s)
