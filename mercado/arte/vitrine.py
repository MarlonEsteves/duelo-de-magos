import sys
from camadas import *
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
N=[('h_flores','Coroa de rosas',0),('h_estrelas','Tricórnio das estrelas',1),('h_ameixa','Chapéu de ameixa',1),('h_tiara','Tiara da lua',1),('h_dragao','Elmo de dragão',1),('h_coroa','Coroa do rei',2),('h_galhada','Galhada',2),('h_gelo','Coroa de gelo',2),('h_obsidiana','Elmo de obsidiana',2)]
p=int(sys.argv[1]) if 0 else None
def faz(A,o):
    W=Image.new('RGB',(len(A)*440,2*470+56),(12,26,34));D=ImageDraw.Draw(W)
    for i,(k,nm,r) in enumerate(A):
        for j,b in enumerate(('mago_f','maga_f') if i%2 else ('mg3_f','ma3_f')):
            m=monta(b,k);z=np.clip(m['v']/.55,0,1.6)[...,None];c=m['c']*(1-m['k'][...,None])+np.clip(np.float32([.16,.24,.5])*z,0,1)*m['k'][...,None];x=c*m['a'][...,None]+np.float32([.27,.36,.41])*(1-m['a'][...,None]);cx=int(m['N'][0,2]+320*m['N'][0,0]);im=Image.fromarray((np.clip(x,0,1)*255).astype('uint8'));q=Image.new('RGB',(436,466),(69,92,104));q.paste(im,(218-cx,-30));W.paste(q,(i*440+2,j*470+2))
        D.text((i*440+220,968),nm,font=F,fill=['#d3dcde','#6cc3ff','#c79bff'][r],anchor='mm')
    W.save(o)
import os
q=int(os.environ['Q']);faz(N[:5] if q==0 else N[5:],f'../t46/vit{q}.png')
