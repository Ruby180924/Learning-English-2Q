"""THU LỜI cho một tập: mỗi câu được DIỄN theo lời chỉ đạo riêng, thu vài bản, máy tự chọn bản hay nhất. Chạy trên máy thường, không mất phí.
  python thu.py <tập> phim [số luồng]     lời thoại hai mức tuổi của content/<tập>.json
  python thu.py <tập> bai  [số luồng]     câu luyện tập trong content/<tập>.lesson.json
  python thu.py <tập> phim|bai xem        in bảng: câu nào chọn bản nào, câu nào chưa qua cửa
Câu đã có bản chọn, lời và lời chỉ đạo không đổi thì bỏ qua. Muốn thu lại một câu: sửa "dien" hoặc lời, hoặc xóa <mã>.wav trong TAKES.

Lời chỉ đạo: ô "dien" của từng câu trong kịch bản, viết tiếng Anh, ngắn, tả đang làm gì và giọng đổi ra sao: "Tiptoeing. Whispers, then bursts out laughing on the last word."
  "dien": "..." dùng cho cả hai mức, hoặc "dien": {"a": "...", "b": "..."}. Không ghi thì lấy câu "dien" mặc định của vai trong giong/giong.json.
Dàn giọng: giong/giong.json, mỗi vai có "ta" (người này là ai), "goc" (đoạn giọng gốc, mô hình nghe để giữ đúng người), "dien" (cách nói mặc định), "cao" (khoảng cao độ, Hz).
Tên Việt: bảng SAY đổi cách viết cho mô hình đọc gần đúng. Phụ đề trên app vẫn lấy lời gốc.

Mô hình: Qwen3-TTS 1.7B VoiceDesign (Apache 2.0). Bản gốc của mô hình chỉ nhận lời tả; ở đây mồi thêm đoạn giọng gốc của vai nên cùng một người diễn được nhiều kiểu.
Tốc độ trên máy 4 nhân không card đồ họa: máy rảnh chừng 40 giây tiếng mỗi phút, máy đang bận việc khác chừng 15 giây tiếng mỗi phút. Máy bận thì đặt OMP_WAIT_POLICY=PASSIVE, máy rảnh thì đừng đặt.
Biến môi trường: QWEN_VD = thư mục mô hình · TAKES = nơi để bản thu · CAMPP, SPEECHMOS (xem cham.py) · BAN = số bản mỗi câu (3) · LUOT = số lượt thu bù câu chưa qua cửa (2) · LO = số câu thu cùng lúc (12)
  VAI=nar,quy chỉ thu các vai này · CANH=1,2 chỉ thu các cảnh này (đếm từ 0) · MUC=a chỉ thu một mức"""
import sys, os, json, re, time, hashlib, subprocess, shutil, glob
import numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); ROOT = os.path.abspath(os.path.join(H, '../..')); T = os.environ.get('TAKES', '/tmp/takes'); os.makedirs(T, exist_ok=True)
PB = 'vd1'  # đổi cách thu thì đổi số này, bản cũ không bị lấy nhầm
SAY = [(r'\bGiong\b', 'Zawng'), (r'\bQuy\b', 'Kwee'), (r'\bQu[aâ]n\b', 'Kwahn'), (r'\bPhu Dong\b', 'Foo Dohng'), (r'\bHung\b', 'Hoong'), (r'\bSoc\b', 'Sawk'), (r'\bSon Tinh\b', 'Sun Ting'), (r'\bThuy Tinh\b', 'Twee Ting'), (r'\b(My|Mi) Nuong\b', 'Mee Noong'), (r'\bTan Vien\b', 'Tahn Vee-en'),
       (r'\bLang Lieu\b', 'Lahng Lyew'), (r'\bLieu\b', 'Lyew'), (r'\bAn Tiem\b', 'Ahn Tyem'), (r'\bTiem\b', 'Tyem'), (r'\bMai\b', 'My'), (r'\bLe Than\b', 'Lay Tahn'), (r'\bLe Loi\b', 'Lay Loy'), (r'\bLoi\b', 'Loy'), (r'\bThuan Thien\b', 'Twahn Tee-en'), (r'\bHoan Kiem\b', 'Hwahn Kyem'), (r'\bLam\b', 'Lahm')]
# câu mà mô hình hay đọc líu: thêm chỗ ngắt khi đọc, chữ trên phim giữ nguyên
NGAT = {'Can you say Mother, my little boy?': 'Can you say... Mother... my little boy?', 'Can you come home to me?': 'Can you... come home... to me?', 'Quick! Can you say it with us?': 'Quick! Can you... say it... with us?',
    'Can you take this to my mother?': 'Can you... take this... to my mother?', 'I can be a hero, too!': 'I... can be... a hero, too!'}
def say(s):
    s = NGAT.get(s, s)
    for a, b in SAY: s = re.sub(a, b, s)
    return s
CAST = json.load(open(f'{H}/giong/giong.json'))
vai = lambda w: CAST.get(w) or CAST['nar']
def dien(w, d, lv): d = d.get(lv) if isinstance(d, dict) else d; return (d or vai(w)['dien']).strip()
CHAM = dict(a='Clear and unhurried, easy to follow for young children.', b='Natural, lively pace.')
def loi_dan(w, d, lv): return f"{vai(w)['ta']} {dien(w, d, lv)} {CHAM[lv]} Acting like a real voice actor in an animated film, never like reading aloud."
def goc(w, d, lv):  # đoạn giọng gốc: vai nào có nhiều đoạn thì lấy đoạn hợp với lời chỉ đạo (chữ nhận ra ghi ở "khi")
    G = vai(w)['goc']; s = dien(w, d, lv).lower(); return next((g for g in G if g.get('khi') and re.search(g['khi'], s)), G[0])
def ma(w, d, text, lv): return hashlib.md5('|'.join([PB, loi_dan(w, d, lv), goc(w, d, lv)['tep'], str(vai(w).get('lan', 0)), say(text)]).encode()).hexdigest()[:12]
def path(w, d, text, lv='a'): return f'{T}/{ma(w, d, text, lv)}.wav'
def to(w, d, lv):  # câu này to hay nhỏ hơn bình thường bao nhiêu dB, đoán từ lời chỉ đạo: thì thầm thì nhỏ, hò hét thì to
    s = dien(w, d, lv).lower(); return (-3.5 if re.search(r'whisper|hushed|very quiet|barely|under (his|her) breath|to (himself|herself)', s) else -1.5 if re.search(r'\bsoft|quiet|gentl|tender|low and|sad|sigh', s) else 0) + (2 if re.search(r'shout|roar|boom|yell|bellow|at the top|loud|battle|commentator', s) else 0) + vai(w).get('to', 0)
bai = lambda J, k, w: J.get('dien', {}).get(k) or vai(w).get('bai')  # câu luyện tập: ô dien riêng của câu trong <tập>.lesson.json, không có thì lấy cách đọc bài của vai
def cau(ep, part):
    if part == 'phim':
        E = json.load(open(f'{ROOT}/content/{ep}.json')); C = os.environ.get('CANH'); L = [dict(w=v, d=b.get('dien'), t=b[l][0], lv=l) for i, s in enumerate(E['scenes']) if not C or str(i) in C.split(',') for l in 'ab' for b in s['beats'] if l in b for v in [b['w'], *b.get('cung', [])]]
    else: J = json.load(open(f'{ROOT}/content/{ep}.lesson.json')); L = [dict(w=w, d=bai(J, k, w), t=t, lv='a') for k, (t, w) in J['lines'].items()]
    V, M = os.environ.get('VAI'), os.environ.get('MUC'); L = [x for x in L if (not V or x['w'] in V.split(',')) and (not M or x['lv'] == M)]; R = {}
    for x in L: x['ma'] = ma(x['w'], x['d'], x['t'], x['lv']); R.setdefault(x['ma'], x)
    return list(R.values())
def thu(L, hat, luong):  # thu mỗi câu một bản cho từng số trong hat
    import torch; from qwen_tts import Qwen3TTSModel; torch.set_num_threads(luong); t0 = time.time(); m = Qwen3TTSModel.from_pretrained(os.environ['QWEN_VD'], device_map='cpu', dtype=torch.bfloat16); tk = m.model.speech_tokenizer; tk.model.float(); m.model.generate_speaker_prompt = lambda p: [None] * len(p['ref_code']); C = {}
    def code(g):
        if g['tep'] not in C: x, sr = sf.read(f"{H}/giong/{g['tep']}"); C[g['tep']] = tk.encode(x.astype(np.float32), sr=sr).audio_codes[0]
        return C[g['tep']]
    N = int(os.environ.get('LO', 12)); V = sorted(((k, x) for k in hat for x in L if not os.path.exists(f"{T}/{x['ma']}-{k}.wav")), key=lambda z: (z[0], len(z[1]['t']))); tong = 0; print('thu', len(V), 'bản, nạp mô hình', round(time.time() - t0), 'giây', flush=True)
    for i in range(0, len(V), N):
        B = V[i:i + N]; t = time.time(); torch.manual_seed(B[0][0] * 1000 + i); G = [goc(x['w'], x['d'], x['lv']) for _, x in B]; R = [code(g) for g in G]; tok = lambda s: m._tokenize_texts([s])[0]
        K, _ = m.model.generate(input_ids=[tok(m._build_assistant_text(say(x['t']))) for _, x in B], instruct_ids=[tok(m._build_instruct_text(loi_dan(x['w'], x['d'], x['lv']))) for _, x in B], ref_ids=[tok(m._build_ref_text(g['loi'])) for g in G], voice_clone_prompt=dict(ref_code=R, ref_spk_embedding=[None] * len(B), x_vector_only_mode=[False] * len(B), icl_mode=[True] * len(B)), languages=['English'] * len(B), non_streaming_mode=True, **m._merge_generate_kwargs(max_new_tokens=int(max(len(say(x['t'])) for _, x in B) * 1.4) + 32, temperature=float(os.environ.get('NHIET', .9))))
        t1 = time.time()
        for (k, x), c, r in zip(B, K, R): j = min(25, len(r)); w, fs = tk.decode([{'audio_codes': torch.cat([r[-j:].to(c.device), c])}]); a = w[0][int(len(w[0]) * j / (j + len(c))):]; sf.write(f"{T}/{x['ma']}-{k}.wav", a, fs); tong += len(a) / fs  # giải tiếng từng câu một: đỡ bộ nhớ, nhanh hơn
        print('  ', min(i + N, len(V)), '/', len(V), 'diễn', round(t1 - t), 'giây, giải tiếng', round(time.time() - t1), 'giây; tổng', round(tong), 'giây tiếng /', round(time.time() - t0), 'giây máy', flush=True)
def bang(x): p = f"{T}/{x['ma']}.diem.json"; return json.load(open(p)) if os.path.exists(p) else []
def cham(L):  # chấm bản chưa chấm rồi chọn lại cho cả tập theo thứ tự câu
    import cham as CH; GG = {}; TR = {}
    def dg(w):
        if w not in GG: E = [CH.dau(*sf.read(f"{H}/giong/{g['tep']}")) for g in vai(w)['goc']]; e = np.mean(E, 0); GG[w] = e / np.linalg.norm(e)
        return GG[w]
    for x in L:
        B = bang(x); co = {o['tep'] for o in B}
        for p in sorted(glob.glob(f"{T}/{x['ma']}-*.wav")):
            if os.path.basename(p) not in co: B.append(CH.cham(p, x['t'], x['lv'], dg(x['w']), vai(x['w'])['cao']))
        if not B: continue
        q = TR.setdefault((x['w'], x['lv']), []); o = CH.chon(B, q[-2:]); o.get('dang') and q.append(o['dang'])
        for z in B: z['chon'] = z is o
        json.dump(B, open(f"{T}/{x['ma']}.diem.json", 'w'), ensure_ascii=False); shutil.copy(f"{T}/{o['tep']}", f"{T}/{x['ma']}.wav")
def xem(L):
    hong = []
    for x in L:
        B = bang(x); o = next((z for z in B if z.get('chon')), None); print(f"{x['w']:9}{x['lv']} {x['t'][:58]:58}", 'chưa thu' if not o else f"{len(B)} bản, chọn {o['tep'][13:-4]}: điểm {o['diem']} giống {o['giong']} wpm {o['wpm']} f0 {o['f0']} st {o['st']} mos {o['mos']} {', '.join(o['loi'])}" + (f"  [nghe: {o['nghe']}]" if any('chữ' in l for l in o['loi']) else ''))
        if not o or o['loi']: hong.append(x)
    print(len(L), 'câu,', len(hong), 'câu chưa qua cửa'); return hong
if __name__ == '__main__':
    ep, part = sys.argv[1:3]; lam = sys.argv[3] if len(sys.argv) > 3 else str(os.cpu_count()); L = cau(ep, part)
    if lam == 'xem': xem(L)
    elif lam == '-cham': cham(L)
    elif lam == '-thu': S = json.load(open(sys.argv[4])); thu([x for x in L if x['ma'] in S['ma']], S['hat'], int(sys.argv[5]))
    else:
        con = lambda *a: subprocess.run([sys.executable, '-W', 'ignore', os.path.abspath(__file__), ep, part, *a], check=True); n = int(os.environ.get('BAN', 3)); viec = [x for x in L if not os.path.exists(f"{T}/{x['ma']}.wav")]; f = f'{T}/viec-{os.getpid()}.json'; print('cần thu', len(viec), 'câu', flush=True)
        for k in range(int(os.environ.get('LUOT', 2)) + 1):  # lượt 0: mỗi câu n bản; các lượt sau: chỉ câu chưa có bản nào qua cửa
            if not viec: break
            json.dump(dict(ma=[x['ma'] for x in viec], hat=list(range(1, n + 1)) if not k else [n + 2 * k - 1, n + 2 * k]), open(f, 'w')); con('-thu', f, lam); con('-cham'); viec = [x for x in viec if any(z.get('chon') and z['loi'] for z in bang(x))]; print('lượt', k + 1, 'xong, còn', len(viec), 'câu chưa qua cửa', flush=True)
        os.path.exists(f) and os.remove(f); xem(L)
