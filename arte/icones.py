# itens e cenários: só converte para o tamanho do jogo
import sys,os
from PIL import Image
D='/home/user/duelo/arte/'
for n in sys.argv[1:]:
    im=Image.open(n+'.png').convert('RGB')
    if n.startswith('i_'):im=im.resize((360,round(360*im.height/im.width)),Image.LANCZOS)
    im.save(D+n+'.webp',quality=86,method=6);print(n,os.path.getsize(D+n+'.webp')//1024,'KB')
