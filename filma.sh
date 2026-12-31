# bash filma.sh : fotografa os quatro golpes na resolução do celular e monta golpes_novos.mp4
cd /tmp/claude-0/s/806285010649/scratchpad; export DSF=2; mv golpes_novos.mp4 ultimo/golpes_$(date +%s).mp4 2>/dev/null
bash gg.sh 125 0 1; bash gg.sh 135 2 3
for e in 0 1 2 3;do ffmpeg -y -loglevel error -framerate 60 -i t46/g$e/%03d.png -vf "scale=780:-2,tpad=stop_mode=clone:stop_duration=0.4,fps=60" -c:v libx264 -crf 16 -pix_fmt yuv420p vg$e.mp4 & done; wait
printf "file vg0.mp4\nfile vg1.mp4\nfile vg2.mp4\nfile vg3.mp4\n" > vgl.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i vgl.txt -c copy golpes_novos.mp4
python3 zz.py; python3 folha.py g3.png 330 $(for i in 040 060 100 126;do echo t46/g2/$i.png;done;for i in 040 072 112 128;do echo t46/g3/$i.png;done); ls -la golpes_novos.mp4
