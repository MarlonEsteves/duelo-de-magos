import json
from PIL import Image
h=Image.open('h_mago_c.png').convert('RGB');c=Image.new('RGB',(900,900),h.getpixel((20,20)));c.paste(h,(130,210));c.resize((640,640),3).save('ref_h_mago_c.png')
S=" Same position, same scale, plain light grey background. Sharp clean painted fantasy game art, crisp edges, rich detail."
A="The same floating back of the head of the old wizard seen exactly straight from behind, same long white hair, exactly the same size and position, face not visible, now wearing "
FR=" Seen from behind. Nothing else added, no shadow on the background."
H={'estrelas':"a noble midnight blue velvet tricorn hat with upturned brim edged in gold braid and small embroidered gold stars.",
'ameixa':"a very wide flat brimmed hat of plum purple velvet with a low round crown, a purple ribbon band tied in a bow at the back, with roses and a long feather on the left side.",
'tiara':"a thin delicate silver tiara band going around the back of the head over the hair, with small hanging blue sapphires.",
'dragao':"a dragon helmet seen from behind, made from crimson red dragon scales with golden edges, two long golden horns sweeping up symmetrically, a crest of sharp spikes running down the middle of the back, no dragon face visible.",
'obs':"a dragon helmet seen from behind, made from black obsidian dragon scales with glowing orange ember lines between the scales, two long black horns sweeping up symmetrically, a crest of sharp spikes running down the middle of the back, no dragon face visible.",
'flores':"a crown of large white roses and golden leaves sitting low and snug around the head like a wreath.",
'coroa':"a majestic ornate golden king crown with tall points and large red rubies all around the top of the head.",
'galhada':"a crown of woven dark branches and green leaves with two big branching deer antlers rising from it, antlers completely inside the image.",
'gelo':"a majestic silver crown with tall sharp translucent blue ice crystals rising all around.",
'o_mago':"a dark navy blue pointed wizard hat with a wide brim, a golden band around it and a soft bent tip.",
'o_mg3':"a tall ornate pointed royal blue wizard hat with wide brim and golden runes.",
'o_ma3':"a tall ornate golden crown with pointed spires.",
'o_maga':"a thin simple silver circlet band around the head over the hair."}
L=[dict(o=f'h_{k}_c.png',ref='ref_h_mago_c.png',w=640,h=640,s=21,p=4,t=A+v+FR+S) for k,v in H.items()]
L.insert(0,dict(o='fio_ma3_c.png',ref='ref_fio_ma3_c.png',w=640,h=640,s=7,p=4,t='Remove the dark hair strands drawn on the magenta cape, leaving only clean smooth magenta cloth folds there. Everything else identical and in the same position. Sharp clean painted fantasy game art, crisp edges.'))
json.dump(L,open('g14.json','w'))
