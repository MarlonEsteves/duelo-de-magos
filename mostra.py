from PIL import Image,ImageDraw,ImageFont
import glob
N=[('e0','Água'),('e1','Fogo'),('e2','Ar'),('e3','Terra'),('esca','Escamas de dragão'),('peca','Peça de cajado'),('p1','Fôlego'),('p2','Vigor'),('mina','Veio de Ouro'),('trans','Transmutar'),('primo','Primordial'),('refl','Revide'),('escudo','Couraça'),('selo','Selo'),('fo','Poção de Ataque'),('ca','Poção de Defesa'),('es','Poção de Proteção'),('mu','Poção de Mutação')]
W=Image.new('RGB',(1500,6*0+3*300+30),'#0b1c22');d=ImageDraw.Draw(W);f=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],19)
for i,(k,n) in enumerate(N):
    x,y=i%6*250+5,i//6*305+5;W.paste(Image.open(f'/home/user/duelo/arte/i_{k}.webp').convert('RGB').resize((240,240),Image.LANCZOS),(x,y));d.text((x+120,y+262),n,font=f,fill='#ffe9b0',anchor='mm')
W.save('artes_loja.png')
