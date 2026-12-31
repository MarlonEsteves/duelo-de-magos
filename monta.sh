cd /tmp/claude-0/s/806285010649/scratchpad; rm -rf vd; mkdir vd; : > vd/l.txt
um(){ m=$1; n=$(ls fl_${m}_*.jpg | wc -l); d=$(python3 -c "print($n*.04)"); python3 som/mix.py fl_$m.json $d vd/$m.wav; ffmpeg -v error -y -framerate 25 -i fl_${m}_%03d.jpg -i vd/$m.wav -vf "scale=936:780:flags=lanczos,format=yuv420p" -c:v libx264 -crf 21 -preset veryfast -threads 2 -c:a aac -b:a 160k -ar 44100 -shortest vd/$m.mp4; }
for m in $@; do um $m & [ $(jobs -r | wc -l) -ge 4 ] && wait -n; echo "file $m.mp4" >> vd/l.txt; done; wait
ffmpeg -v error -y -f concat -safe 0 -i vd/l.txt -c copy -movflags +faststart /home/user/duelo/ataques_som.mp4; ls -la /home/user/duelo/ataques_som.mp4; ffprobe -v error -show_entries stream=codec_name,duration -of csv /home/user/duelo/ataques_som.mp4
