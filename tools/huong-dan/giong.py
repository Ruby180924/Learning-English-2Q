# python3 tools/huong-dan/giong.py <thư mục mô hình Supertonic 3> <thư mục ra> [số giọng] [mã…]: đọc lời trong noi-dung.json thành mp3
import sys,json,os,subprocess,numpy as np,sherpa_onnx as so
M,O=sys.argv[1:3];SID=int(sys.argv[3]) if len(sys.argv)>3 else 2;K=sys.argv[4:]
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'noi-dung.json')));L=[('mo',D['mo']['doc']),*[(d['ma'],d['doc']) for d in D['doan']],('cuoi',D['cuoi']['doc'])]
f=lambda n:f'{M}/{n}'
T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=f('duration_predictor.int8.onnx'),text_encoder=f('text_encoder.int8.onnx'),vector_estimator=f('vector_estimator.int8.onnx'),vocoder=f('vocoder.int8.onnx'),tts_json=f('tts.json'),unicode_indexer=f('unicode_indexer.bin'),voice_style=f('voice.bin')),num_threads=2,provider='cpu')))
os.makedirs(O,exist_ok=True)
for k,t in L:
    if K and k not in K:continue
    # tên riêng, chữ viết tắt viết theo cách đọc tiếng Việt
    for a,b in (('Queenie','Quyn ni'),('2Q English','hai Quy Inh lịch'),('chạm VI','chạm nút vê i'),('Hush','Hắt'),('micro','mi crô'),(' app',' ép'),('App ','Ép ')):t=t.replace(a,b)
    g=so.GenerationConfig();g.sid=SID;g.num_steps=12;g.speed=1.0;g.extra['lang']='vi';a=T.generate(t,g);x=np.array(a.samples,dtype=np.float32)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(a.sample_rate),'-ac','1','-i','-','-af','silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-17:TP=-1.5:LRA=9','-ar','44100','-c:a','libmp3lame','-b:a','56k',f'{O}/{k}.mp3'],input=x.tobytes(),check=True);print(k,f'{len(x)/a.sample_rate:.1f}s',flush=True)
