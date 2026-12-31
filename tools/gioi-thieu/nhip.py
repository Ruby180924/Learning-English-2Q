import librosa,numpy as np,json
o={}
for m in ['wonder','happy','battle','peak','dawn','forge']:
    y,sr=librosa.load(f'../../tools/voice/nhac/{m}.mp3',sr=22050,mono=True)
    t,b=librosa.beat.beat_track(y=y,sr=sr); b=librosa.frames_to_time(b,sr=sr); r=librosa.feature.rms(y=y)[0]; rt=librosa.frames_to_time(np.arange(len(r)),sr=sr)
    per=np.polyfit(np.arange(len(b)),b,1); o[m]=dict(d=round(len(y)/sr,2),nhip=round(float(per[0]),4),dau=round(float(b[0]),3),lech=round(float(np.std(b-np.polyval(per,np.arange(len(b))))),3))
    print(m,o[m],'to theo 4s:',[round(float(r[(rt>=k)&(rt<k+4)].mean()),3) for k in range(0,int(len(y)/sr),4)])
json.dump(o,open('nhip.json','w'))
