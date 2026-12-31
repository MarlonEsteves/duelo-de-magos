# junta as insígnias num arquivo só: 4 colunas x 3 linhas, na ordem dos reinos
from PIL import Image
import numpy as np,glob,sys
sys.path.insert(0,'arte');D='/home/user/duelo/arte/'
O=['b0','b1','dru','gua','b2','fei','arc','b3','pir','tem','cle','b4'];q=Image.new('RGBA',(4*224,3*224))
for i,n in enumerate(O):
    m=Image.open((('bk46/' if n[0]=='b' and len(n)==2 else 'corte/')+n+'.webp')).convert('RGBA');m=m.crop(m.getbbox());m.thumbnail((216,216),Image.LANCZOS);q.paste(m,(i%4*224+(224-m.width)//2,i//4*224+(224-m.height)//2),m)
q.save(D+'ins.webp',quality=88,method=6);print('ins ok')
