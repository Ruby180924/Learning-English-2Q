"""Gói app thành ít tệp để đăng bản xem thử lên claude.ai: mã gộp vài tệp, ảnh để rời (chỉ tải khi cần), chỉ kèm tiếng của tập 1 và 2.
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
thay('/js/stage/pack.js', "'../../models/'", "'../models/'")
subprocess.run([ES, tam + '/js/app.js', '--bundle', '--format=esm', '--charset=utf8', '--log-level=warning', '--splitting', '--minify-whitespace', '--chunk-names=m-[name]-[hash]', '--outdir=' + RA + '/js'], check=True)
html = open(G + '/index.html', encoding='utf-8').read()
css = '\n'.join(open(f'{G}/{c}', encoding='utf-8').read() for c in re.findall(r'href="(css/[^"]+)"', html))
os.makedirs(RA + '/css', exist_ok=True); open(RA + '/css/app.css', 'w', encoding='utf-8').write(css)
bia = {e.get('cover') for e in json.load(open(G + '/content/catalog.json', encoding='utf-8'))['episodes']}
giu = lambda p: p in bia or not re.match(r'img/(ep02/|ep0[3-9][ab]?/|icon)', p)      # tập 3 trở đi còn khoá, chỉ cần ảnh bìa; img/ep02 là ảnh 3D cũ
for f in sorted(glob.glob(G + '/img/**/*.*', recursive=True)):
    if giu(os.path.relpath(f, G)): chep(os.path.relpath(f, G))
html = re.sub(r'<link rel="(?:stylesheet|manifest|icon|apple-touch-icon)"[^>]*>', '', html).replace('</head>', '<link rel="stylesheet" href="css/app.css"></head>')
html = html.replace('<title>2Q English</title>', '<title>2Q English, giao diện sách</title>')
open(RA + '/index.html', 'w', encoding='utf-8').write(html)
for p in ['content/catalog.json', 'content/class.json', 'content/khung.json', 'content/tranh-bai.json'] + [f'content/{e}{x}.json' for e in ('ep01', 'ep02') for x in ('', '.lesson', '.words', 'a')]: chep(p)
for m in ('fonts/*.woff2', 'models/*.json', 'audio/fx/*', 'audio/ep01/*', 'audio/ep02/*', 'truyen/truyen.css', 'truyen/ep01/truyen.json', 'truyen/ep01/hinh/*.webp', 'truyen/ep01/hinh/n/*', 'truyen/ep01/hinh/*.mp4', 'truyen/ep01b/truyen.json', 'truyen/ep01b/hinh/*.webp', 'truyen/ep01b/hinh/n/*', 'truyen/ep01b/hinh/*.mp4', 'truyen/ep02/truyen.json', 'truyen/ep02/hinh/*.webp', 'truyen/ep02/hinh/n/*', 'truyen/ep02/hinh/*.mp4'):
    for f in glob.glob(f'{G}/{m}'): chep(os.path.relpath(f, G))
L = sorted(os.path.relpath(os.path.join(d, f), RA) for d, _, F in os.walk(RA) for f in F); print(len(L), 'tệp', round(sum(os.path.getsize(os.path.join(RA, f)) for f in L) / 1e6, 1), 'MB'); print('\n'.join(L))
