from clrun import *
V={'hoje':'','9/13/17':'M.FCAJ.veneno=[9,13,17,22]','12/17/22':'M.FCAJ.veneno=[12,17,22,28]','15/21/27':'M.FCAJ.veneno=[15,21,27,34]'}
roda([(n+' +caj',P+';'+o,'.7') for n,o in V.items()]+[(n+' +caj',P+';'+o,'1') for n,o in list(V.items())[1:]],2400)
