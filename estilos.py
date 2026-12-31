from PIL import Image,ImageDraw,ImageFont
import glob
fs=[f'lo{i}.png' for i in range(1,5)];o=Image.new('RGB',(1300,1300),(20,24,30));d=ImageDraw.Draw(o)
F=[*glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)];ft=ImageFont.truetype(F[0],56) if F else ImageFont.load_default(56)
for i,f in enumerate(fs):
    x,y=(i%2)*660,(i//2)*660;o.paste(Image.open(f).convert('RGB'),(x,y));d.text((x+24,y+16),str(i+1),font=ft,fill='white')
o.save('../estilos.png')
