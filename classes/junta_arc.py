import glob,os,subprocess
from PIL import Image,ImageDraw,ImageFont
L=[('ruptura','Crescente: Ruptura'),('seca','Decrescente: Seca'),('dissipar','Maior no meio: Dissipar'),('espelho','Pontas iguais: Espelho + Banir'),('explosao','Cinco marcas: explosão')]
F=ImageFont.truetype('teko.ttf',50);d='v_arc';os.makedirs(d,exist_ok=True);[os.remove(x) for x in glob.glob(d+'/*')];k=0
for n,tx in L:
    for x in sorted(glob.glob(f't46/a_{n}/*.jpg')):
        i=Image.open(x).convert('RGB');W=Image.new('RGB',(i.width,i.height+92),(6,22,28));W.paste(i,(0,92));D=ImageDraw.Draw(W);D.text(((i.width-D.textlength(tx,font=F))/2,18),tx,font=F,fill=(255,224,150));W.save(f'{d}/{k:05d}.jpg',quality=93);k+=1
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%05d.jpg','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','arcanista.mp4'],check=True);print(round(k/30,1),'s')
