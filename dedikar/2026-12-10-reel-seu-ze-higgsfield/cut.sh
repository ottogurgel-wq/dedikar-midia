set -e
S=../ze_hf.mp4
seg(){ # i start end cx
 x=$(python3 -c "print(max(0,min(2560-810,int($4*2560-405))))")
 ffmpeg -nostdin -loglevel error -y -ss $2 -to $3 -i $S -vf "crop=810:1440:$x:0,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -an -c:v libx264 -preset veryfast -crf 18 s$1.mp4
}
seg 1 0 1.83 0.45
seg 2 1.83 3.66 0.34
seg 3 3.66 5.6 0.30
seg 4 5.6 7.93 0.58
seg 5 7.93 8.96 0.55
seg 6 8.96 10.0 0.50
seg 7 10.0 11.2 0.30
seg 8 11.2 15.06 0.47
ffmpeg -nostdin -loglevel error -y -loop 1 -t 6.6 -i end.png -vf "fps=30,format=yuv420p,fade=in:0:12" -c:v libx264 -preset veryfast -crf 18 s9.mp4
for i in 1 2 3 4 5 6 7 8 9; do echo "file s$i.mp4"; done > l.txt
ffmpeg -nostdin -loglevel error -y -f concat -i l.txt -c copy base.mp4
