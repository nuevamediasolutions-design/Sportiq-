#!/bin/bash
# bash mix.sh NAME : puts NAME_music.wav under the voice NAME.mp3 in NAME_tmp.mp4 -> NAME.mp4
n=$1; D=$(python3 -c "import json;print(json.load(open('$n.meta'))['D'])")
ffmpeg -y -loglevel error -i ${n}_tmp.mp4 -i $n.mp3 -i ${n}_music.wav -filter_complex "[1]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,apad,aformat=channel_layouts=stereo,asplit[v][k];[2]loudnorm=I=-18:TP=-2:LRA=11,aresample=44100[m];[m][k]sidechaincompress=threshold=0.06:ratio=2.5:attack=15:release=300[d];[v][d]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $D -movflags +faststart $n.mp4
