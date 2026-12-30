"""Thu lời cho một tập bằng DÀN GIỌNG CỐ ĐỊNH (tools/voice/giong/giong.json): mỗi vai có đoạn giọng gốc, mọi câu nhân bản từ đó nên giọng không đổi giữa các tập.
Mô hình mở Qwen3-TTS 1.7B Base (Apache 2.0), chạy trên máy thường, không mất phí.
  python thu.py <tập> phim | bai [số luồng]   : phim = lời thoại hai mức, bài = câu luyện tập. Câu đã thu, lời không đổi thì bỏ qua.
  python thu.py <tập> lai [số luồng]          : câu phim đọc nhanh hoặc chậm quá so với tuổi thì thu thêm vài lần (THU lần, mặc định 5), giữ bản đúng nhịp nhất.
Biến môi trường: QWEN = thư mục mô hình, TAKES = nơi để bản thu."""
import sys, os, json, re, time, hashlib, subprocess, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '../..'); T = os.environ.get('TAKES', '/tmp/takes'); os.makedirs(T, exist_ok=True)
SAY = [(r'\bGiong\b', 'Zong'), (r'\bQuy\b', 'Kwee'), (r'\bQuan\b', 'Kwahn'), (r'\bPhu Dong\b', 'Foo Dong'), (r'\bHung Kings\b', 'Hoong Kings'), (r'\bSoc\b', 'Shock')]
def say(s):
    for a, b in SAY: s = re.sub(a, b, s)
    return s
CAST = json.load(open(f'{H}/giong/giong.json'))
def ref(who, tone=None):
    R = CAST.get(who) or CAST['nar']; return R.get(tone) or R[R['mac_dinh']]
CHAM = json.load(open(f'{H}/giong/cham.json')) if os.path.exists(f'{H}/giong/cham.json') else {}  # câu đọc nhanh quá so với tuổi: {câu: hệ số}, thu bằng giọng gốc đã làm chậm chừng ấy
def name(who, tone, text): r = ref(who, tone); c = CHAM.get(text); return hashlib.md5((f"{r['tep']}|{r.get('lan', 0)}|{say(text)}" + (f'|{c}' if c else '')).encode()).hexdigest()[:12]
def path(who, tone, text): return f'{T}/{name(who, tone, text)}.wav'
def lines(ep, part):
    if part == 'phim':
        E = json.load(open(f'{ROOT}/content/{ep}.json')); return [(b['w'], b.get('tone'), b[l][0]) for s in E['scenes'] for b in s['beats'] for l in ('a', 'b')]
    J = json.load(open(f'{ROOT}/content/{ep}.lesson.json')); return [(w, None, t) for t, w in J['lines'].values()]
NHIP = dict(a=(95, 125, 150), b=(110, 150, 172))  # từ mỗi phút: chậm nhất, vừa đẹp, nhanh nhất
def nhip(p, text): a, sr = sf.read(p); on = np.where(np.abs(a) > .012 * max(.3, np.abs(a).max()))[0]; return len(re.findall(r"[A-Za-z']+", text)) / ((on[-1] - on[0]) / sr) * 60
def lech(p, text, lv): lo, giua, hi = NHIP[lv]; v = nhip(p, text); return 0 if lo <= v <= hi or len(text.split()) < 5 else abs(v - giua)
if __name__ == '__main__':
    import torch; from qwen_tts import Qwen3TTSModel
    ep, part = sys.argv[1:3]; torch.set_num_threads(int(sys.argv[3]) if len(sys.argv) > 3 else os.cpu_count()); LAI = part == 'lai'; MUC = {}
    if LAI:
        for s in json.load(open(f'{ROOT}/content/{ep}.json'))['scenes']:
            for b in s['beats']:
                for l in 'ab': MUC.setdefault((b['w'], b.get('tone'), b[l][0]), l)
    L = [x for x in MUC if lech(path(*x), x[2], MUC[x])] if LAI else [x for x in dict.fromkeys(lines(ep, part)) if not os.path.exists(path(*x))]; print('cần thu', len(L), 'câu', flush=True)
    if not L: sys.exit()
    m = Qwen3TTSModel.from_pretrained(os.environ['QWEN'], device_map='cpu', dtype=torch.bfloat16); P = {}
    t0 = time.time(); tot = 0; tep = lambda x: (ref(x[0], x[1])['tep'], CHAM.get(x[2], 1))
    def mau(f, c):  # giọng gốc, làm chậm nếu cần
        if c == 1: return f'{H}/giong/{f}'
        o = f'{T}/mau-{c}-{f[:-5]}.wav'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{H}/giong/{f}', '-af', f'rubberband=tempo={c}:pitchq=quality:formant=preserved', o], check=True); return o
    for f in {tep(x) for x in L}: r = next(v for c in CAST.values() for v in c.values() if isinstance(v, dict) and v['tep'] == f[0]); P[f] = m.create_voice_clone_prompt(ref_audio=mau(*f), ref_text=r['loi'] or None, x_vector_only_mode=bool(r.get('chi_giong')))[0]
    tk = m.model.speech_tokenizer; tk.model.float(); giai = tk.decode; RL = []  # giải tiếng: chỉ cần 2 giây cuối của giọng gốc làm đà, không giải lại cả đoạn mẫu
    def decode(X):
        t = time.time(); out = []
        for c, r in zip(X, RL): c = c['audio_codes']; k = max(0, r - 25); w, fs = giai([{'audio_codes': c[k:]}]); out.append(np.concatenate([np.zeros(k * len(w[0]) // max(1, len(c) - k)), w[0]]))
        print('   giải tiếng', round(time.time() - t), 'giây', flush=True); return out, fs
    tk.decode = decode
    print('đã đọc giọng gốc', len(P), round(time.time() - t0), 'giây', flush=True); L.sort(key=lambda x: len(x[2])); N = int(os.environ.get('LO', 12))  # thu nhiều câu dài gần bằng nhau trong một lượt: máy thường nhanh hơn nhiều lần so với từng câu
    def luot(L, lan):
        global tot
        for i in range(0, len(L), N):
            B = L[i:i + N]; RL[:] = [0 if P[tep(x)].ref_code is None else len(P[tep(x)].ref_code) for x in B]; t = time.time(); torch.manual_seed(lan); W, sr = m.generate_voice_clone(text=[say(x[2]) for x in B], language=['English'] * len(B), voice_clone_prompt=[P[tep(x)] for x in B], max_new_tokens=int(max(len(x[2]) for x in B) * 1.5) + 40)
            for x, a in zip(B, W):
                p = path(*x); tot += len(a) / sr
                if not LAI: sf.write(p, a, sr); continue
                q = p[:-4] + '-thu.wav'; sf.write(q, a, sr); tot_ok = lech(q, x[2], MUC[x]) < lech(p, x[2], MUC[x]); os.replace(q, p) if tot_ok else os.remove(q)
            print(i + len(B), '/', len(L), [round(len(a) / sr, 1) for a in W], 'mất', round(time.time() - t), 'giây; tổng', round(tot), 'giây tiếng /', round(time.time() - t0), flush=True)
    if not LAI: luot(L, int(os.environ.get('LAN', 5)))
    for k in range(int(os.environ.get('THU', 5)) if LAI else 0):
        L = [x for x in L if lech(path(*x), x[2], MUC[x])]; print('lượt', k + 1, 'còn', len(L), 'câu lệch nhịp', flush=True)
        if not L: break
        luot(L, 21 + k * 7)
