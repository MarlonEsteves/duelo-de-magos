import json
D="High-end mobile fantasy game class portrait art, {}, half body portrait, facing the viewer, painterly realistic, richly hand-painted textures, dramatic strong light and shadow, rim light, cinematic, dark {} background, no text"
A="High-end mobile fantasy game spirit animal portrait art, {}, head and shoulders portrait, facing the viewer, translucent glowing magical spirit made of light, painterly realistic, richly hand-painted textures, dramatic strong light and shadow, cinematic, dark {} background, no text"
L=[]
for n,s,a,b in[
('i_xama',241,"tribal shaman mage, serious weathered face with painted markings, fur and feather mantle, bone and wood necklaces, wooden totem staff, faint glowing wolf spirit behind the shoulder","deep forest night"),
('i_necromante',242,"necromancer mage, pale stern face, tall dark collar robe with bone ornaments, ghostly pale green spirit smoke rising from his raised hand, glowing green eyes","dark green crypt"),
('i_cronomante',243,"time mage, serious silver haired woman, elegant dark blue and silver robe with clock gear ornaments, large glowing translucent golden clock dial floating in front of her hands","dark blue stormy"),
('i_alquimista',244,"alchemist mage, serious bearded man with leather apron over a rich ochre robe, many glass vials on his belt, holding up a round flask of brightly glowing orange potion","warm dark laboratory"),
('i_bruxo',245,"warlock mage, stern sharp face, black and purple robe with raised hood, glowing violet curse runes circling his raised hand, violet eyes","dark purple misty")]:L.append(dict(o=n+'.png',w=448,h=560,s=s,p=4,t=D.format(a,b)))
for n,s,a,b in[
('i_b0',250,"giant anaconda snake head raised, thick coiled body, glowing blue water scales","dark river water"),
('i_b1',251,"fierce wolf with bared teeth, burning orange fire fur","dark red ember"),
('i_b2',252,"majestic eagle with spread wings and sharp beak, glowing pale mint wind feathers","stormy sky"),
('i_b3',253,"huge brown bear, stone and moss on its shoulders, glowing amber light","dark rocky forest")]:L.append(dict(o=n+'.png',w=448,h=448,s=s,p=4,t=A.format(a,b)))
json.dump(L,open('l40.json','w'))
