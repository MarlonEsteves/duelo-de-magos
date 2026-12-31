from clrun import *
SR="M.tira=function(X,d){const v=X.vida-d;X.vida=Math.max(0,v);return false}"
V={'hoje':'','sem renascer':SR,'sem vida extra':'M.DRU=[0,0,0,0]','sem os dois':SR+';M.DRU=[0,0,0,0]','so agua sem poder de vencer':''}
del V['so agua sem poder de vencer']
roda([(n,o,'.7') for n,o in V.items()]+[(n+' + cajado da classe',P+';'+o,'.7') for n,o in V.items()])
