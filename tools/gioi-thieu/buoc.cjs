// node buoc.cjs <phần…>: mở phần học thật, chụp trước và sau từng cú chạm, ghi lại chỗ chạm
const {chromium}=require('playwright'),fs=require('fs');const W=390,H=760;
const X=s=>({s}),F={
 watch:[8000,[async p=>{const b=await p.$('.bigplay');if(b)await b.click();await p.waitForTimeout(9000);return null}],['.cap [data-w]',2,1200]],
 words:[8000,['text=Từ tiếp theo',0,3500],['text=Từ tiếp theo',0,3500]],
 listen:[7000,['ANH:/12.webp',0,1700]],
 sound:[6000,['.cl-r .opt, .tile, [data-kb], button:has-text("can")',0,1500]],
 speak:[7000,['.p-mic, .mic, button[aria-label*="ói"], .sun',0,1500]],
 read:[6000,['text=Mở sách',0,3500],['TEXT:walk',0,1800]],
 grammar:[7000,['text=Xem tiếp',0,3500]],
 write:[6000,...'horse'.split('').map((c,i)=>[`XEP:${c}`,0,i>3?1200:350])],
 solo:[7000,['text=Luyện một mình',0,5000],['.ar-o, .p-o, [data-o]',0,2200]],
 me:[7000],
 words2:[7000],
 quiz:[8000,['text=Gọi chữ về',0,3000],['TEXT:Con ngựa bay được.',0,2600]],
};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
for(const k of process.argv.slice(2)){const c=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:2,hasTouch:true,isMobile:true}),p=await c.newPage(),R=[];p.on('pageerror',e=>console.log(k,'ERR',e.message));await p.addInitScript(m=>{if(!localStorage.getItem('eng2q:me'))localStorage.setItem('eng2q:me',JSON.stringify(m));window.SpeechRecognition=window.webkitSpeechRecognition=class extends EventTarget{start(){setTimeout(()=>{const e=new Event('start');this.onstart?.(e);this.dispatchEvent(e)},150)}stop(){}abort(){}};Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8});Object.defineProperty(navigator,'deviceMemory',{get:()=>8})},{role:'student',lv:'a',name:'Mây',hero:'queenie',rice:185,xp:340,week:[1,1,0,1,1,0,0],done:{ep01a:{watch:3,words:3,listen:3,sound:2}},words:Object.fromEntries([['drum',5],['horse',4],['rice',5],['fire',3],['hero',5],['village',5],['bamboo',4],['mountain',5]].map(([w,b])=>[w,{t:1,box:b}])),look:{}});
try{await p.goto('http://localhost:8971/index.html#'+({solo:'arena',me:'me',words2:'words'}[k]||'lesson-'+k));const [w0,...L]=F[k];await p.waitForTimeout(w0);let n=0;const chup=async()=>p.screenshot({path:`tho/b_${k}${n++}.png`});if(typeof L[0]?.[0]!=='function')await chup();
for(const [s,i,w] of L){if(typeof s==='function'){await s(p);await chup();continue}let e;if(s.startsWith('XEP:'))e=(await p.$$('button')).length&&await p.evaluateHandle(c=>[...document.querySelectorAll('.l-body button,.l-foot button,button')].find(b=>b.textContent.trim()===c&&!b.disabled&&b.getBoundingClientRect().top>innerHeight*.5),s[4]).then(h=>h.asElement());else if(s.startsWith('ANH:'))e=await p.evaluateHandle(c=>[...document.querySelectorAll('.k-shot')].find(b=>b.outerHTML.includes(c)),s.slice(4)).then(h=>h.asElement());else if(s.startsWith('TEXT:'))e=await p.evaluateHandle(c=>[...document.querySelectorAll('button')].filter(b=>b.textContent.replace(/^\d/,'').trim()===c).pop(),s.slice(5)).then(h=>h.asElement());else e=(await p.$$(s)).filter(Boolean)[i];if(!e){console.log(k,'không thấy',s,(await p.$$eval('button',B=>B.map(b=>b.className+':'+b.textContent.trim().slice(0,20)).join(' | '))).slice(0,600));continue}const q=await e.boundingBox();R.push([+((q.x+q.width/2)/W).toFixed(3),+((q.y+q.height/2)/H).toFixed(3)]);await e.click({force:true,timeout:3000}).catch(x=>console.log(k,x.message.slice(0,90)));await p.waitForTimeout(w);if(k!=='write'||w>1000)await chup()}
fs.writeFileSync(`tho/b_${k}.json`,JSON.stringify({n,tap:R}));console.log(k,n,JSON.stringify(R))}catch(x){console.log(k,'HỎNG',x.message.slice(0,200))}await c.close()}await b.close()})()
