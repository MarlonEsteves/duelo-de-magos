V="-c:v libx264 -pix_fmt yuv420p -crf 19 -preset fast"; S="ffmpeg -y -loglevel error -framerate"
$S 25 -start_number 28 -i fy/v_%03d.jpg $V -r 25 p1.mp4; $S 25 -start_number 26 -i fy/w_%03d.jpg $V -r 25 p2.mp4; $S 10 -start_number 32 -i fy/w_%03d.jpg -frames:v 90 $V -r 25 p3.mp4; $S 25 -start_number 26 -i fy/x_%03d.jpg $V -r 25 p4.mp4
printf "file p1.mp4\nfile p2.mp4\nfile p3.mp4\nfile p4.mp4\n" > l.txt; mkdir -p /home/user/videos; ffmpeg -y -loglevel error -f concat -i l.txt -c copy -movflags +faststart /home/user/videos/lobo.mp4
