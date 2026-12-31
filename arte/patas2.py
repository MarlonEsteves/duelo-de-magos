# patas que faltavam: Mantícora (n21), Cérbero (n11), Escaravelho (n10). Guias para a repintura
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import json,os
K=4;D='/home/user/duelo/arte/';J=[]
def faz(n,sx,ox,oy,y0,legs,apaga,nome,txt,cb=(198,200,203)):
    r=f'rec/{n}.webp'
    if not os.path.exists(r):open(r,'wb').write(open(D+n+'.webp','rb').read())
    m=Image.open(r).convert('RGBA');W,H=m.size;G=m.resize((W*K,H*K),3);T=lambda P:[((x-ox)/sx,(y-oy)/sx+y0) for x,y in P]
    def pol(P,b=2):q=Image.new('L',G.size,0);ImageDraw.Draw(q).polygon([(x*K,y*K) for x,y in T(P)],fill=255);return q.filter(ImageFilter.GaussianBlur(b))
    B=60;o=Image.new('RGBA',((W+2*B)*K,(H+2*B)*K),(0,0,0,0))
    for P,dx,dy,e,f in legs:
        z=G.copy();z.putalpha(ImageChops.multiply(G.getchannel('A'),pol(P)));r_,g,b,a=z.split();z=Image.merge('RGBA',[c.point(lambda v,k=k:int(v*k)) for c,k in zip((r_,g,b),f)]+[a]);cx,cy=T([P[0]])[0];z=z.resize((int(z.width*e),int(z.height*e)),3);t=Image.new('RGBA',o.size,(0,0,0,0));t.paste(z,(int((cx*(1-e)+dx+B)*K),int((cy*(1-e)+dy+B)*K)));o.alpha_composite(t)
    al=G.getchannel('A')
    for P in apaga:al=ImageChops.subtract(al,pol(P,1.5))
    R=G.copy();R.putalpha(al);t=Image.new('RGBA',o.size,(0,0,0,0));t.paste(R,(B*K,B*K));o.alpha_composite(t);bg=Image.new('RGBA',o.size,cb+(255,));bg.alpha_composite(o)
    w=(W+2*B)//16*16;h=(H+2*B)//16*16;bg.convert('RGB').resize((W+2*B,H+2*B),1).crop((0,0,w,h)).save(f'p4_{n}.png')
    J.append(dict(o=f'q4_{n}.png',w=w,h=h,s=2300,p=4,ref=f'p4_{n}.png',t=f"Edit this painting of {nome}. {txt} Same skin texture, soft shadow under the belly, correct anatomy, clean joints, no cut edges. Keep everything else exactly the same: head, body, tail, pose, colors, light, plain flat light grey background."))
esc=(.55,.58,.64)
faz('n21',.979,0,18,252,[([(300,120),(352,118),(364,150),(332,190),(292,240),(280,302),(250,307),(163,314),(158,273),(213,233),(253,185),(285,150)],-88,-16,.9,esc)],[],'a white lion manticore with bat wings and a scorpion tail, walking on four legs','Blend the darker far front leg on the left naturally into the chest behind the mane. All four legs stay visible, each with its own clawed paw on the ground.')
faz('n11',.986,0,518,270,[([(450,540),(470,640),(500,665),(526,690),(529,745),(510,765),(510,795),(590,795),(588,765),(564,735),(562,660),(545,600),(535,540)],-112,-8,.9,(.6,.55,.55))],[[(434,655),(432,690),(412,742),(397,774),(371,777),(380,745),(402,690),(417,640),(430,612),(447,640)],[(300,616),(345,616),(350,674),(320,670),(300,652)]],'a black three headed hellhound standing on four legs','Blend the darker far hind leg naturally under the belly. All four legs stay visible, each with its own paw on the ground.')
es=[(800,555),(835,560),(880,575),(880,600),(810,600),(790,640),(765,665),(745,692),(730,710),(670,710),(670,678),(725,650),(770,610)];di=[(1085,560),(1150,545),(1170,560),(1215,600),(1235,640),(1240,665),(1300,688),(1298,708),(1250,702),(1195,682),(1155,620),(1150,600),(1085,600)];ce=[(955,550),(1015,550),(1015,640),(1000,700),(1003,725),(985,747),(960,725),(962,690)]
faz('n10',1,660,518,185,[(es,92,-10,.88,esc),(ce,78,-14,.88,esc),(di,-84,-10,.88,esc)],[],'a black and gold lava scarab beetle with six legs','Blend the three darker far legs naturally under the shell. All six legs stay visible, each with its own claw on the ground.')
g=Image.open('/home/user/duelo/arte/m21.webp').convert('RGBA');q=Image.new('RGBA',(784,720),(198,200,203,255));q.alpha_composite(g,(40,60));q.convert('RGB').save('p4_m21.png');open('rec/m21.webp','wb').write(open(D+'m21.webp','rb').read())
T="Fantasy creature concept painting of a griffin: head, beak and white feathered mane of an eagle with small pointed ears, body of a big muscular pale grey lion, a quadruped standing on all four legs in side view facing left, two front eagle legs with brown scaly talons and black claws, two strong hind lion legs with paws, all four legs clearly visible and apart from each other on the ground, two enormous raised white and grey feathered wings, lion tail with feather tuft, golden eyes, beak closed, full body, detailed painterly rendering, dark outlines, plain flat light grey background, no text."
J+=[dict(o=f'q4_m21_{s}.png',w=800,h=704,s=s,p=4,t=T) for s in(2401,2402)]
json.dump(J,open('l139.json','w'))
