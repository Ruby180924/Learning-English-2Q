"""Gói app thành ít tệp để đăng bản xem thử lên claude.ai: mã gộp một tệp, ảnh gộp thành gói nhỏ chỉ tải khi cần (goi-anh.js, vì mỗi bản tối đa 512 tệp), chỉ kèm tiếng của tập 1 và 2.
  python3 tools/xem/goi.py <thư mục ra> <đường dẫn esbuild>      bản thật trên GitHub Pages không cần bước này"""
import sys, os, re, json, glob, shutil, subprocess, tempfile
G = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); RA, ES = sys.argv[1:3]
os.makedirs(RA, exist_ok=True)
def chep(p):
    d = os.path.join(RA, p); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy(os.path.join(G, p), d)
tam = tempfile.mkdtemp(); shutil.copytree(G + '/js', tam + '/js'); os.makedirs(tam + '/truyen'); shutil.copy(G + '/truyen/truyen.js', tam + '/truyen')
def thay(p, a, b):
    s = open(tam + p, encoding='utf-8').read(); assert s.count(a) == 1, (p, s.count(a)); open(tam + p, 'w', encoding='utf-8').write(s.replace(a, b))
thay('/js/khoa.js', 'return i === 0 ||', 'return i < 2 ||')      # bản xem thử mở sẵn tập 2
thay('/truyen/truyen.js', "url('${nhe_(k)", "url('${self.__g(nhe_(k))")
thay('/truyen/truyen.js', "fetch(u, { priority: 'low' })", "(self.__p(u) || fetch(u, { priority: 'low' }))")
thay('/js/stage/pack.js', "'../../models/'", "'../models/'")
subprocess.run([ES, tam + '/js/app.js', '--bundle', '--format=esm', '--charset=utf8', '--log-level=warning', '--minify', '--outfile=' + RA + '/js/app.js'], check=True)
html = open(G + '/index.html', encoding='utf-8').read()
css = '\n'.join(open(f'{G}/{c}', encoding='utf-8').read() for c in re.findall(r'href="(css/[^"]+)"', html))
os.makedirs(RA + '/css', exist_ok=True); open(RA + '/css/app.css', 'w', encoding='utf-8').write(css)
bia = {e.get('cover') for e in json.load(open(G + '/content/catalog.json', encoding='utf-8'))['episodes']}
giu = lambda p: p in bia or not re.match(r'img/(ep01/|ep02/|ep0[3-9][ab]?/|icon)', p)      # tập 3 trở đi còn khoá, chỉ cần ảnh bìa; img/ep01, img/ep02 là ảnh 3D cũ không còn dùng
for f in sorted(glob.glob(G + '/img/**/*.*', recursive=True)):
    if giu(os.path.relpath(f, G)): chep(os.path.relpath(f, G))
html = re.sub(r'<link rel="(?:stylesheet|manifest|icon|apple-touch-icon)"[^>]*>', '', html).replace('</head>', '<link rel="stylesheet" href="css/app.css"></head>')
html = html.replace('<title>2Q English</title>', '<title>2Q English, giao diện sách</title>')
open(RA + '/index.html', 'w', encoding='utf-8').write(html)
for p in ['content/catalog.json', 'content/class.json', 'content/khung.json', 'content/tranh-bai.json'] + [f'content/{e}{x}.json' for e in ('ep01', 'ep02') for x in ('', '.lesson', '.words', 'a')]: chep(p)
for m in ('fonts/*.woff2', 'models/*.json', 'audio/fx/*', 'audio/ep01/*', 'audio/ep02/*', 'truyen/truyen.css', 'truyen/ep01/truyen.json', 'truyen/ep01/hinh/*.webp', 'truyen/ep01/hinh/n/*', 'truyen/ep01/hinh/*.mp4', 'truyen/ep01b/truyen.json', 'truyen/ep01b/hinh/*.webp', 'truyen/ep01b/hinh/n/*', 'truyen/ep01b/hinh/*.mp4', 'truyen/ep02/truyen.json', 'truyen/ep02/hinh/*.webp', 'truyen/ep02/hinh/n/*', 'truyen/ep02/hinh/*.mp4', 'truyen/ep02b/truyen.json', 'truyen/ep02b/hinh/*.webp', 'truyen/ep02b/hinh/n/*', 'truyen/ep02b/hinh/*.mp4'):
    for f in glob.glob(f'{G}/{m}'): chep(os.path.relpath(f, G))
# mỗi bản tối đa 256 MB: phim từ sách ep01b trở đi nén lại cho nhẹ, chỉ ở bản xem thử
from concurrent.futures import ThreadPoolExecutor
def nen(f):
    t = f + '.t.mp4'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-vf', 'scale=960:-2', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-pix_fmt', 'yuv420p', '-an', '-threads', '1', '-movflags', '+faststart', t], check=True)
    os.replace(t, f) if os.path.getsize(t) < os.path.getsize(f) else os.remove(t)
with ThreadPoolExecutor(os.cpu_count()) as e: list(e.map(nen, [f for x in ('ep01b', 'ep02', 'ep02b') for f in glob.glob(f'{RA}/truyen/{x}/hinh/*.mp4')]))
# ảnh nhỏ gộp gói, theo thứ tự trang. Để rời: phim, ảnh to của sách, ảnh gọi thẳng từ CSS
ROI = re.compile(r'img/(sach/(san/|nguoi/(?!.*-m\.)|ep0\d-(ngang|bia)|quy|hush|mieng)|icon)|.*\.mp4$'); nhom, B, so, DAU = {}, {}, 0, b'2Q goi anh v1\n\0\0'   # phần đầu tệp, để máy chủ không nhận nhầm gói là một tấm ảnh
for p in sorted(os.path.relpath(f, RA) for f in glob.glob(RA + '/img/**/*.*', recursive=True) + glob.glob(RA + '/truyen/*/hinh/n/*')):
    if not ROI.match(p): d = os.path.dirname(p); nhom.setdefault('nha' if d in ('img', 'img/ep03', 'img/ep04', 'img/ep05') or p in bia or re.match(r'img/sach/ep01-', p) else d, []).append(p)
os.makedirs(RA + '/goi', exist_ok=True)
for d, ds in nhom.items():
    ds.sort(key=lambda p: ('/n/' in p and not p.endswith(('bia.webp', 'ngang.webp')), p)); b = DAU; dau = 1
    for i, p in enumerate(ds):
        x = open(os.path.join(RA, p), 'rb').read(); B[p] = [so, len(b), len(x)]; b += x; os.remove(os.path.join(RA, p))
        if i == len(ds) - 1 or len(b) > (5e5 if dau else 13e5): open(f'{RA}/goi/{so}.bin', 'wb').write(b); so += 1; b = DAU; dau = 0
for d in sorted(glob.glob(RA + '/truyen/*/hinh')):      # phim câm: hai cảnh liền nhau một gói
    V = sorted(glob.glob(d + '/*.mp4'))
    for i in range(0, len(V), 2):
        b = DAU
        for f in V[i:i + 2]: x = open(f, 'rb').read(); B[os.path.relpath(f, RA)] = [f'p{so}', len(b), len(x)]; b += x; os.remove(f)
        open(f'{RA}/goi/p{so}.bin', 'wb').write(b); so += 1
ma = open(os.path.join(G, 'tools/xem/goi-anh.js'), encoding='utf-8').read(); t = open(RA + '/index.html', encoding='utf-8').read(); m = '<script type="module" src="js/app.js"></script>'; assert m in t
open(RA + '/index.html', 'w', encoding='utf-8').write(t.replace(m, '<script>{const __BANG=' + json.dumps(B, separators=(',', ':')) + ';\n' + ma + '}</script>' + m))
L = sorted(os.path.relpath(os.path.join(d, f), RA) for d, _, F in os.walk(RA) for f in F); print(len(L), 'tệp', round(sum(os.path.getsize(os.path.join(RA, f)) for f in L) / 1e6, 1), 'MB'); print('\n'.join(L))
assert len(L) <= 512, 'quá 512 tệp'; assert sum(os.path.getsize(os.path.join(RA, f)) for f in L) < 262e6, 'quá 256 MB'
