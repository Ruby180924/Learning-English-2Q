// node tools/huong-dan/quay.cjs <thư mục ra> <đoạn…>: thao tác thật trên app, quay màn hình theo thời gian thật, chấm tròn chỉ chỗ chạm. Cần máy chủ thử ở cổng 8931
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const W=360,H=720,D=1.5,OUT=process.argv[2],LIST=process.argv.slice(3);
const TU=Object.fromEntries([['drum',5],['horse',4],['rice',5],['fire',3],['hero',5],['village',2],['bamboo',2],['mountain',1]].map(([w,b])=>[w,{ep:'ep01',box:b,due:0,n:3}]));
const EM=(o={})=>({role:'student',lv:'a',name:'Mây',hero:'queenie',rice:185,xp:340,week:[1,1,0,1,1,0,0],done:{ep01a:{watch:3}},words:TU,look:{},khoa:{da:{ep01:1},mo:{}},...o}),DU={watch:3,words:3,listen:3,sound:3,speak:3,read:3,grammar:3,write:3,quiz:3};
const NGHIA={'cái trống':'drum','ngôi làng':'village','con ngựa':'horse','cơm':'rice','lửa':'fire','cây tre':'bamboo','ngọn núi':'mountain','anh hùng':'hero'};
const HET={ep01a:{...DU}},CHUA={ep01a:{...DU,quiz:0}},cho=t=>({cho:t}),T=(s,t=1400,...am)=>({cham:s,cho:t,am:am.length?am:0}),G=(s,v,t=900)=>({go:s,v,cho:t});
// h: màn mở đầu · em: hồ sơ mẫu · doi: chờ trước khi quay · b: các bước
const F={
 'cai-app':{h:'home',em:{done:HET,khoa:{da:{ep01:1,ep02:1},mo:{}}},doi:4000,ua:'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36',b:[cho(900),T('[data-cai]:visible',4200)]},
 'chon-vai':{h:'start',em:{role:null},doi:3000,b:[cho(1000),T('[data-r=student]',2600),T('text=6 đến 10 tuổi',4500)]},
 'biet-danh':{h:'home',em:{name:'Bạn nhỏ'},doi:3500,b:[cho(600),T('[data-role]',1300),G('#nick','Mây'),T('[data-l=b]',1000),T('[data-l=a]',900),T('.c-xong [data-x]',1500)]},
 'ban-do':{h:'home',em:{khoa:{da:{ep01:1,ep02:1},mo:{}},done:HET},doi:3500,b:[cho(1000),T('.mlab[data-i="0"]',2400),T('.mlab[data-i="1"]',2400),T('.mlab[data-i="2"]',2600)]},
 'mo-phan':{h:'home',em:{done:{}},doi:3500,b:[cho(900),T('[data-s=words]',2800),T('.btn.big.wide:has-text("Xem phim")',4200)]},
 'xem-phim':{h:'lesson-watch?ep=ep01',doi:3500,b:[cho(700),T('.bigplay',8500)]},
 'cham-tu':{h:'lesson-watch?ep=ep01',doi:3500,truoc:['.bigplay',7000],b:[cho(400),T('.cap [data-w]:nth-of-type(5)',3400)]},
 'phu-de':{h:'lesson-watch?ep=ep01',doi:3500,truoc:['.bigplay',9500],b:[cho(500),T('[data-v]',1700),T('[data-v]',1700),T('[data-r]',2600)]},
 'tu-moi':{h:'lesson-words?ep=ep01',doi:3500,b:[cho(1500),T('text=Từ tiếp theo',3200),T('text=Từ tiếp theo',3200)]},
 'nghe':{h:'lesson-listen?ep=ep01',doi:3500,b:[cho(2500),T('.k-shot',3500,'ok')]},
 'phat-am':{h:'lesson-sound?ep=ep01',doi:3500,b:[cho(2300),T('text=Thử tài nghe',3000),T('.l-body button:has-text("can\'t walk"), .scr button:has-text("can\'t walk")',3000,'ok')]},
 'noi':{h:'lesson-speak?ep=ep01',doi:4500,b:[cho(1800),T('.k-mic-b',6500,'ok',3)]},
 'goi-hinh':{h:'lesson-speak?ep=ep01',goi:1,doi:6500,b:[cho(1400),T('[data-yes]',5200),T('.cl-hint button',900),T('.cl-hint button.on',4500)]},
 'doc':{h:'lesson-read?ep=ep01',doi:3000,b:[cho(1200),T('text=Mở sách',3000),T('button:text-is("walk")',3400,'ok',.8)]},
 'ngu-phap':{h:'lesson-grammar?ep=ep01',doi:3500,b:[cho(1800),T('text=Xem tiếp',3300),T('text=Xem tiếp',3300)]},
 'viet':{h:'lesson-write?ep=ep01',doi:3500,b:[cho(1200),...[...'horse'].map((c,i)=>T(`.tile.ch:text-is("${c}")`,i>3?2800:300,...(i>3?['ok']:[])))]},
 'thu-thach':{h:'lesson-quiz?ep=ep01',em:{done:CHUA},doi:3500,b:[cho(1300),T('text=Gọi chữ về',3800),T('text=Con ngựa bay được.',3800,'ok')]},
 'mo-tap':{h:'home',em:{done:HET},doi:2300,b:[cho(5200)]},
 'hoc-lai':{h:'home',em:{done:HET,khoa:{da:{ep01:1,ep02:1},mo:{}}},doi:3500,b:[cho(700),T('.mlab[data-i="0"]',2200),T('[data-s=listen]',4500)]},
 'so-tu':{h:'words',doi:3500,b:[cho(1300),T('text=/^Ôn \\d+ từ/',3600),cho(600),T('.opt:has-text("ngọn núi")',3600,'ok')]},
 'luyen':{h:'arena',doi:3500,b:[cho(1000),T('text=Luyện một mình',3600),T('dap',3600,'ok')]},
 'doi-ao':{h:'me',doi:3500,b:[cho(900),T('.p-it[data-i="2"]',1500),T('text=/^Đổi \\d+ hạt/',2600,'coin'),T('[data-t=hat]',1300),T('.p-it[data-i="1"]',2000)]},
 'huy-hieu':{h:'me',doi:3500,b:[cho(700),T('[data-p=stat]',2600),{cuon:260,cho:2600}]},
 'gio-hoc':{h:'home',doi:3500,b:[cho(500),T('[data-role]',1100),T('[data-gio]',1100),T('.picks [data-v="20"]',1200),T('[data-sw=quiet]',1600),T('.c-xong [data-x]',2000)]},
};
const mau=()=>{const s=document.createElement('style');s.textContent='.tay{position:fixed;z-index:99999;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:#e94b3c66;border:4px solid #fff;box-shadow:0 0 0 3px #e94b3c,0 6px 16px #0005;pointer-events:none;animation:tay .75s both}@keyframes tay{0%{transform:scale(1.7);opacity:0}35%{transform:scale(1);opacity:1}55%{transform:scale(.78)}100%{transform:scale(1.15);opacity:0}}';const g=()=>document.head?document.head.append(s):setTimeout(g,30);g();
 window.__tay=(x,y)=>{const d=document.createElement('i');d.className='tay';d.style.left=x+'px';d.style.top=y+'px';document.body.append(d);setTimeout(()=>d.remove(),800)};
 window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){setTimeout(()=>this.onstart?.({}),150);setTimeout(()=>{const t=(document.querySelector('.sp-line')?.innerText||document.querySelector('.cl-hint button')?.innerText||'yes').replace(/\s+/g,' ').trim(),r=[{transcript:t,confidence:.95}];r.isFinal=true;this.onresult?.({resultIndex:0,results:[r]});setTimeout(()=>this.onend?.({}),120)},2200)}stop(){}abort(){}addEventListener(k,f){this['on'+k]=f}}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
for(const k of LIST){const f=F[k],c=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:D,hasTouch:true,isMobile:true,...(f.ua?{userAgent:f.ua}:{})}),p=await c.newPage(),E=[];p.on('pageerror',e=>E.push(e.message));await p.addInitScript(mau);await p.addInitScript(o=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();for(const k in o)localStorage.setItem('eng2q:'+k,JSON.stringify(o[k]))}},{me:EM(f.em),cai:{an:1}});
if(f.goi)await p.route('**/content/*.lesson.json*',async r=>{const j=await(await r.fetch()).json();for(const l of 'ab')j[l].speak.lines=[];await r.fulfill({json:j})});
try{await p.goto('http://localhost:8931/#'+f.h);await p.waitForTimeout(f.doi);if(f.truoc){await p.evaluate(s=>document.querySelector(s).click(),f.truoc[0]);await p.waitForTimeout(f.truoc[1])}
const M=[],dir=path.join(OUT,'khung',k);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});const s=await c.newCDPSession(p),R=[];let n=0;s.on('Page.screencastFrame',q=>{const t=q.metadata.timestamp;s.send('Page.screencastFrameAck',{sessionId:q.sessionId}).catch(()=>{});if(R.length&&t-R.at(-1)[1]<.045)return;const g=String(n++).padStart(4,'0')+'.jpg';fs.writeFile(path.join(dir,g),Buffer.from(q.data,'base64'),()=>{});R.push([g,t])});await s.send('Page.startScreencast',{format:'jpeg',quality:90});
for(const [i,x] of f.b.entries()){if(x.cuon){for(let j=0;j<20;j++){await p.evaluate(d=>{const e=[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+40&&/auto|scroll/.test(getComputedStyle(e).overflowY)).pop();if(e)e.scrollTop+=d},x.cuon/20);await p.waitForTimeout(30)}}
if(x.cham==='dap'){const w=await p.evaluate(V=>{const t=document.body.innerText.toLowerCase(),k=Object.keys(V).find(v=>t.includes(v)&&!t.includes(V[v]+'\n'+v));const e=[...document.querySelectorAll('.p-sl')].find(b=>k&&b.textContent.toLowerCase().includes(V[k]));if(e){e.dataset.dap=1;document.querySelectorAll('[data-dap]').forEach(o=>o!==e&&delete o.dataset.dap)}return k||t.slice(0,200)},NGHIA);x.cham='[data-dap]';if(!await p.$('[data-dap]')){console.log(k,'câu khác:',w);break}}
if(x.cham||x.go){const l=p.locator(x.cham||x.go).first();const q=await l.boundingBox({timeout:4000}).catch(()=>null);if(!q){console.log(k,'bước',i,'KHÔNG THẤY',x.cham||x.go,'|',(await p.$$eval('button',B=>B.filter(b=>b.offsetParent).map(b=>(b.className+'·'+b.innerText.trim().slice(0,18)+'·'+Object.keys(b.dataset)).replace(/\n/g,' ')).slice(0,22))).join(' ; '));break}
 const X=q.x+q.width/2,Y=q.y+q.height/2;M.push([Date.now()/1000+.33,'tap']);if(x.am)M.push([Date.now()/1000+.33+(x.am[1]??.35),x.am[0]]);await p.evaluate(([x,y])=>__tay(x,y),[X,Y]);await p.waitForTimeout(330);if(/mlab/.test(x.cham||''))await l.evaluate(e=>e.click());else await p.touchscreen.tap(X,Y);if(x.go){await l.fill('');for(const ch of x.v){await p.keyboard.type(ch);await p.waitForTimeout(170)}}}await p.waitForTimeout(x.cho)}
await s.send('Page.stopScreencast');const cuoi=Date.now()/1000;await p.screenshot({path:path.join(OUT,k+'-cuoi.png')});await p.waitForTimeout(150);let L='';R.forEach(([g,t],i)=>L+=`file '${g}'\nduration ${Math.max(.02,(R[i+1]?.[1]??Math.max(t+.05,cuoi-.1))-t).toFixed(3)}\n`);L+=`file '${R.at(-1)[0]}'\n`;fs.writeFileSync(path.join(dir,'l.txt'),L);
execFileSync('ffmpeg',['-v','error','-y','-f','concat','-i',path.join(dir,'l.txt'),'-vf','fps=20,scale=432:864:flags=lanczos','-an','-c:v','libx264','-preset','slow','-crf','28','-pix_fmt','yuv420p','-movflags','+faststart',path.join(OUT,k+'.mp4')]);
fs.writeFileSync(path.join(OUT,k+'.json'),JSON.stringify(M.map(([t,a])=>[+(t-R[0][1]).toFixed(2),a])));console.log(k,'ok',(R.at(-1)[1]-R[0][1]).toFixed(1)+'s',R.length+' khung',(fs.statSync(path.join(OUT,k+'.mp4')).size/1024|0)+'KB',E.length?'LỖI '+E.join(';'):'')}catch(x){console.log(k,'HỎNG',x.message.slice(0,160))}await c.close()}await b.close()})();
