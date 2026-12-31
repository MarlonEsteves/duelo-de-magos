import json
n=0
for l in open('/root/.claude/projects/-home-user/74ac432c-88e6-568e-8ac9-a806f82fbd3c.jsonl'):
    if 'viva.js' not in l:continue
    try:d=json.loads(l)
    except:continue
    m=d.get('message',{}).get('content')
    if isinstance(m,list):
        for x in m:
            if x.get('type')=='tool_use':
                s=json.dumps(x['input'],ensure_ascii=False)
                if 'viva.js' in s:n+=1;i=s.index('viva.js');print(n,d.get('timestamp'),x['name'],len(s),s[max(0,i-100):i+160].replace('\n',' '))
