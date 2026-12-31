import json
T="High-end mobile fantasy game world boss creature art, {}, colossal and terrifying, body turned three quarters toward the left side of the image, full body, painterly realistic, richly hand-painted textures, rim light, strong light and shadow, sharp readable silhouette, centered, entire figure visible with margin, isolated on plain flat light grey background, no text"
B=[('bs0',"ancient hydra sea monster with seven long serpent necks and seven fanged heads, massive dark blue scaled body with four heavy legs, glowing cyan eyes, coral and barnacles on its back, thick tail"),
('bs1',"black phoenix, gigantic bird of prey with jet black feathers and burning crimson and orange ember edges, wings spread wide open, long tail of dark fire, sharp hooked beak, glowing eyes, standing on huge talons"),
('bs2',"giant sky serpent, long coiled feathered serpent dragon without legs, pale white and silver scales, two large feathered wings, crest of white plumes on the head, open jaws, small lightning arcs around the body"),
('bs3',"colossal stone titan warrior, humanoid golem made of carved ancient temple stone blocks and golden ore veins, ruined tower and broken columns growing on his shoulders, stern carved face with amber glowing eyes, huge stone fists")]
json.dump([dict(o=n+f'_{s}.png',w=896,h=768,s=s,p=4,t=T.format(d)) for s in(951,952) for n,d in B],open('lboss.json','w'))
