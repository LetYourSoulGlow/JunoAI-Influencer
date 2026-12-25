#!/bin/bash
# Skleja rolkę „Ukryte zasady” 1080x1350: slajdy ze zdjęciem twarzy i jasne = powolne przybliżenie,
# slajdy 2,5,6,7 = klip z Higgsfielda (klipy/02.mp4 05.mp4 06.mp4 07.mp4) pod nakładką z tekstem.
set -e
cd "$(dirname "$0")"
T=5; FPS=30; X=0.6
mkdir -p seg
for n in 01 02 03 04 05 06 07 08; do
  if [ -f klipy/$n.mp4 ]; then
    ffmpeg -loglevel error -y -i klipy/$n.mp4 -loop 1 -i nakladki/$n.png -filter_complex \
      "[0:v]fps=$FPS,scale=1080:608:force_original_aspect_ratio=increase,crop=1080:608,setsar=1,pad=1080:1350:0:0:color=0x170f0d,trim=0:$T,setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0:shortest=1,format=yuv420p" \
      -t $T -r $FPS -c:v libx264 -crf 18 -preset medium seg/$n.mp4
  else
    ffmpeg -loglevel error -y -loop 1 -i ../gotowe/$n.png -filter_complex \
      "scale=2160:2700,zoompan=z='1+0.04*on/($T*$FPS)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$((T*FPS)):s=1080x1350:fps=$FPS,format=yuv420p" \
      -t $T -r $FPS -c:v libx264 -crf 18 -preset medium seg/$n.mp4
  fi
done
# przejścia: płynne przenikanie między slajdami
inputs=""; for n in 01 02 03 04 05 06 07 08; do inputs="$inputs -i seg/$n.mp4"; done
f=""; prev="0:v"; off=0
for i in 1 2 3 4 5 6 7; do
  off=$(python3 -c "print(round($i*($T-$X),3))")
  f="$f[$prev][$i:v]xfade=transition=fade:duration=$X:offset=$off[x$i];"; prev="x$i"
done
ffmpeg -loglevel error -y $inputs -filter_complex "${f%;}" -map "[x7]" -c:v libx264 -crf 19 -preset slow -pix_fmt yuv420p -movflags +faststart ukryte-zasady-rolka.mp4
# lżejsza wersja na stronę (bez dźwięku, w pętli)
ffmpeg -loglevel error -y -i ukryte-zasady-rolka.mp4 -vf scale=720:900 -c:v libx264 -crf 26 -preset slow -an -movflags +faststart ukryte-zasady-strona.mp4
ls -la ukryte-zasady-*.mp4
