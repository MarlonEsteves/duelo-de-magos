import json,glob,re
seen=set()
for f in sorted(glob.glob('l*.json')):
    for x in json.load(open(f)):
        o=x['o']
        if re.match(r'(fundo[0-5]|mago[1-57-9]|mago10|fundo1[0-3])',o) and x['t'] not in seen:
            seen.add(x['t']);print(f,o,x['w'],x['h'],x['s'],x['p'],x.get('ref'),'|',x['t'][:700],'\n')
