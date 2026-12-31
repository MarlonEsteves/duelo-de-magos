# o corpo da Mutação: a mesma figura, com olhos brilhando e veias escuras no rosto
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np,random,math,shutil,os
D='/home/user/duelo/arte/'
O={0:[(290,109)],1:[(271,87),(301,87)],2:[(307,103),(337,103)],3:[(301,134),(329,134)],4:[(245,52),(269,52)],5:[(239,55),(266,55)],6:[(247,55),(273,55)],7:[(250,95),(269,95)],8:[(253,84),(275,84)],9:[(263,54),(285,54)],10:[(248,55),(274,55)]}
def veia(d,x,y,a,n,w,k,R):
    for _ in range(n):
        nx=x+math.cos(a)*k*2.6;ny=y+math.sin(a)*k*2.6
        d.line((x*4,y*4,nx*4,ny*4),fill=int(235*min(1,w/1.0+.35)),width=max(2,int(w*4)));x,y=nx,ny;a+=R.uniform(-.55,.55);w*=.9
        if R.random()<.28 and n>3:veia(d,x,y,a+R.choice((-.8,.8)),n//2,w*.75,k,R)
for i,E in O.items():
    a=Image.open(D+f'mago{i}.webp').convert('RGBA');w,h=a.size;R=random.Random(7+i);al=a.getchannel('A');rgb=a.convert('RGB')
    k=(E[1][0]-E[0][0])/25 if len(E)>1 else 1
    v=Image.new('L',(w*4,h*4),0);d=ImageDraw.Draw(v)
    cx=sum(e[0] for e in E)/len(E)
    for ex,ey in E:
        s=1 if ex>=cx else -1
        if len(E)<2:s=-1
        for ang in(.35,.8,1.25,1.7,-.5):veia(d,ex+s*2*k,ey+1.5*k,ang if s>0 else math.pi-ang,R.randint(5,8) if ang>0 else 4,1.15*k,k,R)
        d.ellipse([(ex-6.5*k)*4,(ey-4*k)*4,(ex+6.5*k)*4,(ey+5*k)*4],fill=150)
    v=v.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.35))
    if i in(5,):  # o pano cobre o rosto
        z=Image.new('L',(w,h),0);ImageDraw.Draw(z).rectangle((226,40,281,66),fill=255);v=ImageChops.multiply(v,z)
    rgb=Image.composite(Image.new('RGB',(w,h),(14,6,16)),rgb,v)
    g=Image.new('RGB',(w,h));dg=ImageDraw.Draw(g)
    for ex,ey in E:dg.ellipse((ex-6*k,ey-4*k,ex+6*k,ey+4*k),fill=(190,220,30))
    g=g.filter(ImageFilter.GaussianBlur(3.2*k));rgb=ImageChops.screen(rgb,g)
    c=Image.new('RGB',(w*4,h*4));dc=ImageDraw.Draw(c)
    for ex,ey in E:dc.ellipse(((ex-4.2*k)*4,(ey-1.9*k)*4,(ex+4.2*k)*4,(ey+1.9*k)*4),fill=(255,250,120))
    rgb=ImageChops.lighter(rgb,c.resize((w,h),Image.LANCZOS))
    rgb.putalpha(al);rgb.save(D+f'mago{i}x.webp',quality=88)
    if os.path.exists(D+f'mago{i}m.webp'):shutil.copy(D+f'mago{i}m.webp',D+f'mago{i}xm.webp')
