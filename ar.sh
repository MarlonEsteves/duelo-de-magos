cd /tmp/claude-0/s/806285010649/scratchpad; export DSF=2 ESPERA=80000; bash gg.sh 130 2 || exit 1
python3 - <<'P'
from PIL import Image
o=Image.new('RGB',(1640,820))
for i,n in enumerate('016 030 044 052 056 062 068 074'.split()):
    m=Image.open(f't46/g2/{n}.png').convert('RGB');k=m.width/390;o.paste(m.crop(tuple(int(v*k) for v in(110,90,260,240))).resize((405,405),3),(i%4*410,i//4*410))
o.save('z.png')
P
python3 folha.py g2.png 330 $(for i in 030 056 064 072 078 084 090 095 099 104 112 122;do echo t46/g2/$i.png;done)
ffmpeg -y -loglevel error -framerate 60 -i t46/g2/%03d.png -vf "scale=780:-2,tpad=stop_mode=clone:stop_duration=0.4,fps=60" -c:v libx264 -crf 16 -pix_fmt yuv420p vg2.mp4;ffmpeg -y -loglevel error -stream_loop 1 -i vg2.mp4 -c copy golpe_ar.mp4; echo pronto
