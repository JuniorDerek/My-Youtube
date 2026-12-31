#!/bin/bash
# part.sh N : level, length and script match for one part (three reference voices side by side)
cd /tmp/c2; n=$1
ffprobe -v error -show_entries stream=codec_name,sample_rate,channels,duration -of csv vo/p$n.wav; ffmpeg -nostdin -hide_banner -i vo/p$n.wav -af volumedetect -f null - 2>&1 | grep -E "mean_vol|max_vol"
for v in rms kal16 awb; do sed "s/('rms','kal16','awb')/('$v',)/; s#/w{n}#/w{n}$v#g; s#/tmp/c2/al/p{n}.json#/tmp/c2/al/v{n}$v.json#" al/chk.py > al/chk_$v.py; timeout 110 python3 al/chk_$v.py $n > al/p$n$v.log 2>&1 & done; wait
python3 - $n <<'P'
import json,re,numpy as np,sys
n=sys.argv[1];R=[json.load(open(f'/tmp/c2/al/v{n}{v}.json')) for v in('rms','kal16','awb')];T=np.array([r[1] for r in R]);t=np.median(T,0);e=np.ptp(T,0)/2;json.dump([R[0][0],t.tolist(),e.tolist()],open(f'/tmp/c2/al/p{n}.json','w'))
s=open(f'/tmp/c2/al/p{n}.txt').read().replace('"','');k=0
for c in [c.strip() for c in re.split(r'(?<=[,:.?!])\s+',s) if c.strip()]:
    m=len(c.split());print(f'{t[k]:6.2f} ±{max(e[k:k+m]):.2f} {(t[k+m] if k+m<len(t) else t[-1])-t[k]:.1f}s/{m}w',c);k+=m
P
