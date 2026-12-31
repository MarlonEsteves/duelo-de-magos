from pw import *
import sys
v='M.FCAJ.vampiro=[.4,.5,.7,.95]';d='M.GUA=[1,1,2,2]';v2='M.FCAJ.vampiro=[.45,.55,.75,1]'
A={'a':{'vamp menor + defesa menor':P+';'+v+';'+d,'vamp medio + defesa menor':P+';'+v2+';'+d},
'b':{'LIVRE vamp menor + defesa menor':v+';'+d,'LIVRE so vamp menor':v}}[sys.argv[1]]
roda(A,6000,'.7',2)
