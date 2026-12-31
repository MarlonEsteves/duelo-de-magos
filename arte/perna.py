# ajuste fino: engrossa só as pernas finas, com passagem suave. o resto da pintura fica igual ao original
import sys,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
e,s=sys.argv[1:3];im=np.asarray(Image.open(e).convert('RGB'),float);H,W=im.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(float)
dx=np.zeros((H,W));sm=lambda v,a,b:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
# eixo da perna por altura: (y, x), meia largura, ganho
for eixo,r,g in[([(.64,.315),(.75,.318),(.86,.312)],.036,.34),([(.74,.655),(.80,.665),(.88,.672)],.036,.20)]:
    ys=[a for a,_ in eixo];cx=np.interp(Y/H,ys,[b for _,b in eixo]);d=X/W-cx;k=sm(Y/H,ys[0]-.03,ys[0]+.05)*(1-sm(Y/H,ys[-1]-.01,ys[-1]+.06))
    dx+=-d*g/(1+g)*np.exp(-(np.abs(d)/(r*1.55))**4)*k*W
o=np.dstack([map_coordinates(im[...,c],[Y,X+dx],order=3,mode='nearest') for c in range(3)])
Image.fromarray(o.clip(0,255).astype(np.uint8)).save(s)
