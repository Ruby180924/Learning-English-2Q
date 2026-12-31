# Trộn một đường tiếng cho cả phim giới thiệu: nhạc theo cảm xúc từng cảnh, tiếng động đúng nhịp, giọng thật lấy từ phim trong app
import json,subprocess,sys,os
K='../..'; NH=K+'/tools/voice/nhac/'; TI=K+'/tools/voice/tieng/'; FX='app/audio/fx/'; VA='app/audio/ep01/a-v.mp3'; VB='app/audio/ep01/b-v.mp3'
C=[0,7,18.8,22.8,30.2,39.2,60.44,68.4,80.4,88.6,97.8,111]; D=136; N=2.124
nhac=[(TI+'gio.mp3',0,16.0,3.4,.35,.4,.8),(NH+'wonder.mp3',8,0,16.2,.9,.5,2.4),(NH+'forge.mp3',.5,18.8,4.4,.9,.3,.6),(NH+'battle.mp3',.07,22.8,7.8,.85,.1,.7),(NH+'happy.mp3',0,30.17,30.5,1.15,.3,.5),(NH+'peak.mp3',7,60.3,9.2,1.15,.3,1.2),(NH+'battle.mp3',12,68.4,12.4,.8,.3,.8),(NH+'happy.mp3',.534,80.4,8.6,1.05,.2,.6),(NH+'dawn.mp3',.72,88.6,9.8,1.1,.4,.8),(NH+'wonder.mp3',8,97.8,10,1.1,.5,1.6),(NH+'peak.mp3',8,106.2,6.2,1.25,.6,1.6),(NH+'dawn.mp3',8,111,25,1.0,1.0,9)]
giong=[(VA,15.0,3.45,7.3),(VA,23.42,3.4,11.5),(VA,18.8,3.2,18.75),(VA,75.5,3.6,22.72),(VA,85.88,1.3,28.2),(VA,67.04,3.45,30.35),(VB,99.05,4.25,34.6),(VA,23.42,3.4,64.3),(VA,112.15,2.2,111.9)]
G='gong.mp3';dong=[(FX+G,0,.9),(FX+'sparkle.mp3',1.0,.5),(TI+'vut-tram.mp3',7.0,.6),(TI+'cong-phep.mp3',20.4,.8),(FX+G,22.6,.8),(TI+'ngua-hi.mp3',22.9,.45),(TI+'phun-lua.mp3',24.3,.5),(TI+'vut.mp3',26.55,.8),(TI+'vut.mp3',28.1,.8),(TI+'lon-len.mp3',31.3,.75),(TI+'vut.mp3',33.95,.9),(TI+'lon-len.mp3',35.6,.75),(FX+'win.mp3',66.4,.6),(TI+'reo.mp3',76.6,.5),(FX+G,68.4,.6),(FX+'win.mp3',77.0,.5),(TI+'lap-lanh.mp3',98.6,.6),(TI+'ga-gay.mp3',101.2,.75),(TI+'lap-lanh.mp3',103.6,.6),(TI+'cong-phep.mp3',106.6,.9),(FX+G,107.6,1),(FX+'win.mp3',107.8,.7),(TI+'reo.mp3',108.2,.45),(FX+G,80.4,.5),(FX+G,88.6,.5)]
for i in range(10): dong.append((FX+'tap.mp3',.95+i*.07,.45))
for i in range(7): dong.append((TI+'vut.mp3',14.75+i*.22,.45)); dong.append((FX+'star.mp3',61.5+i*.34,.4))
for i in range(10): dong.append((TI+'vut.mp3',39.2+i*N-.12,.4)); 
for i in range(9): dong.append((FX+'tap.mp3',39.2+(i+1)*N+.86,.8)); dong.append((FX+('ok.mp3' if i in(2,5,7,8) else 'sparkle.mp3'),39.2+(i+1)*N+1.0,.32))
for i in range(3): dong.append((FX+'coin.mp3',70.2+i*.9,.6))
for i in range(6): dong.append((FX+'coin.mp3',80.8+i*.7,.5))
for i in range(8): dong.append((TI+'vut.mp3',94.0+i*.13,.35))
for t in (100.6,103.2,105.6): dong.append((FX+'star.mp3',t,.7))
for i in range(11): dong.append((FX+'star.mp3',106.0+i*.12,.35))
I=[];F=[];n=0
def them(f,ss,at,dur,vol,fi,fo,nhom):
    global n; I.extend(['-ss',str(ss)]+(['-t',str(dur)] if dur else [])+['-i',f]); c=f'[{n}:a]aresample=44100,aformat=channel_layouts=stereo,volume={vol}'
    if fi: c+=f',afade=t=in:d={fi}'
    if fo: c+=f',afade=t=out:st={dur-fo}:d={fo}'
    F.append(c+f',adelay={int(at*1000)}:all=1[x{n}]'); nhom.append(f'[x{n}]'); n+=1
M,V,X=[],[],[]
for f,ss,at,d,v,fi,fo in nhac: them(f,ss,at,d,v*1.02,fi,fo,M)
for f,ss,d,at in giong: them(f,ss,at,d,1.3,.02,.08,V)
for f,at,v in dong: them(f,0,at,0,v*.55,0,0,X)
mix=lambda L,o:F.append(''.join(L)+f'amix=inputs={len(L)}:normalize=0:duration=longest,apad=whole_dur={D},atrim=0:{D}[{o}]')
mix(M,'m');mix(V,'v0');mix(X,'s')
F.append('[v0]asplit[v][vk]');F.append('[m][vk]sidechaincompress=threshold=.03:ratio=5:attack=60:release=420:makeup=1[md]')
TO=os.environ.get('TO','1.0');F.append(f'[md][v][s]amix=inputs=3:normalize=0,volume={TO},alimiter=limit=.80:level=0[o]')
open('am.loc','w').write(';\n'.join(F))
r=subprocess.run(['ffmpeg','-v','error','-y']+I+['-filter_complex_script','am.loc','-map','[o]','-ar','44100','-c:a','libmp3lame','-b:a','128k','web/am/phim.mp3'],capture_output=True,text=True);print(r.stderr[-1500:] or 'xong')
# ba câu cho trò chơi thử
subprocess.run(['ffmpeg','-v','error','-y','-i',VA,'-filter_complex','[0:a]asplit=3[a][b][c];[a]atrim=67.04:70.5,asetpts=PTS-STARTPTS,apad=whole_dur=4[a1];[b]atrim=75.5:79.15,asetpts=PTS-STARTPTS,apad=whole_dur=4[b1];[c]atrim=99.72:101.35,asetpts=PTS-STARTPTS,apad=whole_dur=4[c1];[a1][b1][c1]concat=n=3:v=0:a=1,volume=1.6,alimiter=limit=.93[o]','-map','[o]','-c:a','libmp3lame','-b:a','96k','web/am/cau.mp3'])
