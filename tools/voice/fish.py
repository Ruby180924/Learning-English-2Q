"""Thu lời bằng Fish Audio, dùng thay thu.py khi muốn giọng diễn cảm hơn. Dàn giọng chính chủ của hãng: giong/fish.json (KHÔNG dùng giọng do người khác tải lên: nhiều bản nhái người thật).
  python fish.py <tập> phim | bai          : thu câu còn thiếu. Rồi trộn: GIONG=fish python tron.py <tập> phim a
Biến môi trường: TAKES = nơi để bản thu · MODEL = s3-pro (mặc định, trả theo số chữ) | s2.1-pro-free (miễn phí, để làm thử) · FISH_API_KEY nếu chạy ngoài máy đã nối sẵn. Không ghi khoá vào kho."""
import sys, os, json, re, hashlib, subprocess, time, concurrent.futures as cf
import thu as G
from thu import H, ROOT, T, lines, say, lech, nhip, NHIP
CAST = {k: dict(v) for k, v in json.load(open(f'{H}/giong/fish.json')).items()}; MODEL = os.environ.get('MODEL', 's3-pro')
if os.environ.get('KE'): CAST['nar']['id'] = os.environ['KE']  # thử người kể khác
def cue(who, tone): c = CAST.get(who) or CAST['nar']; return c.get(tone) or c['loi']
def name(who, tone, text): c = CAST.get(who) or CAST['nar']; return hashlib.md5(f"fish|{MODEL}|{c['id']}|{cue(who, tone)}|{c.get('cao', 0)}|{say(text)}".encode()).hexdigest()[:12]
def path(who, tone, text): return f'{T}/{name(who, tone, text)}.wav'
def goi(who, tone, text, speed, out):
    c = CAST.get(who) or CAST['nar']; free = MODEL.endswith('-free'); q = cue(who, tone); q = q[:-1] + ', slowly and clearly]' if free and speed < .95 else q  # bản miễn phí không chỉnh tốc độ bằng số được, phải dặn bằng lời
    b = json.dumps(dict(text=f'{q} {say(text)}', reference_id=c['id'], format='wav', sample_rate=44100, latency='balanced' if free else 'normal', **({} if free else dict(prosody=dict(speed=speed)))))
    k = os.environ.get('FISH_API_KEY'); r = subprocess.run(['curl', '-s', '-m', '280', '-X', 'POST', 'https://api.fish.audio/v1/tts', '-H', 'content-type: application/json', '-H', f'model: {MODEL}', *(['-H', f'authorization: Bearer {k}'] if k else []), '-d', b, '-o', out + '.t', '-w', '%{http_code}'], capture_output=True, text=True)
    if r.stdout != '200': raise RuntimeError(f"{r.stdout} {open(out + '.t').read()[:200] if os.path.exists(out + '.t') else r.stderr[:200]}")
    p = c.get('cao', 0); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.t', '-ac', '1', *(['-af', f'rubberband=pitch={2 ** (p / 12):.4f}:pitchq=quality:formant=shifted'] if p else []), out], check=True); os.remove(out + '.t')
def mot(x, lv):  # thu một câu; nhanh hoặc chậm quá so với tuổi thì thu lại với tốc độ chỉnh theo, tối đa 4 lần
    p = path(*x); v0 = .92 if lv == 'a' else .96; best = None
    for k in range(4):
        q = f'{p[:-4]}-{k}.wav'
        for thu in range(4):
            try: goi(*x, round(v0, 2), q); break
            except RuntimeError as e:
                if thu == 3 or str(e)[:3] in ('400', '401', '402'): raise
                time.sleep(2 + 3 * thu)
        d = lech(q, x[2], lv)
        if best is None or d < best[0]: best and os.path.exists(best[1]) and os.remove(best[1]); best = (d, q)
        else: os.remove(q)
        if not d: break
        v0 = min(1.1, max(.78, v0 * NHIP[lv][1] / nhip(best[1], x[2])))
    os.replace(best[1], p); return x, round(nhip(p, x[2])), best[0]
if __name__ == '__main__':
    ep, part = sys.argv[1:3]; MUC = {}
    if part == 'phim':
        for s in json.load(open(f'{ROOT}/content/{ep}.json'))['scenes']:
            for b in s['beats']:
                for l in 'ab': MUC.setdefault((b['w'], b.get('tone'), b[l][0]), l)
    else: MUC = {x: 'a' for x in lines(ep, part)}
    if len(sys.argv) > 3: MUC = {x: l for x, l in MUC.items() if l in sys.argv[3]}
    L = [x for x in MUC if not os.path.exists(path(*x))]; print('cần thu', len(L), 'câu,', sum(len(x[2]) for x in L), 'chữ, bằng', MODEL, flush=True); t = time.time()
    with cf.ThreadPoolExecutor(int(os.environ.get('LUONG', 6))) as E:
        for f in cf.as_completed([E.submit(mot, x, MUC[x]) for x in L]): x, v, d = f.result(); d and print('  lệch nhịp', v, x[0], x[2][:60], flush=True)
    print('xong', round(time.time() - t), 'giây')
