ffmpeg -y -loglevel error -i vo/vo.wav -i audio/score.wav -i audio/roar.mp3 -i audio/kick.mp3 -i audio/horn.mp3 -i audio/pen.mp3 -filter_complex "
[0]aresample=48000,aformat=channel_layouts=stereo,highpass=f=70,adelay=300|300,apad=whole_dur=142.6,volume=6dB,asplit=2[vo][key];
[1]aresample=48000,volume='if(between(t,13.9,34.5)+between(t,54.8,82),0.95,if(between(t,96.9,104.3)+between(t,2.3,9),0.5,0.72))':eval=frame[mu];
[2]aresample=48000,aformat=channel_layouts=stereo,asplit=6[r1][r2][r3][r4][r5][r6];
[r1]atrim=8.2:14.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=4.2:d=2.1,volume=-2dB,adelay=2100|2100[c1];
[r2]atrim=5.2:19.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.6,afade=t=out:st=9:d=5,volume=0dB,adelay=93650|93650[c2];
[r3]atrim=10:18,asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st=5:d=3,volume=-3dB,adelay=102000|102000[c3];
[r4]atrim=9.5:18,asetpts=PTS-STARTPTS,afade=t=in:d=1,afade=t=out:st=3.5:d=3,volume=-3dB,adelay=121700|121700[c4];
[r5]atrim=8.2:17,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=2:d=4,volume=-2dB,adelay=132050|132050[c5];
[r6]atrim=10:16,asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st=2:d=3,volume=-1dB,adelay=110700|110700[c6];
[3]aresample=48000,aformat=channel_layouts=stereo,asplit=3[k1][k2][k3];
[k1]volume=0dB[kk1];[k2]volume=1dB,adelay=95300|95300[kk2];[k3]atrim=0.55:1.0,asetpts=PTS-STARTPTS,volume=0dB,adelay=96900|96900[kk3];
[4]aresample=48000,aformat=channel_layouts=stereo,atrim=1.1:8,asetpts=PTS-STARTPTS,afade=t=out:st=4:d=2.8,volume=1dB,adelay=85500|85500[hn];
[5]aresample=48000,aformat=channel_layouts=stereo,asplit=2[p1][p2];[p1]atrim=0.6:2.6,asetpts=PTS-STARTPTS,volume=14dB,adelay=31550|31550[pp1];[p2]atrim=4.1:5,asetpts=PTS-STARTPTS,volume=8dB,adelay=51610|51610[pp2];
[mu][c1][c2][c3][c4][c5][c6][kk1][kk2][kk3][hn][pp1][pp2]amix=inputs=13:normalize=0:duration=longest[bed];
[bed][key]sidechaincompress=threshold=0.035:ratio=3.2:attack=25:release=420:makeup=1[bd];
[vo][bd]amix=inputs=2:normalize=0,atrim=0:142.6,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[o]" -map "[o]" audio/mix.wav
