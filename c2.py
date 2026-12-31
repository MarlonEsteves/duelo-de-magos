from clrun import *
import sys
A="{const t=M.tira;M.tira=function(X,d){const r=t.call(this,X,d);X.salvo=false;return r}}"
V={'A: 1 de vida, sem imunidade':A,'A + vida 30/10':A+'M.DRU=[30,10,10,10]','A + vida 20/5':A+'M.DRU=[20,5,5,5]','imune + sem vida extra':'M.DRU=[0,0,0,0]','A + sem vida':A+'M.DRU=[0,0,0,0]'}
q=sys.argv[1]
roda([(n+(' +caj' if q=='c' else ''),(P+';' if q=='c' else '')+o,'.7') for n,o in V.items()],2200)
