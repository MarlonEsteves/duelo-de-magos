# encaixa cada pintura de chapéu na cabeça padrão (escala e posição pelo rosto / cabelo) e tira só o chapéu
import cv2,numpy as np,sys
from PIL import Image
def base(v):
    return np.asarray(Image.open(f'ref_h_mago_{v}.png').convert('RGB')).astype('uint8')
def reg(nome,v):
    b=base(v);p=np.asarray(Image.open(f'h_{nome}_{v}.png').convert('RGB')).astype('uint8');gb=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY);gp=cv2.cvtColor(p,cv2.COLOR_RGB2GRAY)
    # janela fiel: bigode, barba e fios (frente) ou a ponta do cabelo (costas), que o chapéu não cobre
    x0,x1,y0,y1=(190,455,400,620) if v=='f' else JC
    T=gb[y0:y1,x0:x1];best=(-1,)
    for e in np.arange(.6,1.5,.02):
        t=cv2.resize(T,None,fx=e,fy=e,interpolation=cv2.INTER_AREA)
        if t.shape[0]>gp.shape[0] or t.shape[1]>gp.shape[1]:continue
        r=cv2.matchTemplate(gp,t,cv2.TM_CCOEFF_NORMED);_,m,_,l=cv2.minMaxLoc(r)
        if m>best[0]:best=(m,e,l)
    m,e,l=best;M=np.float32([[e,0,l[0]-e*x0],[0,e,l[1]-e*y0]]);return m,e,M,b,p
if __name__=='__main__':
    for n in sys.argv[1:]:
        m,e,M,_,_=reg(n,'f');print(n,round(m,3),round(e,2),M[:,2].round(1))
