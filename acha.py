import sys,re
n=int(sys.argv[1])
for f in('index.html','cena.js'):
    t=open('/home/user/duelo/'+f).read()
    for q in sys.argv[2:]:
        for m in list(re.finditer(q,t))[:5]:print(f'== {f}:{t.count(chr(10),0,m.start())+1} [{q}]',t[max(0,m.start()-n):m.end()+n].replace('\n','⏎'))
