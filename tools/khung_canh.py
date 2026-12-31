"""Sinh khung dàn cảnh tools/content/<tập>a.py từ kịch bản docs/kich-ban/<tập>-beginner.json và phim cũ content/<tập>.json.
  python3 tools/khung_canh.py ep03
Mỗi nhịp có sẵn lời, hình, tiếng ở dạng ghi chú và một góc máy tạm; vai và chỗ đứng chép từ cảnh cũ cùng bối cảnh. Chạy được ngay bằng tools/xem/xem.sh, việc còn lại là dàn từng nhịp. Không ghi đè tệp đã có."""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def py(v): return 'dict(' + ', '.join(f'{k}={py(x)}' for k, x in v.items()) + ')' if isinstance(v, dict) else repr(v)
def khung(ep):
    K = json.load(open(f'{R}/docs/kich-ban/{ep}-beginner.json')); P = json.load(open(f'{R}/content/{ep}.json')); ra = f'{R}/tools/content/{ep}a.py'; assert not os.path.exists(ra), 'đã có ' + ra
    M = open(f'{R}/tools/content/ep01a.py').read(); dau = M[M.index('import json, os'):M.index('\n# ----')].replace('ep01-beginner', f'{ep}-beginner').rstrip(); i = 0; dung = {}
    out = [f'"""{P["title"][1]}, bản Beginner: dàn cảnh cho kịch bản docs/kich-ban/{ep}-beginner.json ⇒ content/{ep}a.json\nCách dựng: docs/PHIM-MOI.md. Mẫu: tools/content/ep01a.py"""', dau, '']
    for c in K['canh']:
        L = [s for s in P['scenes'] if s['set'] == c['noi']]; k = dung[c['noi']] = dung.get(c['noi'], -1) + 1; s = L[min(k, len(L) - 1)] if L else P['scenes'][0]
        cam = next((b['cam'] for b in s['beats'] if b.get('cam')), [[0, 1.2, 4.2, 0, .7, 0, 34]]); cam = [cam[0], cam[0]] if isinstance(cam[0], list) else [cam, cam]; cast = {n: {**{'p': v.get('p', [0, 0]), 'r': v.get('r', 0)}, **{q: v[q] for q in ('m', 'act', 'hold', 'hide', 'scale', 'y', 'off') if q in v}} for n, v in s['cast'].items() if v.get('lv', 'a') == 'a'}
        out += [f'# {"-" * 66} {c["so"]}. {c["ten"]}', f'# {c["y"]}', f'# Nhạc: {c["nhac"]}', f'# Nối sang cảnh sau: {c["noi_sang"]}', ('' if L else '# CHƯA CÓ bối cảnh này trong phim cũ, xem lại\n') + f'canh({c["noi"]!r}, {s.get("music", "village")!r}, {py(cast)}' + (", noi='tan')" if c['so'] > 1 else ')')]
        for n in c['nhip']:
            out += [f'# {i} · {n["giay"]:g} giây · ' + (f'{n["ai"]}: {n["en"]}  ({n.get("dien", "")})' if n.get('en') else 'KHÔNG LỜI'), f'#   Hình: {n["hinh"]}'] + ([f'#   Tiếng: {n["tieng"]}'] if n.get('tieng') else []) + [f'B({i}, {cam})']; i += 1
        out.append('')
    out += [f"json.dump(dict(id='{ep}a', lv='a', title={P['title']!r}, scenes=S), open(f'{{R}}/content/{ep}a.json', 'w'), ensure_ascii=False, separators=(',', ':'))", f"print('{ep}a', len(S), 'cảnh', sum(len(s['beats']) for s in S), 'nhịp', cau[0], 'câu')", '']
    open(ra, 'w').write('\n'.join(out)); print('đã tạo', os.path.relpath(ra, R), i, 'nhịp')
if __name__ == '__main__': [khung(e) for e in sys.argv[1:]]
