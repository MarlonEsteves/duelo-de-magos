# separa cada chapéu, já na medida da cabeça padrão (tela 640, cabeça em ref_h_mago_*.png) -> eu/hat_<nome>_<v>.png (RGBA)
import cv2,numpy as np,sys
from PIL import Image
from reg import base
# escala e deslocamento de quem foi pintado maior que a cabeça: (e, olho x, olho y) medidos na pintura
E={'obs_f':(1.36,320,323),'dragao_f':(1.35,321,328),'flores_f':(1.05,320,344),'ameixa_f':(1.02,322,352)}
OLHO=(320,349)
LIM={'f':352}
def leva(n,v):
    b=base(v);p=np.asarray(Image.open(f'h_{n}_{v}.png').convert('RGB')).astype('float32')
    if f'{n}_{v}' in E:
        e,x,y=E[f'{n}_{v}'];M=np.float32([[1/e,0,OLHO[0]-x/e],[0,1/e,OLHO[1]-y/e]]);bg=[float(z) for z in np.median(p[:8].reshape(-1,3),0)];p=cv2.warpAffine(p,M,(640,640),flags=cv2.INTER_AREA if e>1.2 else cv2.INTER_CUBIC,borderValue=bg)
    return b.astype('float32'),np.clip(p,0,255)

# linha de baixo do chapéu na frente do rosto: abaixo dela, na faixa do rosto, nada é chapéu. fecha = esconde a cabeça acima do chapéu
ROSTO={'tiara':318,'o_maga':306,'flores':300,'coroa':300,'gelo':306,'o_ma3':296,'galhada':338,'ameixa':338,'o_mago':330,'o_mg3':345,'tri':335,'obs':335,'dragao':347}
ABA=('ameixa','o_mago','o_mg3')
FIXO={'o_ma3':[[(238,226),(262,238),(320,242),(378,238),(402,226),(402,268),(378,280),(320,286),(262,280),(238,268)]],'gelo':[[(232,250),(250,290),(285,282),(355,282),(392,290),(406,250),(372,232),(340,200),(320,135),(300,200),(262,235)]]}
ELMO=('obs','dragao');EXATO=('tiara','o_maga','coroa','gelo','o_ma3','galhada')
def chap(n,v,alfa=None):
    b,p=leva(n,v);q0=n.replace('21','').replace('5','') if n.startswith('tri') else n;f=lambda q:np.median(np.concatenate([q[:20].reshape(-1,3),q[:,:12].reshape(-1,3)]),0)
    fb=np.abs(p-f(p)).max(2);hs=cv2.cvtColor(p.astype('uint8'),cv2.COLOR_RGB2HSV).astype(int);H,S,V=hs[...,0],hs[...,1],hs[...,2];yy,xx=np.mgrid[:640,:640]
    pele=((H<13)|(H>175))&(S>60)&(S<200)&(V>70);cin=(S<42)&(V>60);d=cv2.GaussianBlur(np.abs(p-b).max(2),(0,0),1.2);den=fb>26
    m=np.full((640,640),cv2.GC_PR_BGD,'uint8')
    y1=ROSTO[q0];cab=np.abs(b-f(b)).max(2)>26
    if n in EXATO:
        m[(d>26)&den]=cv2.GC_PR_FGD;m[(d>60)&den&(yy<y1)]=cv2.GC_FGD;m[(d<10)]=cv2.GC_BGD
    else:
        m[den&~cab]=cv2.GC_PR_FGD;m[den&cab&~pele&~cin]=cv2.GC_PR_FGD;m[den&(yy<y1-70)]=cv2.GC_FGD
    m[~den&(cv2.GaussianBlur(fb,(0,0),2)<14)]=cv2.GC_BGD
    if n in ELMO:
        ys=[y1,350,455];  # abertura do rosto: entre as abas do elmo
        m[(np.abs(xx-320)<44)&(yy>y1)]=cv2.GC_BGD;m[yy>448]=cv2.GC_BGD
    elif n in ABA or n.startswith('tri'):
        m[(yy>y1)&(np.abs(xx-320)<92)]=cv2.GC_BGD;m[yy>y1+(95 if n=='o_mg3' else 66)]=cv2.GC_BGD;m[(pele|((S<60)&(V>45)))&cab&(yy>y1-75)&(np.abs(xx-320)<104)]=cv2.GC_BGD
    else:m[(yy>y1)]=cv2.GC_BGD
    if n in('coroa','o_ma3','galhada','flores'):m[(pele|cin)&cab&((d<70)|(n!='flores'))&(yy>(250 if n=='flores' else 0))]=cv2.GC_BGD
    if n in('tiara','o_maga'):m[pele&cab]=cv2.GC_BGD;m[(d<20)]=cv2.GC_BGD
    for P in FIXO.get(n,[]):
        z=np.zeros((640,640),'uint8');cv2.fillPoly(z,[np.int32(P)],1);m[(z>0)&~pele]=cv2.GC_FGD
    a=np.zeros((1,65));c=a.copy();cv2.grabCut(cv2.cvtColor(p.astype('uint8'),cv2.COLOR_RGB2BGR),m,None,a,c,4,cv2.GC_INIT_WITH_MASK);k=((m==1)|(m==3)).astype('uint8')
    # tira ilhas pequenas e fecha furinhos
    N,lb,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(lb,[i for i in range(1,N) if st[i,4]>60]).astype('uint8');inv=1-k;N,lb,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,N):
        if st[i,4]<40:k[lb==i]=1
    A=cv2.GaussianBlur(k.astype('float32'),(0,0),.8);A=np.clip((A-.3)/.5,0,1)
    return b,p,A
if __name__=='__main__':
    L=sys.argv[2:];v=sys.argv[1];W=Image.new('RGB',(5*420,-(-len(L)//5)*420),(70,120,90))
    for i,n in enumerate(L):
        b,p,A=chap(n,v);o=p*A[...,None]+np.float32([70,120,90])*(1-A[...,None]);W.paste(Image.fromarray(o.astype('uint8')).crop((0,0,640,640)).resize((420,420)),(i%5*420,i//5*420))
    W.save('../t46/seg1.png')
