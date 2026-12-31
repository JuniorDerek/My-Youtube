V=/mnt/project-files/mystery/video-1-flight-19/video/flight-19-full-v1.mp4
ffmpeg -y -loglevel error -t 66 -i $V -vn -ac 2 -ar 48000 m.wav
F="";C="";i=0
for s in "31.18 36.25" "0.62 30.45" "36.72 47.0" "52.28 58.92" "59.44 63.95"; do set -- $s; d=$(python3 -c "print($2-$1)"); fo=0.05; [ $i = 4 ] && fo=0.5
F="$F[0]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=$(python3 -c "print($d-$fo)"):d=$fo[a$i];"; C="$C[a$i]"; i=$((i+1)); done
ffmpeg -y -loglevel error -i m.wav -filter_complex "${F}${C}concat=n=5:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" a.wav
