cd /tmp/c2; c(){ mkdir -p fm/$1; ffmpeg -nostdin -y -loglevel error -ss $3 -t $4 -i ia/$2 -vf "crop=iw*0.95:ih*0.95,scale=1920:1080:force_original_aspect_ratio=increase:flags=bicubic,crop=1920:1080,format=gray,fps=24" -q:v 3 -threads 1 fm/$1/%03d.jpg; }
while read n f s d; do c $n $f $s $d & while [ $(jobs -r | wc -l) -ge 4 ]; do wait -n; done; done <<'L'
offs transports.mp4 517 9
pace transports.mp4 1396 9
pace2 transports.mp4 1444 9
city transports.mp4 2113 8
away transports.mp4 3399 9
rough transports.mp4 4141 12
small transports.mp4 4092 10
horiz transports.mp4 4243 9
destr transports.mp4 3993 9
smoke transports.mp4 4302 9
boat transports.mp4 4540 9
rstreet rio1921.mp4 24 8
rwater rio1921.mp4 558 8
rship rio1921.mp4 317 9
rcoast rio1921.mp4 694 8
rcafe rio1921.mp4 145 7
line sailors1917.mp4 96 8
torp sailors1917.mp4 301 8
crowd sailors1917.mp4 341 9
box sailors1917.mp4 198 7
L
wait
