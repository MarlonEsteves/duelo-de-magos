# dragão de Ar: põe a pata da frente que faltava e recua a pata de trás do outro lado
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import json
K=4;m=Image.open('/home/user/duelo/arte/drg2.webp').convert('RGBA');W,H=m.size;G=m.resize((W*K,H*K),3)
def pol(P,b=2):
    q=Image.new('L',G.size,0);ImageDraw.Draw(q).polygon([(x*K,y*K) for x,y in P],fill=255);return q.filter(ImageFilter.GaussianBlur(b))
def corta(im,q):o=im.copy();o.putalpha(ImageChops.multiply(im.getchannel('A'),q));return o
velha=pol([(240,398),(262,402),(290,411),(325,421),(324,445),(322,470),(312,500),(305,530),(294,546),(283,551),(268,556),(170,562),(165,520),(240,515),(300,485),(250,460)])
velha2=pol([(357,456),(364,462),(374,470),(376,488),(344,514),(345,490)])
tras=corta(G,ImageChops.lighter(velha,velha2))
perna=corta(G,pol([(296,384),(310,408),(325,420),(324,445),(322,470),(312,502),(303,530),(284,550),(268,551),(252,592),(300,588),(322,597),(342,578),(350,545),(347,520),(345,492),(355,462),(370,412),(382,394),(362,376),(346,346),(328,338),(304,360)]))
resto=G.copy();resto.putalpha(ImageChops.subtract(ImageChops.subtract(G.getchannel('A'),velha),velha2))
def tom(im,f):r,g,b,a=im.split();return Image.merge('RGBA',[r.point(lambda v:int(v*f[0])),g.point(lambda v:int(v*f[1])),b.point(lambda v:int(v*f[2])),a])
o=Image.new('RGBA',G.size,(74,74,76,255))
def poe(im,dx,dy,e=1,ref=(0,0)):
    z=im.resize((int(im.width*e),int(im.height*e)),3);t=Image.new('RGBA',G.size,(0,0,0,0));t.paste(z,(int((ref[0]*(1-e)+dx)*K),int((ref[1]*(1-e)+dy)*K)));o.alpha_composite(t)
poe(tras,92,-2);poe(tom(perna,(.56,.62,.68)),-108,-8,.9,(335,390));o.alpha_composite(resto)
f=Image.new('RGB',(768,640),(74,74,76));z=o.convert('RGB').resize((W,H),1);f.paste(z,(16,20));f.save('ar4.png')
json.dump([dict(o='ar4p.png',w=768,h=640,s=2101,p=4,ref='ar4.png',t="Edit this painting of a white and teal feathered dragon standing on four legs. Blend the darker far front leg on the left naturally into the chest and shoulder: same scales, soft shadow, correct anatomy, clean joint. Remove any hard cut edges between the legs under the belly. Keep both front legs, both hind legs and everything else exactly the same: head, horns, mane, wings, feathers, tail, colors, light, plain flat dark grey background. No smoke, no clouds.")],open('l137.json','w'))
