import json,math
from PIL import Image,ImageDraw,ImageFilter
T="Painterly fantasy illustration. The top of an old wizard staff: the brown wood twists naturally into a gnarled curled crook made of two intertwined old roots, rounded ends, detailed wood grain and bark, soft highlights from the upper left, crisp edges. Keep exactly the same curled shape, the same lower staff and the same plain light grey background. All wood, no metal, no spear tip, no blade, no crystal, no leaves."
def bez(P,n=60):
    r=[]
    for k in range(n+1):
        t=k/n;Q=P[:]
        while len(Q)>1:Q=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(Q,Q[1:])]
        r.append(Q[0])
    return r
def raiz(d,pts,w0,w1,cor):
    n=len(pts)
    for passo in(0,1,2):
        for i,(x,y) in enumerate(pts):
            w=w0+(w1-w0)*i/n
            if passo==0:q,c,dx=w/2+4,(38,22,14),0
            elif passo==1:q,c,dx=w/2,cor,0
            else:q,c,dx=w/6,tuple(min(255,int(v*1.45)) for v in cor),-w*.17
            d.ellipse((x+dx-q,y+dx*.6-q,x+dx+q,y+dx*.6+q),fill=c)
L=[]
for n,cut,bx,by,w,esp in(('um_45',395,357,400,66,1),('ua_32',492,355,500,52,-1)):
    im=Image.open(f'pt_{n}.png').convert('RGB');f=im.getpixel((60,60));d=ImageDraw.Draw(im);d.rectangle((200,0,480,cut),fill=f)
    s=.92 if n=='um_45' else 1.0;e=esp
    P=lambda L:[(bx+e*x*s,by+y*s) for x,y in L]
    a=bez(P([(0,20),(-30,-90),(-95,-170),(-70,-300),(30,-345)]))+bez(P([(30,-345),(120,-365),(150,-250),(75,-215)]))+bez(P([(75,-215),(20,-195),(15,-255),(50,-268)]),30)
    b=bez(P([(8,20),(50,-60),(20,-130),(-60,-165),(-110,-215)]))+bez(P([(-110,-215),(-135,-250),(-105,-280)]),30)
    raiz(d,b,w*.62,13,(86,56,36));raiz(d,a,w,19,(112,76,50))
    im=im.filter(ImageFilter.GaussianBlur(1.2));im.save(f'gp_{n}.png');L+=[dict(o=f'pn_{n}_{k}.png',w=512,h=512,s=k,p=4,t=T,ref=f'gp_{n}.png') for k in(81,)]
json.dump(L,open('l205.json','w'))
o=Image.new('RGB',(1280,640));[o.paste(Image.open(f'gp_{n}.png'),(i*640,0)) for i,n in enumerate(('um_45','ua_32'))];o.save('../zz.png')
