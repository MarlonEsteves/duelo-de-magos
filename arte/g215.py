import json
from PIL import Image,ImageDraw,ImageFilter
im=Image.open('eremir_b1.png').convert('RGB');b=(425,310,565,450);c=im.crop(b).resize((640,640),Image.LANCZOS);k=640/140
P=lambda x,y:((430+x*.325-b[0])*k,(320+y*.325-b[1])*k)
# quarto dedo, entre os dois da direita, por tras deles
base=c.copy();d=ImageDraw.Draw(c)
pts=[P(252,205),P(272,240),P(284,275),P(286,318)]
for w,cor in((58,(40,28,26)),(48,(176,150,132))):
    d.line(pts,fill=cor,width=w,joint='curve');[d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=cor) for x,y in(pts[1],pts[2],pts[3])]
d.line([(x-9,y) for x,y in pts],fill=(205,180,160),width=14,joint='curve')
c.save('gh_eremir.png');c.save('../rasc.png')
T="Painterly realistic dark fantasy illustration, close up of an old pale left hand stretched toward the viewer in a spell casting gesture, palm visible, thumb pointing right and exactly four separate fingers curved downward, wrinkled skin, thin veins, iron chain around the wrist, wine red sleeve, plain light grey background. Keep exactly the same hand position, the same fingers, the same chain, the same sleeve. Correct human anatomy, five digits in total, crisp focus."
L=[dict(o='mh_eremir.png',w=512,h=512,s=s,p=4,t=T,ref='gh_eremir.png') for s in(321,)]
o=[i for i in json.load(open('l214.json')) if i['o'][:2] in('um','ua')]
e=json.load(open('l214.json'))[0]['t']
e=e.replace("An ancient elder druid ready for battle,","A slender dignified one hundred year old elder druid ready for battle,").replace("Broken iron shackle on the left wrist.","Both arms fully covered by long wide dark green sleeves down to the wrists, thin old hands, broken iron shackle on one wrist.").replace("covering the whole back of the cloak","filling the whole back of the cloak from the shoulders down to the knees")
o+= [dict(o=f'elaor_c{n}.png',w=576,h=832,s=s,p=4,t=e) for n,s in((4,311),(5,322))]
json.dump(L+o[2:]+o[:2],open('l215.json','w'))
