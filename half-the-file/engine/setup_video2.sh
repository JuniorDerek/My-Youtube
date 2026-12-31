#!/bin/bash
# Recreate the working folder /tmp/c2 that the video 2 code expects.
#   bash setup_video2.sh [project folder]      default: /mnt/project-files/mystery
M=${1:-/mnt/project-files/mystery}; V=$M/video-2-uss-cyclops; HERE=$(cd "$(dirname "$0")" && pwd)
[ -d "$V" ] || { echo "Project folder not found: $V"; exit 1; }
set -e; mkdir -p /tmp/c2/{a,ph,oct,font,fm,vo,al,seg,ia} /tmp/v/data /tmp/v/sfx/w; cd /tmp/c2
cp "$HERE"/video-2-uss-cyclops/*.{py,sh} .; cp "$HERE"/video-2-uss-cyclops/align/* al/
cp $V/source/{ship,plan,chart}.png a/; cp $V/photos/*.jpg $V/photos/more/*.jpg ph/; cp $V/photos/octopus-engraving-montfort.jpg oct/o.jpg; cp $V/fonts/*.ttf font/
cp $M/video-1-flight-19/video/source/*.geojson /tmp/v/data/
for f in $V/voiceover/part-*.wav; do n=$(basename $f | cut -d- -f2); cp $f vo/p$n.wav; done
gcc -O3 -shared -fPIC -o al/d.so al/d.c -lm
for f in $M/video-1-flight-19/video/source/sounds/*.{flac,mp3}; do ffmpeg -nostdin -y -v error -i $f -ar 48000 -ac 2 -c:a pcm_s16le /tmp/v/sfx/w/$(basename ${f%.*}).wav; done
cp $V/film/{rio1921,sailors1917}.mp4 ia/
echo "Ready in /tmp/c2."
[ -f ia/transports.mp4 ] || echo "STILL MISSING: ia/transports.mp4. Download 'Transports' (1919) from archive.org item 24-7r-1-9 into /tmp/c2/ia/, then run: bash clips.sh"
echo "Then: python3 pt3.py s   (stills to look at)   and   python3 pt3.py r 0 8   (chunk 0 of 8)"
