// Chụp nhanh nhiều thời điểm của phim rồi ghép thành một tấm để xem dàn cảnh. Gọi qua tools/xem/xem.sh
const fs=require('fs'),path=require('path'),http=require('http'),{chromium}=require('playwright');
const ROOT=path.join(__dirname,'../..'),[,,P,TL,RA,KH='640x360',COT='4',...L]=process.argv,[W,H]=KH.split('x').map(Number);
const T={'.js':'text/javascript','.json':'application/json','.html':'text/html','.css':'text/css','.webp':'image/webp','.png':'image/png','.woff2':'font/woff2'};
const PAGE=`<!doctype html><meta charset=utf8><link rel=stylesheet href=/css/fonts.css><style>body{margin:0;background:#000}canvas{display:block;width:${W}px;height:${H}px}</style><canvas id=c></canvas><script type=module>
import { Stage } from '/js/stage/stage.js'; import { Film, moc } from '/js/stage/film.js';
const S=new Stage(c,{keep:1,dpr:1}),[ep,tl]=await Promise.all(['/_p','/_t'].map(u=>fetch(u).then(r=>r.json()))); const F=new Film(S); await F.load(ep,tl,'a'); window.F=F; window.B=F.beats.map(b=>[b.t,b.e,b.q,b.d]);
window.shot=async t=>{ await F.still(t); return new Promise(k=>c.toBlob(async b=>{ const v=new Uint8Array(await b.arrayBuffer()); let s=''; for(let i=0;i<v.length;i+=8192) s+=String.fromCharCode(...v.subarray(i,i+8192)); k(btoa(s)); },'image/jpeg',.88)); };
window.ready=1;</script>`;
(async()=>{ const sv=http.createServer((q,r)=>{ const u=decodeURIComponent(q.url.split('?')[0]); if(u==='/')return r.writeHead(200,{'content-type':'text/html'}).end(PAGE); const f=u==='/_p'?P:u==='/_t'?TL:path.join(ROOT,path.normalize(u)); if(!fs.existsSync(f)||fs.statSync(f).isDirectory())return r.writeHead(404).end(); r.writeHead(200,{'content-type':T[path.extname(f)]||'application/json'}); fs.createReadStream(f).pipe(r); }); await new Promise(k=>sv.listen(0,k));
const B=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await B.newPage({viewport:{width:W,height:H}}); p.on('pageerror',e=>console.log('LỖI',e.message)); p.on('console',m=>m.type()==='error'&&console.log('CONSOLE',m.text().slice(0,400)));
await p.goto(`http://localhost:${sv.address().port}/`); await p.waitForFunction('window.ready',null,{timeout:90000}); const bs=await p.evaluate('B'); const D=fs.mkdtempSync(path.join(require('os').tmpdir(),'chup-')); let i=0;
const J=[]; for(const s of L){ const m=s.match(/^b(\d+)(?:-(\d+))?(?:([:+])([\d.]+))?$/); if(m){ const a=+m[1],b=+(m[2]||m[1]); for(let j=a;j<=b;j++){ const q=bs[j]; J.push([`b${j}${m[3]||':'}${m[4]||'.6'}`,m[3]==='+'?q[0]+ +m[4]:q[0]+(q[1]-q[0])*(m[4]?+m[4]:.6)]); } } else J.push([s,+s]); }
for(const [n,t] of J){ const s=await p.evaluate(t=>shot(t),t); fs.writeFileSync(`${D}/${String(i++).padStart(3,'0')}.jpg`,Buffer.from(s,'base64')); }
fs.writeFileSync(D+'/ten.json',JSON.stringify(J)); await B.close(); sv.close();
const {execFileSync}=require('child_process'); execFileSync('python3',[__dirname+'/ghep.py',D,RA,COT]); fs.rmSync(D,{recursive:true}); console.log('xong',J.length); })();
