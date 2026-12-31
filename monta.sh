cd /tmp/claude-0/s/806285010649/scratchpad
for e in 0 1 2 3;do ffmpeg -y -loglevel error -framerate 29.94 -i t46/v$e/%03d.png -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf 17 -pix_fmt yuv420p -preset medium v$e.mp4;done
printf "file v1.mp4\nfile v0.mp4\nfile v2.mp4\nfile v3.mp4\n" > vl.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i vl.txt -c copy dragoes_vivos.mp4; ls -la dragoes_vivos.mp4
