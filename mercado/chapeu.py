# separa cada chapéu, já na medida da cabeça padrão (tela 640, cabeça em ref_h_mago_*.png) -> eu/hat_<nome>_<v>.png (RGBA)
import cv2,numpy as np,sys
from PIL import Image
from reg import base
# escala e deslocamento de quem foi pintado maior que a cabeça: (e, olho x, olho y) medidos na pintura
E={'obs_f':(1.22,320,323),'dragao_f':(1.22,321,328),'flores_f':(1.05,320,344),'ameixa_f':(1.02,322,352)}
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
FIXO={'o_ma3':[[(240,232),(262,243),(320,248),(378,243),(400,232),(400,266),(378,272),(320,275),(262,272),(240,266)]],'gelo':[[(232,250),(250,290),(285,282),(355,282),(392,290),(406,250),(372,232),(340,200),(320,135),(300,200),(262,235)]]}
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
    if n=='o_ma3':m[(S<52)&(V>70)&(yy<y1)]=cv2.GC_BGD
    if n in('tiara','o_maga'):m[(((H<16)|(H>170))&(S>38)&(V>80))&cab]=cv2.GC_BGD;m[(d<20)]=cv2.GC_BGD
    for P in FIXO.get(n,[]):
        z=np.zeros((640,640),'uint8');cv2.fillPoly(z,[np.int32(P)],1);m[(z>0)&~pele]=cv2.GC_FGD
    a=np.zeros((1,65));c=a.copy();cv2.setRNGSeed(7);cv2.grabCut(cv2.cvtColor(p.astype('uint8'),cv2.COLOR_RGB2BGR),m,None,a,c,4,cv2.GC_INIT_WITH_MASK);k=((m==1)|(m==3)).astype('uint8')
    # resto da cabeça da pintura grudado na borda de baixo
    if n in('o_mago','o_mg3'):k[((H<16)|(H>172))&(S>60)&(V>35)&(yy>(262 if n=='o_mago' else 282))&(np.abs(xx-320)<100)]=0  # testa na sombra não é chapéu
    if n=='coroa':k[(yy>246+43*((xx-320)/85.)**2)&(np.abs(xx-320)<66)]=0
    # tira ilhas pequenas e fecha furinhos
    N,lb,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(lb,[i for i in range(1,N) if st[i,4]>60]).astype('uint8');inv=1-k;N,lb,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,N):
        if st[i,4]<(500 if n in('coroa','o_ma3','obs','dragao') else 40) and not(n=='coroa' and st[i,1]>y1-60):k[lb==i]=1
    k=acerta_f(n,k,H,S,V,yy,xx)
    A=cv2.GaussianBlur(k.astype('float32'),(0,0),.8);A=np.clip((A-.3)/.5,0,1)
    return b,p,A
def area(P):
    z=np.zeros((640,640),'uint8');cv2.fillPoly(z,[np.int32(P)],1);return z>0
def acerta_f(n,k,H,S,V,yy,xx):
    """acertos de frente, peça por peça: falhas que o recorte automático deixa"""
    k=k.copy();q=(H<16)|(H>172)
    if n=='gelo':
        k[area([(236,192),(243,203),(255,215),(270,221),(285,214),(292,205),(292,240),(240,240)])]=1
        k[(yy>288+24*((xx-322)/60.)**2)&(np.abs(xx-322)<62)]=0;k[q&(S>60)&(yy>270)]=0
        k[area([(266,291),(266,304),(250,310),(242,310),(253,298)])]=0;k[area([(376,290),(376,304),(394,310),(403,310),(391,298)])]=0
    if n=='dragao':  # focinho inteiro com os dentes, e nada do rosto da pintura dentro da abertura
        g=lambda P:[((x-321)/1.22+320,(y-328)/1.22+349) for x,y in P]
        ouro=(H>=15)&(H<34)&(S>105)&(V>95);den=(S<75)&(V>120);ver=(H>160)&(S>110)
        k[area(g([(243,300),(300,312),(300,440),(262,440)]))&~ouro&~ver]=0;k[area(g([(342,312),(396,300),(382,440),(342,440)]))&~ouro&~ver]=0
        b=area(g([(290,300),(352,300),(352,312),(348,339),(341,340),(333,334),(324,347),(313,347),(307,339),(303,330),(302,338),(295,336)]))
        z=cv2.morphologyEx((b&(den|ver|(V<45)&(yy<345))).astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3)));k[b]=np.maximum(k&(yy<340),z)[b]
    return k
def acerta_c(n,k,H,S,V,yy,xx):
    """acertos de costas"""
    k=k.copy()
    if n=='coroa':k[area([(334,216),(353,216),(353,239),(334,239)])]=1
    if n=='gelo':k[area([(326,224),(356,226),(356,249),(326,249)])]=1;k[yy>250]=0
    if n=='flores':k[area([(275,164),(304,165),(314,176),(319,186),(326,190),(345,200),(350,222),(345,236),(300,233),(285,226),(268,212)])]=1
    if n=='galhada':k[area([(288,228),(298,212),(320,206),(342,209),(356,222),(346,236),(325,239),(297,241)])&(S<70)]=0
    return k
def costas(n):
    """chapéu visto de costas, separado do cabelo"""
    p=np.asarray(Image.open(f'h_{n}_c.png').convert('RGB')).astype('float32');f=np.median(np.concatenate([p[:20].reshape(-1,3),p[:,:12].reshape(-1,3)]),0);fb=np.abs(p-f).max(2);hs=cv2.cvtColor(p.astype('uint8'),cv2.COLOR_RGB2HSV).astype(int);H,S,V=hs[...,0],hs[...,1],hs[...,2];yy,xx=np.mgrid[:640,:640];den=fb>24
    # cabelo: claro e sem cor, dentro da coluna da cabeça
    cab=(S<46)&(V>95)&(np.abs(xx-324)<112)&(yy>{'flores':150,'tiara':150,'o_maga':150}.get(n,232));m=np.full((640,640),cv2.GC_PR_BGD,'uint8');m[den&~cab]=cv2.GC_PR_FGD;m[den&(S>90)]=cv2.GC_FGD;m[cab&(S<30)]=cv2.GC_BGD
    fim={'tric21':300,'ameixa':445,'dragao':450,'obs':500,'tiara':290,'o_maga':258,'flores':285,'coroa':260,'galhada':300,'gelo':256,'o_mago':312,'o_mg3':328,'o_ma3':256}[n];m[yy>fim]=cv2.GC_BGD;m[~den&(cv2.GaussianBlur(fb,(0,0),2)<13)]=cv2.GC_BGD
    if n in('gelo','o_maga'):m[den&(yy<fim-4)&(yy>{'gelo':190,'o_maga':232}[n])&(np.abs(xx-324)<(64 if n=='gelo' else 60))]=cv2.GC_FGD
    if n=='obs':m[yy>470]=cv2.GC_BGD
    if n=='flores':m[den&(yy<232)]=cv2.GC_FGD;m[((xx-327)/40.)**2+((yy-152)/24.)**2<1]=cv2.GC_BGD;m[(S<46)&(yy>232)]=cv2.GC_BGD
    if n in('o_ma3','coroa'):m[(S<50)&(V>90)]=cv2.GC_BGD
    if n=='o_maga':z=np.zeros((640,640),'uint8');cv2.fillPoly(z,[np.int32([(269,237),(290,231),(325,229),(360,231),(385,237),(385,250),(360,243),(325,240),(290,243),(269,250)])],1);return p,np.clip((cv2.GaussianBlur(z.astype('float32'),(0,0),.8)-.3)/.5,0,1)
    if n=='tiara':
        q=235-40*((xx-325)/74.)**2;m[(np.abs(yy-q)<4.5)&(np.abs(xx-325)<78)]=cv2.GC_FGD
    if n in('dragao','obs'):m[(yy>(305 if n=='dragao' else 300))&(np.abs(xx-322)>34)]=cv2.GC_BGD
    a=np.zeros((1,65));c=a.copy();cv2.setRNGSeed(7);cv2.grabCut(cv2.cvtColor(p.astype('uint8'),cv2.COLOR_RGB2BGR),m,None,a,c,4,cv2.GC_INIT_WITH_MASK);k=((m==1)|(m==3)).astype('uint8');N,lb,st,_=cv2.connectedComponentsWithStats(k);k=np.isin(lb,[i for i in range(1,N) if st[i,4]>40]).astype('uint8');N,lb,st,_=cv2.connectedComponentsWithStats(1-k)
    for i in range(1,N):
        if st[i,4]<(900 if n in('obs','dragao','flores') else 30):k[lb==i]=1
    k=acerta_c(n,k,H,S,V,yy,xx)
    return p,np.clip((cv2.GaussianBlur(k.astype('float32'),(0,0),.8)-.3)/.5,0,1)
if __name__=='__main__':
    L=sys.argv[2:];v=sys.argv[1];W=Image.new('RGB',(5*420,-(-len(L)//5)*420),(70,120,90))
    for i,n in enumerate(L):
        b,p,A=chap(n,v) if v=='f' else (0,*costas(n));o=p*A[...,None]+np.float32([70,120,90])*(1-A[...,None]);W.paste(Image.fromarray(o.astype('uint8')).crop((0,0,640,640)).resize((420,420)),(i%5*420,i//5*420))
    W.save('../t46/seg1.png')
