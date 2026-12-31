import os,re
t=open('index.html').read()+open('regras.js').read()+open('cena.js').read();e=open('ef/efeitos.js').read()
for d in('arte','som','ef'):
  for r,_,F in os.walk(d):
    for f in F:
      b=f.rsplit('.',1)[0]
      if b not in t and b not in e:print('talvez sem uso',os.path.join(r,f),os.path.getsize(os.path.join(r,f)))
