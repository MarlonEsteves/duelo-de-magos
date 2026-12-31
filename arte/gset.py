import json,os
T=dict(
a0=('deep blue velvet with silver and gold trim','a glowing sapphire water drop gem'),
a1=('dark crimson velvet with ember orange lining and gold trim','a glowing red ruby shaped like a flame'),
a2=('white and pale teal silk with gold trim and small white feathers','a glowing pale teal wind gem'),
a3=('rugged brown leather with small rock plates and gold trim','a big glowing amber stone'),
feiticeiro=('black and burnt orange cloth with gold trim','a golden sun emblem with a glowing orange gem'),
druida=('green cloth woven with leaves, vines and wood','a glowing emerald set in a golden leaf'),
guardiao=('polished silver steel armor plates over dark grey cloth with gold rivets','a small golden shield emblem with a glowing amber gem'),
arcanista=('rich purple cloth with golden embroidery','a golden eight-pointed star emblem with a glowing violet gem'),
xama=('brown hide, grey wolf fur, colorful feathers and beads','a glowing turquoise stone framed by small carved fangs'),
alquimista=('ochre yellow leather with brass fittings and small straps','a tiny round glass vial with glowing orange liquid in a brass frame'),
necromante=('black and dark green tattered cloth with bone ornaments','a small ivory skull emblem with a glowing green gem'),
cronomante=('midnight blue cloth with fine golden clock gears','a golden hourglass emblem with glowing yellow sand'),
bruxo=('dark violet and black cloth with twisted silver trim','a silver eye emblem with a glowing purple slit pupil'),
critico=('black leather and dark steel with sharp crescent blades','a glowing violet crystal'),
vampiro=('black and blood red cloth with black iron bat wings','a glowing blood red crystal'))
P=dict(chapeu='a tall pointed wizard hat of {0}, wide brim, hat band with {1}',colar='an amulet necklace, its short chain forming one complete closed loop fully visible, big pendant with {1}, pendant decorated with {0}',roupa='an empty long flowing wizard mantle cloak with a big hood made of {0}, wide draped cape falling to the floor, fastened at the chest by {1}, front view, displayed on an invisible stand, nobody inside, empty hood',bota='a pair of tall wizard boots made of {0}, buckles with {1}',livro='a closed thick ancient spellbook, cover of {0}, metal corners and clasp, {1} in the cover center',anel='a single jeweled finger ring with a thick band seen from a slight angle, the band made of {0}, topped by {1} set firmly in a bezel on the top of the band, the inside of the ring is empty')
F=', single object centered with margin on every side, complete and not cropped, richly hand-painted, crisp clean outline, polished ornaments, bright highlights, strong clear colors, isolated on a plain flat solid {bg} background, no shadow on the ground, no glow around the object, no text, no letters'
ja={('a0','chapeu'),('a3','chapeu'),('a2','colar'),('a1','colar'),('a1','bota'),('a0','roupa')}
import sys
S=int(sys.argv[1]) if len(sys.argv)>1 else 0;so=sys.argv[2].split(',') if len(sys.argv)>2 else None
L=[]
for s in ['a1','guardiao','vampiro','a0','a2','a3','critico','feiticeiro','druida','xama','arcanista','alquimista','necromante','cronomante','bruxo']:
  m,g=T[s]
  for p,t in P.items():
    if so and f'{p}_{s}' not in so or False:continue
    L.append(dict(o=f'st_{p}_{s}.png',w=400,h=400,s=1201+S,p=4,t='High-end mobile fantasy game item icon, '+t.format(m,g)+F.replace('{bg}','dark blue' if s=='a2' else 'white')))
L=[x for x in L if not os.path.exists(x['o'])]
json.dump(L,open('l113.json','w'));print(len(L))
