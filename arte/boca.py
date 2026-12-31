import numpy as np,json
from PIL import Image
# cabeça: (x,y,largura) em fração da pintura recortada
B=dict(m00=(.13,0,.5),m01a=(0,.0,.5),m01b=(.5,.0,.5),m11=(.0,.02,.5),m12=(.24,.24,.32),m20=(.27,.05,.32),m21=(.16,.2,.32),m22=(.26,.1,.26),m32=(.12,.14,.36))
Q={}
for k,(x,y,w) in B.items():
  n=k[:3];g=Image.open(n+'.png').convert('RGB');a=Image.open(f'/home/user/duelo/arte/{n}.webp').convert('RGBA')
  G=np.asarray(g,np.float32);A=np.asarray(a,np.float32);H,W=A.shape[:2];m=A[::6,::6,3]>250;best=(1e18,)
  for oy in range(0,G.shape[0]-H+1):
    for ox in range(0,G.shape[1]-W+1):
      if (oy+ox)%2:continue
      d=np.abs(G[oy:oy+H:6,ox:ox+W:6][m]-A[::6,::6,:3][m]).mean()
      if d<best[0]:best=(d,ox,oy)
  _,ox,oy=best;L=int(W*w);X=ox+int(W*x);Y=max(0,oy+int(H*y));X=max(0,min(X,G.shape[1]-L));Q[k]=[X,Y,L,ox,oy];print(k,best,Q[k])
  g.crop((X,Y,X+L,Y+L)).resize((512,512),3).save(f'bq_{k}.png')
json.dump(Q,open('bq.json','w'))
P={'m00':'this blue sea serpent woman monster','m01a':'every one of these blue hydra heads','m01b':'every one of these blue hydra heads','m11':'this horned fire lion','m12':'this fire phoenix bird','m20':'this white eagle headed harpy','m21':'this white griffin','m22':'this pale green dragon demon','m32':'this stone horned beast'}
W={'m12':'beak','m20':'beak','m21':'beak'}
json.dump([dict(o=f'bf_{k}.png',ref=f'bq_{k}.png',w=512,h=512,s=7,p=4,t=f"Edit the image: {P[k]} now has its {W.get(k,'mouth')} fully closed, {'upper and lower beak pressed together' if k in W else 'lips sealed shut, jaw closed, no open mouth, no tongue visible'}, calm menacing face. Keep the same pose, same head position and size, same eyes, same colours, same painting style, same background, everything else identical") for k in P],open('lb.json','w'))
