"""Cho một tập lên app khi CHƯA THU GIỌNG: phim chạy đủ hình, nhân vật mấp máy miệng, phụ đề sáng từng từ, không có tiếng.
    python3 tools/chua_tieng.py ep03 ep04
Ghi vào audio/<tập>/: {a,b}.json (mốc thời gian ước theo số chữ), {a,b}.mp3 (tệp câm, dài bằng phim, để thanh tua và nút phát chạy như thường), dict.json (chỉ có nghĩa từ).
Không ghi {a,b}-v.mp3, words.mp3, extra.mp3: app thấy thiếu thì dùng giọng đọc của máy cho bài nghe, bài nói, từ mới.
Danh mục: tập loại này ghi "tieng": false, màn Xem phim sẽ báo phim chưa có tiếng.
Khi thu giọng xong: chạy tools/voice như thường (tự ghi đè các tệp trên), bỏ "tieng": false, chụp lại ảnh, tăng số MEDIA trong sw.js."""
import json, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def moc(E, lv):
    t, sc = 0., []
    for s in E['scenes']:
        a0, B = t, []
        for b in s['beats']:
            W = b[lv][0].split(); d = max(1.7, .55 + .37 * len(W)); q = t + b.get('pre', .22); L = [2.2 + len(w) + (3 if w[-1] in '.!?' else 1.5 if w[-1] in ',;:' else 0) for w in W]; k = d / sum(L); c = 0; w = []; m = ''
            for x, l in zip(W, L): z = (2.2 + len(x)) * k; w.append([round(c, 2), round(c + z * .92, 2)]); c += l * k
            for i in range(int(d * 20)): u = i / 20; v = next((v for v in w if v[0] <= u < v[1]), None); m += '0' if not v else '3685274'[(i * 3 + len(w)) % 7]
            e = q + d + b.get('post', .45); B.append(dict(t=round(t, 3), q=round(q, 3), d=round(d, 3), e=round(e, 3), w=w, m=m)); t = e
        sc.append(dict(t=round(a0, 3), e=round(t, 3), b=B))
    return dict(d=round(t + .5, 2), s=sc)
for ep in sys.argv[1:]:
    d = f'{R}/audio/{ep}'; os.makedirs(d, exist_ok=True); E = json.load(open(f'{R}/content/{ep}.json')); J = json.load(open(f'{R}/content/{ep}.lesson.json'))
    if os.path.exists(f'{d}/words.mp3'): print(ep, 'đã có tiếng thật, bỏ qua'); continue
    for lv in 'ab':
        D = moc(E, lv); json.dump(D, open(f'{d}/{lv}.json', 'w'), separators=(',', ':')); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=22050:cl=mono', '-t', str(D['d'] + .5), '-c:a', 'libmp3lame', '-b:a', '8k', f'{d}/{lv}.mp3'], check=True); print(ep, lv, D['d'], 'giây')
    json.dump(dict(w={}, x={}, vi=J['vi']), open(f'{d}/dict.json', 'w'), ensure_ascii=False, separators=(',', ':'))
