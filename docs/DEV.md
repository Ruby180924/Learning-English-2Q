# 2Q English: quy ước cho người viết mã

App học tiếng Anh cho học sinh Việt Nam 6 đến 15 tuổi, giáo viên, phụ huynh. Trang tĩnh, mô-đun ES, không bước dựng, không thư viện ngoài (trừ `js/vendor/three.module.min.js`). Chạy được trong artifact Claude (khung cách ly) và GitHub Pages.

## Cây thư mục
`index.html` · `css/` · `js/app.js` (điều hướng `#hash`, khung bài học, bản đồ) · `js/ui.js` (đồ dùng chung) · `js/three3d.js` (`T3`: một khung vẽ 3D duy nhất) · `js/stage/*` (bộ máy 3D: `film.js` chiếu phim, `quick.js` phim từ bản kê của giáo viên) · `js/steps/<bước>.js` · `js/screens/<màn>.js` · `content/ep01.json` (kịch bản) · `content/ep01.lesson.json` (bài học 2 mức `a`, `b`) · `audio/ep01/*` · `img/ep01/NN.webp` (ảnh 34 câu, đánh số từ 00).

## Đồ dùng chung (`js/ui.js`)
`$`, `$$`, `h(html)` ⇒ phần tử, `esc(chữ)` (bắt buộc với chữ không do mình viết), `ic('tên')` biểu tượng SVG (xem bảng `P`), `ring(k, nhãn, số_răng)`, `me` (hồ sơ trên máy: `lv` 'a'|'b', `name`, `hero`, `rice`, `xp`, `week`, `done`, `words`, `look`) + `save()`, `store.get/set`, `toast()`, `sheet(html)` ⇒ `{el, close}` (nút có `data-x` tự đóng), `sfx('ok'|'no'|'tap'|'star'|'win'|'coin'|'gong'|'sparkle')`, `sayWord(từ, {rate})`, `sayX(mã x.., chữ dự phòng)`, `sayBeat(beat, lv)`, `speak(chữ)` (giọng máy), `viOf(từ)`, `wordCard(từ, hộp)`, `gain(điểm, gạo)`, `norm`, `shuffle`, `wait`, `url('img/..')` (LUÔN dùng `url()` cho tệp).

## Bước bài học: `export async function run(ctx)`
`ctx.el` (thân), `ctx.foot`, `ctx.root`, `ctx.lv`, `ctx.L` (bài học của mức đang học), `ctx.lesson`, `ctx.beats[i]` (`en`, `vi`, `who`, `q`, `d`), `ctx.T3`, `ctx.alive` (kiểm sau mỗi `await`, false thì `return`), `ctx.onleave(f)` dọn dẹp, `ctx.bar(0..1)`, `ctx.cta(chữ, hàm, {off, c})` nút lớn ở chân trang, `ctx.clear()`, `await ctx.verdict(đúng?, tiêu đề, giải thích)` dải xanh / đỏ + nút Tiếp tục, `ctx.praise('ok'|'no')` lời Quy, `ctx.done(sao 1..3, điểm)` kết thúc. Mẫu: `js/steps/words.js`, `js/steps/watch.js`.
3D trong bước: `T3.init() && T3.mount(hộp .view3d)` rồi `await T3.show('horse', {bg, bg2, act, spin:false, cam})`; tên vật xem hàm `build` trong `js/three3d.js` (nhân vật: quan queenie quy giongkid giong mother farmer envoy king smith foe hush horse buffalo; vật: drum village house rice bamboo fire mountain cloud rod tent gong). Cử động: xem `js/stage/actions.js`. `(await T3.show('giong',{spin:false})).userData.actor.action('jump')` đổi cử động, `.face('happy','grin')` đổi nét mặt, `.talk = 0..1` há miệng.

## Màn: `export async function open(c)`
`const e = await c.setView(html, 'lớp css')`, `c.go('home')`, `c.sub` (phần sau dấu gạch trong hash), `c.onleave(f)`, `c.topbar()`, `c.bindTop(e)`, `c.dock('words')`, `c.T3`, `c.app.lesson`, `c.app.ep`.

## Giao diện
- Bảng màu, nút `.btn` (`red jade sky leaf plum paper`, `sm big round wide`), `.card .box .tag .pill .opt .opts .tile .slots .view3d .q-title .seg table.t input.f .grid2 .desk` có sẵn trong `css/app.css`; chỉ thêm CSS vào tệp của phần mình, không sửa tệp chung.
- Phong cách: mảng màu lớn, khối đất nặn tròn, chữ `Baloo 2` cho tiêu đề và tiếng Anh, `Nunito` cho phần còn lại. Không emoji, không gradient tím, không viền trái trang trí, không chữ in hoa giãn cách, không chữ dưới 13px. Mỗi màn một hình chính.
- Hai khổ phải đẹp như nhau: 390×844 và 1280×720. Không cuộn ngang. Vùng chạm từ 44px. Bàn phím dùng được. `body.teen` (mức b) đã đổi biến màu, bo góc.
- Khung artifact chặn `alert/confirm/prompt`, `window.print`, tải tệp bằng `<a download>`, mở tab bằng script. Micro, nhận giọng nói có thể bị từ chối ⇒ luôn có đường khác để học tiếp.

## Câu chữ tiếng Việt
Từ đời thường, đọc một lần hiểu ngay. Tiêu đề 1 đến 5 từ, gọi đúng tên nội dung. Nút tối đa 4 từ, nói đúng việc sẽ xảy ra. Không giải thích thừa, không khoe, không văn dịch. Không dùng dấu gạch ngang dài, dấu "|" trong câu. Với học sinh xưng "em"; với giáo viên, phụ huynh nói trung tính. Không dọa, không chê ("Gần đúng rồi. Nghe lại nhé").

## Sư phạm đã chốt
Không mạng sống, không năng lượng, không trừ điểm. Sai thì gợi ý rồi làm lại, cuối bài ôn lại câu sai. Điểm theo độ đúng, không theo tốc độ. Bảng xếp hạng: mục tiêu chung của lớp trước, chỉ hiện nhóm đầu và tiến bộ của chính mình, không hiện ai đứng cuối. Chấm nói bằng 3 mức (Rất rõ, Gần được, Nghe lại), sau hai lần thử luôn được đi tiếp. Không lưu tiếng nói. Trẻ chỉ dùng biệt danh. Không có ô nhắn tin tự do giữa học sinh.

## Thử
Máy chủ đã chạy ở http://localhost:8931/ (gốc kho). Chụp: `node /tmp/claude-0/s/987299219811/scratchpad/eng/app.cjs '[{"o":"/đường/dẫn/ra.png","h":"lesson-listen","w":390,"v":844,"wait":6000,"me":{"lv":"b"},"act":[">button.opt","đoạn js",1500]}]'` (`act`: chuỗi bắt đầu bằng `>` là bấm theo CSS, số là chờ ms, còn lại là JS chạy trong trang). Máy này vẽ 3D bằng CPU nên chậm: mỗi lần chụp tối đa 2 màn, đừng chạy vòng lặp dài. Kiểm cú pháp: `cp tệp.js /tmp/x_<tên>.mjs && node --check /tmp/x_<tên>.mjs`.
