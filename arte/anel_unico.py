import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
a=Image.open('ap_1e.png').convert('RGB');S=3;m=Image.new('L',(640*S,640*S));e=Image.new('L',(640*S,640*S));ImageDraw.Draw(e).ellipse(((296-121)*S,(322-155)*S,(296+121)*S,(322+155)*S),fill=255);e=e.rotate(7,center=(296*S,322*S));d=ImageDraw.Draw(m)
d.polygon([(x*S,y*S) for x,y in[(279,99),(330,93),(374,95),(364,130),(352,190),(262,185),(266,150)]],fill=255);d.polygon([(x*S,y*S) for x,y in[(296,470),(385,438),(404,470),(436,520),(436,534),(390,541),(340,539),(318,515)]],fill=255)
m.paste(255,(0,0),e);m=m.resize((640,640),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8));an=a.convert('RGBA');an.putalpha(m);an.save('anel_solto.png')
def por(mao,velho,cx,cy,esc,rot,saida):
    b=cv2.imread(mao)
    if velho:
        k=np.zeros(b.shape[:2],'uint8');cv2.fillPoly(k,[np.array(velho)],255);b=cv2.inpaint(b,k,5,cv2.INPAINT_TELEA)
    b=Image.fromarray(b[...,::-1].copy()).convert('RGBA');w=round(640*esc);r=an.rotate(rot,resample=Image.BICUBIC,center=(300,318)).resize((w,w),Image.LANCZOS);o=(round(cx-300*esc),round(cy-318*esc))
    s=Image.new('RGBA',b.size);k=Image.new('RGBA',(w,w),(62,20,12,0));k.putalpha(r.getchannel('A').point(lambda v:v*.75));s.paste(k,(o[0]+round(14*esc),o[1]+round(10*esc)));s=s.filter(ImageFilter.GaussianBlur(max(2,18*esc)));b=Image.alpha_composite(b,s);t=Image.new('RGBA',b.size);t.paste(r,o);Image.alpha_composite(b,t).convert('RGB').resize((640,640),Image.LANCZOS).save(saida)
por('dirf_121.png',[(200,312),(232,312),(234,330),(228,345),(238,370),(236,400),(250,436),(246,446),(214,442),(204,415),(186,408),(176,385),(182,352),(200,338)],204,381,.297,0,'mao_mago.png')
por('fina_z.png',None,193,655,.355,-14,'mao_maga.png')
t=open('encaixa2.py').read()
def r(a,b):
    global t
    if b in t:return
    assert t.count(a)==1,a;t=t.replace(a,b)
r("(570,912),(503,916),(500,838)","(575,908),(540,905),(515,890),(503,865),(500,838)");r("(290,882),(288,918),(255,908)","(290,882),(284,900),(262,905),(240,898)")
r("(195,182),(289,173),(320,228)","(195,184),(240,184),(275,195),(300,212),(322,230)")
open('encaixa2.py','w').write(t)
