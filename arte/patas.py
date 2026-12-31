# quatro patas à vista em cada dragão elemental: a pata de trás do outro lado (e, no de Ar, a da frente)
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import json
K=4
TR={0:([(370,340),(370,401),(371,445),(390,475),(438,492),(440,523),(414,549),(412,566),(502,566),(500,546),(480,509),(482,475),(467,442),(450,400),(440,340)],(-80,-4),[[(366,436),(355,478),(343,512),(342,526),(378,505),(378,434)],[(268,437),(311,443),(311,466),(280,458)]]),
1:([(407,350),(407,428),(414,462),(438,486),(488,496),(492,523),(476,536),(476,560),(565,563),(565,536),(538,503),(531,462),(512,435),(500,350)],(-84,-4),[[(329,440),(352,440),(345,470),(332,462)]]),
2:([(400,360),(390,400),(392,440),(415,475),(470,487),(478,510),(470,535),(440,545),(424,583),(478,595),(530,580),(527,500),(515,470),(480,460),(478,435),(460,370)],(-88,-4),[[(378,452),(395,454),(415,480),(470,491),(475,512),(466,533),(430,536),(350,517),(347,492),(360,460)]]),
3:([(420,345),(416,401),(418,449),(445,482),(492,486),(494,509),(476,526),(478,550),(565,550),(563,526),(541,503),(544,455),(512,425),(500,345)],(-86,-4),[[(402,446),(396,475),(391,522),(428,522),(428,446)]])}
J=[]
for nd in range(4):
 m=Image.open(f'rec/drg{nd}.webp').convert('RGBA');W,H=m.size;G=m.resize((W*K,H*K),3)
 def pol(P,b=2):
     q=Image.new('L',G.size,0);ImageDraw.Draw(q).polygon([(x*K,y*K) for x,y in P],fill=255);return q.filter(ImageFilter.GaussianBlur(b))
 def corta(im,q):o=im.copy();o.putalpha(ImageChops.multiply(im.getchannel('A'),q));return o
 velha=pol([(240,398),(262,402),(290,411),(325,421),(324,445),(322,470),(312,500),(305,530),(294,546),(283,551),(268,556),(170,562),(165,520),(240,515),(300,485),(250,460)])
 velha2=pol([(357,456),(364,462),(374,470),(376,488),(344,514),(345,490)])
 tras=corta(G,ImageChops.lighter(velha,velha2))
 perna=corta(G,pol([(296,384),(310,408),(325,420),(324,445),(322,470),(312,502),(303,530),(284,550),(268,551),(252,592),(300,588),(322,597),(342,578),(350,545),(347,520),(345,492),(355,462),(370,412),(382,394),(362,376),(346,346),(328,338),(304,360)]))
 resto=G.copy();al=G.getchannel('A')
 if nd==2:al=ImageChops.subtract(ImageChops.subtract(al,velha),velha2)
 P4,(dx4,dy4),AP=TR[nd];perna4=corta(G,pol(P4))
 for q in AP:al=ImageChops.subtract(al,pol(q,1.5))
 resto.putalpha(al)
 def tom(im,f):r,g,b,a=im.split();return Image.merge('RGBA',[r.point(lambda v:int(v*f[0])),g.point(lambda v:int(v*f[1])),b.point(lambda v:int(v*f[2])),a])
 o=Image.new('RGBA',G.size,(0,0,0,0))
 def poe(im,dx,dy,e=1,ref=(0,0)):
     z=im.resize((int(im.width*e),int(im.height*e)),3);t=Image.new('RGBA',G.size,(0,0,0,0));t.paste(z,(int((ref[0]*(1-e)+dx)*K),int((ref[1]*(1-e)+dy)*K)));o.alpha_composite(t)
 poe(tom(perna4,(.5,.52,.56) if nd!=2 else (.5,.56,.62)),dx4,dy4,.9,(P4[0][0]+50,400))
 if nd==2:poe(tom(perna,(.56,.62,.68)),-108,-8,.9,(335,390))
 o.alpha_composite(resto)
 T={0:'blue water dragon',1:'black and lava fire dragon with flames',2:'white and teal feathered dragon',3:'brown rocky earth dragon with crystals'}[nd]
 cb=(74,74,76) if nd==2 else (198,200,203);w=880 if nd==0 else 816;f=Image.new('RGB',(w,640),cb);t=Image.new('RGBA',G.size,cb+(255,));t.alpha_composite(o);f.paste(t.convert('RGB').resize((W,H),1),((w-W)//2,24));f.save(f'p4_{nd}.png')
 J.append(dict(o=f'q4_{nd}.png',w=w,h=640,s=2200+nd,p=4,ref=f'p4_{nd}.png',t=f"Edit this painting of a {T} standing on four legs. Blend the darker far legs naturally into the body: same skin texture, soft shadow under the belly, correct anatomy, clean joints, no cut edges. All four legs stay visible, each with its own clawed foot on the ground. Keep everything else exactly the same: head, horns, wings, body, tail, legs, pose, colors, light, plain flat background. No smoke, no water, no clouds."))
json.dump(J,open('l138.json','w'))
