from PIL import Image,ImageDraw
i=Image.open('../pano.png').convert('RGB');c=i.crop((330,512,842,1024));d=ImageDraw.Draw(c)
# cinza: a faixa em que o mercado foi cortado, embaixo da mureta da arena
d.polygon([(232,60),(262,60),(262,190),(330,262),(420,290),(440,512),(205,512),(205,420),(232,330)],fill=(150,150,150));c.resize((768,768),3).save('gr_c.png');c.save('../ol.png')
