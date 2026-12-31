from PIL import Image,ImageDraw
W=Image.new('RGB',(1800,1300),(60,70,80));d=ImageDraw.Draw(W)
# caixa da cabeça em fração da imagem
for i in range(11):
    a=Image.open(f'/home/user/duelo/arte/mago{i}.webp').convert('RGBA');w,h=a.size
    import numpy as np
    A=np.asarray(a)[...,3];
    # topo da figura perto do centro
    cx={0:.62}.get(i,None)
    if cx is None:
        top=[np.argmax(A[:,x]>128) if (A[:,x]>128).any() else h for x in range(w)];
        cx=.5
    S=130;x0=int(w*cx-S/2);y0=0
    H=170;c=a.crop((x0,y0,x0+S,y0+H)).resize((S*3,H*3),Image.LANCZOS)
    X,Y=(i%5)*360,(i//5)*430
    c=c.crop((0,0,355,425));W.paste(c,(X,Y),c)
    for g in range(0,355,60):d.line((X+g,Y,X+g,Y+425),fill=(255,255,255));d.text((X+g+1,Y),str(x0+g//3),fill=(255,255,0))
    for g in range(0,425,60):d.line((X,Y+g,X+355,Y+g),fill=(255,255,255));d.text((X,Y+g+1),str(g//3),fill=(0,255,0))
    d.text((X+300,Y+12),f'm{i}',fill=(255,0,0))
W.save('ol.png')
