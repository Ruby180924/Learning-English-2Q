# Gắn chỗ đứng đã tách (tools/content/tach/<tập>.json, do tools/xem/tach.cjs tính) vào từng nhát quay của phim
import json, os
def xep(ep, S):
    p = f'{os.path.dirname(os.path.abspath(__file__))}/tach/{ep}.json'
    if not os.path.exists(p): return S
    X = json.load(open(p)); i = 0
    for s in S:
        for b in s['beats']:
            for j, k in enumerate([b] + b.get('cuts', [])):
                k.pop('xe', None); x = X.get(f'{i}.{j}' if j else str(i))
                if x: k['xe'] = x
            i += 1
    return S
