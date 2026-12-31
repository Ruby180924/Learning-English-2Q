# 2Q English: quy ước cho người viết mã

App học tiếng Anh cho học sinh Việt Nam 6 đến 15 tuổi, giáo viên, phụ huynh. Trang tĩnh, mô-đun ES, không bước dựng, không thư viện ngoài (trừ `js/vendor/three.module.min.js`). Chạy được trong artifact Claude (khung cách ly) và GitHub Pages.

## Cây thư mục
`index.html` · `css/` · `js/app.js` (điều hướng `#hash`, khung bài học, Hành trình) · `js/ui.js` (đồ dùng chung) · `js/caiapp.js` (nút cài app) · `js/three3d.js` (`T3`: một khung vẽ 3D duy nhất) · `js/stage/*` (bộ máy 3D: `film.js` chiếu phim, `sets.js` bối cảnh, `life.js` cảnh vật sống: con vật, khói, sương, cờ, tia nắng; `quick.js` phim từ bản kê của giáo viên) · `js/steps/<bước>.js` · `js/screens/<màn>.js` · `sw.js` (mở khi mất mạng).
Nội dung: `content/catalog.json` (độ tuổi, chủ đề, danh sách tập) · `content/<tập>.json` (kịch bản) · `content/<tập>.lesson.json` (bài học từng mức) · `content/<tập>.words.json` · `audio/<tập>/*` · `img/<tập>/NN.webp` (ảnh từng câu, đánh số từ 00). Thêm tập, thêm chủ đề, thêm độ tuổi: `docs/LAM-TAP-MOI.md`, không phải sửa mã.

## Tập phim và danh mục (trong `js/ui.js`)
`loadCat`, `levels`, `topics`, `readyEps`, `epOf(id)`, `epNow`, `lvOf`, `doneOf`, `still(tập, số câu)`, `cover`, `artOf`. `me.ep`, `me.topic` = tập và chủ đề đang mở. `app.data(id)` chuyển sang tập khác, `app.pack(id)` đọc một tập mà không chuyển. Link vào bài: `#lesson-<bước>?ep=<tập>&lv=<mức>`.
Trong bước bài học: `ctx.epId`, `ctx.teen` (dùng `ctx.teen`, KHÔNG so `lv === 'b'`). Ô tuỳ chọn của bài học: `names`, `parent`, `speak.call.set`, `grammar.kind`, `grammar.reel`, `sound.tips`.

## Bối cảnh 3D
Mỗi bối cảnh là một hàm trong `SETS` (`js/stage/sets.js`). Cảnh vật sống: `const life = new Life(S, g, H)`, trả về trong `life`, gọi `life.tick(t)` ở `update`. Mỗi bối cảnh giữ dưới khoảng 430 nghìn tam giác, 125 lượt vẽ; máy yếu tự giảm chi tiết.

Bối cảnh có vật biến đổi (nước dâng, đồi mọc, tường dài ra, mặt trời lên: `js/stage/sets2.js`) trả thêm `pose(val, t)` đặt vật theo `val('tên')` ở thời điểm `t`, `follow(t)` chạy sau khi nhân vật đã vào chỗ, `pops: ['tên']` cho vật nhô lên hơi quá đà, `now` là bầu trời đổi theo giờ, `rain` là vùng mưa. Không giữ trạng thái giữa các khung hình: tua tới đâu cũng phải ra đúng một hình. Kịch bản điều khiển bằng `O('water', level=.5, dur=2, ...)` như với nhân vật, giá trị đầu cảnh ghi ở `start=dict(water=.2)`.

## Dàn cảnh trong kịch bản (`tools/content/epNN.py`, chiếu bằng `js/stage/film.js`)
- Mốc của một việc trong `do`, `cuts`, `anh`, `sfxt`: `at` tỉ lệ độ dài câu · `s` giây từ đầu câu · `tu` giây từ lúc cất tiếng · `chu=[từ thứ mấy ở mức a, ở mức b]` đếm từ 0, thêm `tu` để lệch · `het` giây từ lúc nói xong. Trò đùa, phản ứng nên bám `chu` hoặc `het`: thu lại giọng thì hình vẫn khớp.
- `cam=[đầu, cuối]`, mỗi góc `[x, y, z, nhìn x, y, z, độ mở]`. `cuts=[dict(chu=[4, 8], tu=-.1, o='queenie', cam=[...])]` cắt sang góc khác giữa câu. Màn dọc tự lia về người đang nói, hoặc về `o` của nhát cắt; muốn góc riêng cho màn dọc thì ghi `camd`.
- `noi='hush'`: người há miệng khác người nói. `anh`: mốc chụp ảnh của câu, không ghi thì chụp ở 0,6. `sfxt`: mốc tiếng động phải vang, không ghi thì tính từ đầu câu.
- Nhân vật đang ở cao (`y` từ 0,2) mà di chuyển thì giữ nguyên cử động, không tự chuyển sang bước đi.
- Ảnh bìa dựng riêng: `tools/content/epNN.bia.json` rồi `node tools/anh_canh.cjs epNN bia`.

## Đồ dùng chung (`js/ui.js`)
`$`, `$$`, `h(html)` ⇒ phần tử, `esc(chữ)` (bắt buộc với chữ không do mình viết), `ic('tên')` biểu tượng SVG (xem bảng `P`), `ring(k, nhãn, số_răng)`, `me` (hồ sơ trên máy: `lv` 'a'|'b', `name`, `hero`, `rice`, `xp`, `week`, `done`, `words`, `look`) + `save()`, `store.get/set`, `toast()`, `sheet(html)` ⇒ `{el, close}` (nút có `data-x` tự đóng), `sfx('ok'|'no'|'tap'|'star'|'win'|'coin'|'gong'|'sparkle')`, `sayWord(từ, {rate})`, `sayX(mã x.., chữ dự phòng)`, `sayBeat(beat, lv)`, `speak(chữ)` (giọng máy), `viOf(từ)`, `wordCard(từ, hộp)`, `gain(điểm, gạo)`, `norm`, `shuffle`, `wait`, `url('img/..')` (LUÔN dùng `url()` cho tệp).

## Bước bài học: `export async function run(ctx)`
`ctx.el` (thân), `ctx.foot`, `ctx.root`, `ctx.lv`, `ctx.L` (bài học của mức đang học), `ctx.lesson`, `ctx.beats[i]` (`en`, `vi`, `who`, `q`, `d`), `ctx.T3`, `ctx.alive` (kiểm sau mỗi `await`, false thì `return`), `ctx.onleave(f)` dọn dẹp, `ctx.bar(0..1)`, `ctx.cta(chữ, hàm, {off, c})` nút lớn ở chân trang, `ctx.clear()`, `await ctx.verdict(đúng?, tiêu đề, giải thích)` dải xanh / đỏ + nút Tiếp tục, `ctx.praise('ok'|'no')` lời Quy, `ctx.done(sao 1..3, điểm)` kết thúc. Mẫu: `js/steps/words.js`, `js/steps/watch.js`.
3D trong bước: `T3.init() && T3.mount(hộp .view3d)` rồi `await T3.show('horse', {bg, bg2, act, spin:false, cam})`; tên vật xem hàm `build` trong `js/three3d.js` (nhân vật: quan queenie quy giongkid giong mother farmer envoy king smith foe hush horse buffalo sontinh thuytinh minuong elephant horse9 rooster; vật: drum village house rice bamboo fire mountain cloud rod tent gong). Cử động: xem `js/stage/actions.js`. `(await T3.show('giong',{spin:false})).userData.actor.action('jump')` đổi cử động, `.face('happy','grin')` đổi nét mặt, `.talk = 0..1` há miệng.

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
`python3 -m http.server 8931` ở gốc kho rồi mở http://localhost:8931/. `python3 tools/check_ep.py <tập>` soát kịch bản, bài học, tiếng, ảnh của một tập. `node tools/anh_canh.cjs <tập>` chụp lại ảnh từng câu sau khi đổi kịch bản hoặc bối cảnh. Đổi mã ⇒ tăng số `CODE`, đổi tiếng hoặc ảnh ⇒ tăng số `MEDIA` trong `sw.js`.
