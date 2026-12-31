# python3 tools/huong-dan/dung.py <thư mục quay> <thư mục giọng> <tệp gửi Zalo>: dựng huong-dan/ và một tệp HTML tự chứa
import sys,os,json,base64,re,shutil,subprocess,html
Q,GI,RA=sys.argv[1:4];H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(H));O=f'{R}/huong-dan';D=json.load(open(f'{H}/noi-dung.json'))
MAU={'cai-app':'#43aee0','chon-vai':'#12998a','biet-danh':'#d98e4a','ban-do':'#43aee0','mo-phan':'#43aee0','xem-phim':'#1c2747','cham-tu':'#1c2747','phu-de':'#1c2747','tu-moi':'#fbb21f','nghe':'#3fa7dd','phat-am':'#ff8fae','noi':'#e94b3c','goi-hinh':'#3f8a2b','doc':'#d98e4a','ngu-phap':'#12998a','viet':'#5fb944','thu-thach':'#5b4a86','mo-tap':'#43aee0','hoc-lai':'#43aee0','so-tu':'#5fb944','luyen':'#43aee0','doi-ao':'#12998a','huy-hieu':'#12998a','gio-hoc':'#d98e4a'}
# giây lấy ảnh bìa; không ghi thì lấy ngay sau cú chạm cuối
BIA={'cai-app':5,'chon-vai':7,'biet-danh':8.5,'ban-do':5.2,'mo-phan':4.5,'xem-phim':8,'cham-tu':3.5,'phu-de':3,'nghe':1.5,'mo-tap':4.4,'hoc-lai':4.5,'goi-hinh':12,'ngu-phap':6,'thu-thach':4.5,'huy-hieu':4.5,'gio-hoc':6.8,'doc':3.4,'viet':3,'so-tu':1,'noi':6}
# kéo ảnh bìa lên bao nhiêu phần trăm để thấy đúng chỗ cần xem
KEO={'mo-phan':25,'chon-vai':25,'cai-app':25,'gio-hoc':25,'mo-tap':20,'phu-de':25,'xem-phim':25,'ngu-phap':12,'noi':0,'thu-thach':10,'viet':22,'goi-hinh':14}
for x in ('clip','am','anh'):os.makedirs(f'{O}/{x}',exist_ok=True)
sh=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
shutil.copy(f'{R}/gioi-thieu/clip/hero_d.mp4',f'{O}/clip/mo.mp4')
sh('-i',f'{R}/gioi-thieu/clip/hero_d.jpg','-vf','scale=540:-1','-q:v','70',f'{O}/anh/mo.webp')
for d in D['doan']:
    k=d['ma'];shutil.copy(f'{Q}/{k}.mp4',f'{O}/clip/{k}.mp4');d['cham']=json.load(open(f'{Q}/{k}.json'));t=BIA.get(k,(d['cham'] or [[1]])[-1][0]+.9);sh('-ss',str(t),'-i',f'{Q}/{k}.mp4','-frames:v','1','-vf','scale=300:-1','-q:v','72',f'{O}/anh/{k}.webp')
for k in ['mo','cuoi',*[d['ma'] for d in D['doan']]]:shutil.copy(f'{GI}/{k}.mp3',f'{O}/am/{k}.mp3')
for k in ('tap','ok','coin','win'):shutil.copy(f'{R}/gioi-thieu/am/{k}.mp3',f'{O}/am/{k}.mp3')
N=f'{R}/tools/voice/nhac';sh('-i',f'{N}/village.mp3','-i',f'{N}/happy.mp3','-filter_complex','[0]atrim=0:54[a];[a][1]acrossfade=d=3,loudnorm=I=-20:TP=-2,afade=t=out:st=87:d=3.5','-ar','44100','-ac','1','-b:a','64k',f'{O}/am/nhac.mp3')
dai=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
PHUT=round((sum(max(dai(f'{O}/clip/{d["ma"]}.mp4'),dai(f'{O}/am/{d["ma"]}.mp3'))+1 for d in D['doan'])+dai(f'{O}/am/mo.mp3')+dai(f'{O}/am/cuoi.mp3'))/60)
e=html.escape;s=open(f'{H}/trang.html').read();PL='<svg viewBox="0 0 24 24"><path d="M8 5.2v13.6a.9.9 0 001.4.8l10.6-6.8a.9.9 0 000-1.6L9.4 4.4A.9.9 0 008 5.2z"/></svg>'
C=[(0,4),(4,19),(19,24)];nh='';ph=['',f'<p>9 phần học trong app</p>','']
for g,(a,b) in enumerate(C):
    nh+=f'<section class="nhom k" id="n{g}"><header><h2>{e(D["nhom"][g])}</h2>{ph[g]}</header><div class="luoi">'+''.join(f'<button class="the" data-i="{i}" data-m="{d["ma"]}" style="--m:{MAU[d["ma"]]};--y:-{KEO.get(d["ma"],0)}%"><span class="anh"><img src="anh/{d["ma"]}.webp" alt="" width="300" height="600" loading="lazy"></span><span class="c"><h3>{e(d["ten"])}</h3><span class="m">{e(d["chu"])}</span></span><span class="p">{PL}</span></button>' for i,d in list(enumerate(D['doan']))[a:b])+'</div></section>\n'
g=lambda d:{k:d[k] for k in ('ma','ten','chu','cham') if k in d};J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
for a,b in {'<!--NHOM-->':nh,'<!--LOI-->':''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a,b in D['loi']),'<!--PHUT-->':str(PHUT),'<!--loi_ten-->':e(D['loi_ten']),'<!--zalo-->':e(D['loi'][2][1]),'<!--ghi-->':e(D['ghi']),'<!--APP-->':'https://ruby180924.github.io/Learning-English-2Q/','/*DL*/[]':J([g(d) for d in D['doan']]),'/*MO*/{}':J({'ma':'mo',**{k:D['mo'][k] for k in('ten','chu')}}),'/*CUOI*/{}':J({'ma':'cuoi',**{k:D['cuoi'][k] for k in('ten','chu')}}),**{f'<!--{p}.{k}-->':e(D[p][k]) for p in('mo','cuoi') for k in D[p]}}.items():s=s.replace(a,b)
F=open(f'{R}/css/fonts.css').read();b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
open(f'{O}/index.html','w').write(s.replace('/*PHONG*/',re.sub(r'\s+',' ',F)).replace('<!--BIA-->','anh/mo.webp').replace('<!--GOI-->',''))
W={f'{x}/{f}':b(f'{O}/{x}/{f}') for x in('clip','am') for f in sorted(os.listdir(f'{O}/{x}'))}
t=s.replace('/*PHONG*/',re.sub(r'url\(\.\./(fonts/[^)]+)\)',lambda m:f'url(data:font/woff2;base64,{b(R+"/"+m[1])})',re.sub(r'\s+',' ',F))).replace('<!--BIA-->','data:image/webp;base64,'+b(f'{O}/anh/mo.webp'))
t=re.sub(r'src="(anh/[^"]+)"',lambda m:f'src="data:image/webp;base64,{b(O+"/"+m[1])}"',t).replace(' loading="lazy"','').replace('<!--GOI-->','<script type="application/json" id="goi">'+json.dumps(W)+'</script>')
open(RA,'w').write(t);print(PHUT,'phút · trang',os.path.getsize(f'{O}/index.html')//1024,'KB · thư mục',sum(os.path.getsize(f'{O}/{x}/{f}') for x in('clip','am','anh') for f in os.listdir(f'{O}/{x}'))//1024,'KB · tệp Zalo',round(os.path.getsize(RA)/1048576,1),'MB')
