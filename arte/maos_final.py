import re
from PIL import Image
from poe_perto import anel
k=640/240;anel('apf_1.png','fina_z.png',(76,534,316,774),(196-76)*k,(654-534)*k,7,87*.5*k+8,113*.5*k+8,'apf_1e.png').resize((640,640),Image.LANCZOS).save('mao_maga.png')
t=open('encaixa_dir.py').read()
def r(a,b):
    global t;assert t.count(a)==1,a;t=t.replace(a,b)
i=t.index("# metade de baixo do aro");j=t.index("M=[(258,65)");t=t[:i]+t[j:]
r("Image.open('dirf_121.png')","Image.open('mao_mago.png')")
r("D={'um_45'","""F=[(498,45),(540,60),(585,105),(630,113),(665,150),(720,160),(755,185),(775,225),(795,290),(814,345),(845,378),(885,420),(915,470),(938,540),(950,610),(950,700),(938,800),(912,862),(800,868),(720,866),(640,895),(570,912),(503,916),(500,838),(470,852),(400,880),(340,889),(290,882),(288,918),(255,908),(220,885),(185,862),(145,818),(131,775),(133,720),(100,685),(73,640),(76,600),(97,560),(90,520),(52,475),(50,445),(75,415),(105,390),(115,345),(105,290),(110,245),(140,205),(195,182),(289,173),(320,228),(400,240),(470,265),(492,280),(484,235),(462,190),(446,140),(445,105),(458,70),(480,50)]
F=[(x*2/3,y*2/3) for x,y in F];af=np.asarray(Image.open('mao_maga.png').convert('RGB')).astype(float);am,Mm=a,M
D={'um_45'""")
r("s=.56,c=(394,372)","s=.52,c=(392,370)")
r("ring=((xx-212)/46)**2+((yy-380)/76)**2<1","ring=np.zeros((640,640),bool)")
r("    F=Image.open(n+'_final.png')","    a,M,cx,cy,rg=(am,Mm,325,335,((xx-206)/40)**2+((yy-381)/68)**2<1) if i==0 else (af,FM,262,322,((xx-131)/38)**2+((yy-436)/58)**2<1)\n    F=Image.open(n+'_final.png')")
t=t.replace("F=[(498","FM=[(498").replace("F=[(x*2/3,y*2/3) for x,y in F]","FM=[(x*2/3,y*2/3) for x,y in FM]")
r("np.where(ring[...,None]","np.where(rg[...,None]")
r("c['c'][0]-325*s","c['c'][0]-cx*s");r("c['c'][1]-335*s","c['c'][1]-cy*s")
t=t.replace("_v5.png","_v6.png").replace("zd_{n}","ze_{n}").replace("../rasc.png","../rasc2.png")
open('encaixa2.py','w').write(t)
o=Image.new('RGB',(1280,640));o.paste(Image.open('apf_1e.png'),(0,0));o.paste(Image.open('mao_maga.png'),(640,0));o.save('../rasc.png')
