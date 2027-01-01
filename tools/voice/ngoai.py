"""Giọng thu ở dịch vụ ngoài: mỗi vai thu một lần cho mọi câu của vai đó, rồi cắt ra từng câu cho tron.py (biến LOI).
  python3 ngoai.py tai <trang-thai.json> <thư mục>     tải tiếng về từ kết quả creative_get_flow_run_status: raw/<mã>.mp3 và .json (mốc từng từ)
  python3 ngoai.py doan <tập> <thư mục>                liệt kê từng đoạn có tiếng của mỗi câu, để chọn chỗ cắt
  python3 ngoai.py xuat <tập> <thư mục>                cắt theo ngoai/<tập>.json ⇒ <thư mục>/cau/<số câu>.wav và .json {t, w: [[đầu, cuối] từng từ], to: dB}
ngoai/<tập>.json: giong {vai: [mã tiếng, [số câu theo thứ tự đọc, null: câu không dùng ở tập này]]} · cat {câu: [từ, đến]} · thay {câu: [tệp, từ, đến]} thu lại · goc {câu: [mốc từng từ]} khi máy canh sai · to {câu: dB} · hop {câu: [các bản hô chung]} · doc {từ trong kịch bản: từ đọc, hoặc cách phát âm viết hoa như 'T W IY'}
Cần: pip install soundfile pocketsphinx scipy. Tiếng ElevenLabs chỉ đưa vào kho theo điều kiện ở docs/PHIM-MOI.md (app chỉ dành cho người từ 18 tuổi trở lên)."""
import json, subprocess, os, re, sys, urllib.request, numpy as np
SR = 44100; H = os.path.dirname(os.path.abspath(__file__)); R = f'{H}/../..'; so = lambda s: re.sub(r"[^a-z']", '', s.lower())
rd = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).astype(float)
def tai(p, D):
    J = json.load(open(p)); os.makedirs(f'{D}/raw', exist_ok=True); M = {m['generation_id']: m for m in J['media']}
    for g in J['generation_links']:
        i = g['generation_id']; m = M[i]; open(f'{D}/raw/{i}.mp3', 'wb').write(urllib.request.urlopen(g['fallback_download_url']).read()); json.dump(dict(id=i, voice=m['voice']['name'], dur=m['duration_secs'], words=m['words'], prompt=m['prompt']), open(f'{D}/raw/{i}.json', 'w'), ensure_ascii=False); print(i, m['voice']['name'], m['duration_secs'])
def nhom(W):  # bỏ lời chỉ đạo trong [ ], tách câu ở [long pause]; bản thu không có [long pause] thì tách ở [pause]
    out = [[]]; tag = 0; buf = ''; moc = 'long pause]' if any('[long' == w['text'] for w in W) else ' [pause]'
    for w in W:
        if w['type'] == 'spacing': continue
        t = w['text']
        if t.startswith('['): tag = 1; buf = ''
        if tag:
            buf += ' ' + t
            if t.endswith(']'): tag = 0; buf.endswith(moc) and out.append([])
            continue
        out[-1].append((t, w['start'], w['end']))
    return out
def doan(ep, D):
    for who, (i, L) in cfg(ep)['giong'].items():
        x = rd(f'{D}/raw/{i}.mp3'); G = nhom(json.load(open(f'{D}/raw/{i}.json'))['words']); assert len(G) == len(L), (who, len(G), len(L)); e = np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, 'same'))[::441]; pk = np.percentile(e, 97); on = e > pk * .045
        for k, (g, l) in enumerate(zip(G, L)):
            a = G[k - 1][-1][2] + .05 if k else 0; b = G[k + 1][0][1] - .02 if k < len(G) - 1 else len(x) / SR; I = []; s = None
            for f in range(int(a * 100), min(len(on), int(b * 100))):
                if on[f] and s is None: s = f
                if not on[f] and s is not None: I.append([s / 100, f / 100]); s = None
            if s is not None: I.append([s / 100, min(b, len(on) / 100)])
            J = []
            for z in I:
                if J and z[0] - J[-1][1] < .12: J[-1][1] = z[1]
                else: J.append(z)
            print(who, l, ' '.join(w[0] for w in g), f'lời {g[0][1]:.2f}-{g[-1][2]:.2f}', 'đoạn', [(round(p, 2), round(q, 2), round(float(e[int(p * 100):int(q * 100) + 1].max() / pk), 2)) for p, q in J])
cfg = lambda ep: json.load(open(f'{H}/ngoai/{ep}.json'))
def xuat(ep, D):
    import soundfile as sf; from pocketsphinx import Decoder; from scipy.signal import resample_poly
    c = cfg(ep); V = [b for s in json.load(open(f"{R}/docs/kich-ban/{c['kich_ban']}.json"))['canh'] for b in s['nhip'] if b.get('en')]; d = Decoder(samprate=16000); os.makedirs(f'{D}/cau', exist_ok=True)
    for w, p in dict(zong='Z AO NG', zongs='Z AO NG Z', kwee='K W IY', kwan='K W AA N', foo='F UW').items(): d.lookup_word(w) or d.add_word(w, p, True)
    for w, p in c.get('doc', {}).items(): p.isupper() and d.add_word(w + 'vn', p, True)
    P = {'giong': 'zong', "giong's": 'zongs', 'quy': 'kwee', 'quân': 'kwan', 'quan': 'kwan', 'phu': 'foo', 'dong': 'dong', **{w: w + 'vn' if p.isupper() else p for w, p in c.get('doc', {}).items()}}
    for who, (i, L) in c['giong'].items():
        x = rd(f'{D}/raw/{i}.mp3'); G = nhom(json.load(open(f'{D}/raw/{i}.json'))['words'])
        for k, l in enumerate(map(str, L)):
            if l == 'None': continue  # câu thuộc tập khác trong một bản thu dùng chung
            f, (a, b) = (x, c['cat'][l]) if l not in c['thay'] else (rd(f"{D}/raw/{c['thay'][l][0]}"), c['thay'][l][1:]); y = f[int(a * SR):int(b * SR)].copy(); n = int(.012 * SR), int(.06 * SR); y[:n[0]] *= np.linspace(0, 1, n[0]); y[-n[1]:] *= np.linspace(1, 0, n[1])
            for u, g in c.get('ha', {}).get(l, []): y[int((u - a) * SR):] *= 10 ** (g / 20)
            t = c.get('loi', {}).get(l) or V[int(re.match(r'\d+', l)[0])]['en']; W = t.split(); q = [P.get(so(w), so(w)) for w in W if so(w)]; z = (np.clip(resample_poly(y, 160, 441) / max(1e-6, np.abs(y).max()) * .7, -1, 1) * 32767).astype(np.int16); r = []
            try: d.set_align_text(' '.join(q)); d.start_utt(); d.process_raw(z.tobytes(), full_utt=True); d.end_utt(); r = [(s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word[0] not in '<[+']
            except Exception as e: print('lỗi', l, e)
            g = [(w[1] - a, w[2] - a) for w in G[k] if so(w[0])] if len(G) == len(L) else []
            if len(r) != len(q) and l not in c['thay'] and len(g) == len(q): r = [(max(0, v[0]), min(len(y) / SR, v[1])) for v in g]; print('mốc ElevenLabs', l)  # máy canh không ra thì lấy mốc từng từ đi kèm bản thu
            if len(r) != len(q): print('LỆCH', l, q); r = [(j * len(y) / SR / len(q), (j + 1) * len(y) / SR / len(q)) for j in range(len(q))]
            if l in c['goc']: g = [v - a for v in c['goc'][l]] + [len(y) / SR - .08]; r = [(g[j], min(g[j] + .5, g[j + 1] - .03)) for j in range(len(q))]
            o = []; j = 0
            for w in W:
                if so(w): o.append([round(float(v), 2) for v in r[j]]); j += 1
                else: o.append([round(r[j - 1][1] + .02, 2), round(r[j - 1][1] + .05, 2)])
            sf.write(f'{D}/cau/{l}.wav', y, SR); json.dump(dict(t=t, w=o, to=c['to'].get(l, 0)), open(f'{D}/cau/{l}.json', 'w'), ensure_ascii=False); print(l, who, round(len(y) / SR, 2), ' '.join(f'{w}@{p[0]}' for w, p in zip(W, o)))
    for l, K in c.get('hop', {}).items():  # nhiều giọng cùng hô một chữ
        S = []
        for k in K: y = sf.read(f'{D}/cau/{k}.wav')[0]; e = np.sqrt(np.convolve(y ** 2, np.ones(441) / 441, 'same')); S.append(y[max(0, np.argmax(e > .18 * e.max()) - 600):] / np.sqrt((y[e > .2 * e.max()] ** 2).mean()))
        n = max(map(len, S)); z = sum(np.pad(h * g, (u, n + 900 - len(h) - u)) for h, g, u in zip(S, (1, .85, .9), (0, 420, 800))); T = c['loi'][K[0]]; k = len(T.split()); m = len(z) / SR; sf.write(f'{D}/cau/{l}.wav', z / np.abs(z).max() * .9, SR); json.dump(dict(t=T, w=[[round(.03 + (m - .13) * j / k, 2), round(.03 + (m - .13) * (j + 1) / k, 2)] for j in range(k)], to=c['to'].get(l, 0)), open(f'{D}/cau/{l}.json', 'w'))
if __name__ == '__main__': dict(tai=tai, doan=doan, xuat=xuat)[sys.argv[1]](*sys.argv[2:])
