from clrun import *
import sys
def T(cond): return "M.tira=function(X,d){const v=X.vida-d;if(v>0||!X.vida||X.fin){X.vida=Math.max(0,v);return false}if(X.cam==='druida'&&!X.usouVida&&(%s)){X.usouVida=true;X.vida=1;return true}X.vida=0;return false};"%cond
AR="M.ARC=[9,13,18,23];"
V={'10%+; vida 0':T('X.vida>=X.max*.10')+'M.DRU=[0,0,0,0]','6%+; vida 0':T('X.vida>=X.max*.06')+'M.DRU=[0,0,0,0]','sem golpe mortal; vida 40/10':T('false')+'M.DRU=[40,10,10,10]'}
if len(sys.argv)>2:V={'hoje':'','A + vida 0':T('true')+'M.DRU=[0,0,0,0]','6%+; vida 0':T('X.vida>=X.max*.06')+'M.DRU=[0,0,0,0]','sem golpe mortal; vida 40/10':T('false')+'M.DRU=[40,10,10,10]'}
q=sys.argv[1]
roda([(n+(' +caj' if q=='c' else ''),(P+';' if q=='c' else '')+o,sys.argv[2] if len(sys.argv)>2 else '.7') for n,o in V.items()],2200)
