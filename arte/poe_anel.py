import numpy as np
from PIL import Image,ImageFilter,ImageDraw
# anel recortado: engaste e ombros do aro, girado para abraçar o dedo
r=Image.open('anel_final.png').convert('RGB');h=640
m=Image.new('L',(h,h));d=ImageDraw.Draw(m);d.ellipse((221,122,421,378),fill=255);d.polygon([(130,245),(240,160),(405,160),(515,245),(515,315),(405,330),(240,330),(130,315)],fill=255)
a=np.asarray(r).astype(int);fundo=(abs(a-a[20,20]).sum(2)<40)&(a.max(2)-a.min(2)<14);mm=np.asarray(m.filter(ImageFilter.GaussianBlur(2))).copy();mm[fundo]=0
r.putalpha(Image.fromarray(mm).filter(ImageFilter.MedianFilter(5)));r=r.crop((125,115,520,385))
# n: recorte da mão do cajado, ponto do dedo (em 640), giro, largura do aro ; recorte do livro, ponto e raio do anel velho
D={'um_45':((80,250),(135,184),68,84,(340,360),(251,340),(46,40)),'ua_32':((85,255),(174,220),72,72,(310,360),None,None)}
for n,(c,p,g,w,c2,p2,rr) in D.items():
    im=Image.open(n+'.png').convert('RGB');K=4;big=im.resize((im.width*K,im.height*K),Image.LANCZOS) # 4x = escala do recorte de 640
    nv=Image.open(f'nova_{n}_1.png').convert('RGB').resize((640,640),Image.LANCZOS);ve=big.crop((c2[0]*K,c2[1]*K,c2[0]*K+640,c2[1]*K+640))
    L=[(p2,rr)] if p2 else [((338,338),(38,34)),((244,312),(26,26))]
    for q,(ax,ay) in L:
        k=Image.new('L',(640,640));ImageDraw.Draw(k).ellipse((q[0]-ax,q[1]-ay,q[0]+ax,q[1]+ay),fill=255);k=k.filter(ImageFilter.GaussianBlur(7));ve.paste(nv,(0,0),k)
    if n=='ua_32':
        k=Image.new('L',(640,640));ImageDraw.Draw(k).ellipse((330,331,362,359),fill=255);ve.paste(ve.crop((0,0,640,614)),(-3,26),k.filter(ImageFilter.GaussianBlur(4)).crop((0,26,640,640)))
    big.paste(ve,(c2[0]*K,c2[1]*K))
    an=r.resize((w,round(w*r.height/r.width)),Image.LANCZOS).rotate(-g,expand=True,resample=Image.BICUBIC)
    x=c[0]*K+p[0]-an.width//2;y=c[1]*K+p[1]-an.height//2
    s=Image.new('RGBA',an.size,(25,8,5,0));s.putalpha(an.getchannel('A').point(lambda v:v*.55));T=Image.new('RGBA',big.size);T.paste(s,(x+4,y+5));T=T.filter(ImageFilter.GaussianBlur(4))
    big=Image.alpha_composite(big.convert('RGBA'),T);big.alpha_composite(an,(x,y));big=big.convert('RGB')
    big.resize((im.width*2,im.height*2),Image.LANCZOS).save(n+'_anel.png')
    big.crop((c[0]*K,c[1]*K+80,c[0]*K+320,c[1]*K+400)).save(n+'_z0.png');big.crop((c2[0]*K+100,c2[1]*K+130,c2[0]*K+500,c2[1]*K+530)).save(n+'_z1.png')
o=Image.new('RGB',(1600,400))
for i,f in enumerate(['um_45_z0','um_45_z1','ua_32_z0','ua_32_z1']):o.paste(Image.open(f+'.png').resize((400,400),3),(i*400,0))
o.save('../zz.png')
