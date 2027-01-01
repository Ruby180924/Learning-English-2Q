# 2Q English: quy ước cho người viết mã

App học tiếng Anh cho học sinh Việt Nam 6 đến 15 tuổi và giáo viên. Trang tĩnh, mô-đun ES, không bước dựng, không thư viện ngoài (trừ `js/vendor/three.module.min.js`). Chạy được trong artifact Claude (khung cách ly) và GitHub Pages.

## Cây thư mục
`index.html` · `css/` · `js/app.js` (điều hướng `#hash`, khung bài học, Hành trình) · `js/ui.js` (đồ dùng chung) · `js/caiapp.js` (nút cài app) · `js/khoa.js`, `js/khoa-man.js` (khoá tập) · `js/three3d.js` (`T3`: một khung vẽ 3D duy nhất) · `js/stage/*` (bộ máy 3D: `film.js` chiếu phim, `sets.js` bối cảnh, `life.js` cảnh vật sống: con vật, khói, sương, cờ, tia nắng; `quick.js` phim từ bản kê của giáo viên) · `js/steps/<bước>.js` · `js/screens/<màn>.js` · `sw.js` (mở khi mất mạng).
Nội dung: `content/catalog.json` (độ tuổi, chủ đề, danh sách tập) · `content/<tập>.json` (kịch bản) · `content/<tập>.lesson.json` (bài học từng mức) · `content/<tập>.words.json` · `audio/<tập>/*` · `img/<tập>/NN.webp` (ảnh từng câu, đánh số từ 00). Thêm tập, thêm chủ đề, thêm độ tuổi: `docs/LAM-TAP-MOI.md`, không phải sửa mã.

## Tập phim và danh mục (trong `js/ui.js`)
`loadCat`, `levels`, `topics`, `readyEps`, `epOf(id)`, `epNow`, `lvOf`, `doneOf`, `still(tập, số câu)`, `cover`, `artOf`. `me.ep`, `me.topic` = tập và chủ đề đang mở. `app.data(id)` chuyển sang tập khác, `app.pack(id)` đọc một tập mà không chuyển. Link vào bài: `#lesson-<bước>?ep=<tập>&lv=<mức>`.
Trong bước bài học: `ctx.epId`, `ctx.teen` (dùng `ctx.teen`, KHÔNG so `lv === 'b'`). Ô tuỳ chọn của bài học: `names`, `speak.call.set`, `grammar.kind`, `grammar.reel`, `sound.tips`.

**Mở tập khi chưa thu giọng**: `python3 tools/chua_tieng.py epNN` ghi mốc thời gian ước, tệp câm và nghĩa từ vào `audio/epNN/`, danh mục ghi `"ready": true, "tieng": false`. Thu giọng xong: chạy `tools/voice` như thường (ghi đè), bỏ `"tieng": false` (mới thu xong mức a thì ghi `"tieng": ["a"]`, mức còn lại vẫn hiện nhãn đọc phụ đề), chụp lại ảnh bằng `tools/anh_canh.cjs`, tăng số `MEDIA` trong `sw.js` (bắt buộc, vì máy của em đã lưu tệp câm).

**Màn dọc**: ô `nhin` ở một câu thoại là vật cần lọt vào khung cùng người nói (thay ô `tap` cũ, không dừng phim).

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
Từ đời thường, đọc một lần hiểu ngay. Tiêu đề 1 đến 5 từ, gọi đúng tên nội dung. Nút tối đa 4 từ, nói đúng việc sẽ xảy ra. Không giải thích thừa, không khoe, không văn dịch. Không dùng dấu gạch ngang dài, dấu "|" trong câu. App dành cho người từ 18 tuổi trở lên: gọi người học là "bạn", khu giáo viên gọi là "học viên"; với giáo viên nói trung tính. Không dọa, không chê ("Gần đúng rồi. Nghe lại nhé").

## Sư phạm đã chốt
Không mạng sống, không năng lượng, không trừ điểm. Sai thì gợi ý rồi làm lại, cuối bài ôn lại câu sai. Điểm theo độ đúng, không theo tốc độ. Bảng xếp hạng: mục tiêu chung của lớp trước, chỉ hiện nhóm đầu và tiến bộ của chính mình, không hiện ai đứng cuối. Chấm nói bằng 3 mức (Rất rõ, Gần được, Nghe lại), sau hai lần thử luôn được đi tiếp. Không lưu tiếng nói. Trẻ chỉ dùng biệt danh. Không có ô nhắn tin tự do giữa học sinh.

## Thử
`python3 -m http.server 8931` ở gốc kho rồi mở http://localhost:8931/. `python3 tools/check_ep.py <tập>` soát kịch bản, bài học, tiếng, ảnh của một tập. `node tools/anh_canh.cjs <tập>` chụp lại ảnh từng câu sau khi đổi kịch bản hoặc bối cảnh. Đổi mã ⇒ tăng số `CODE`, đổi tiếng hoặc ảnh ⇒ tăng số `MEDIA` trong `sw.js`.

## Khoá tập (`js/khoa.js`, `js/khoa-man.js`, `css/khoa.css`)
Luật là hàm thuần trong `js/khoa.js`, thử bằng node. Ổ khoá, tấm báo, lúc mở tập mới, đề Thử thách nằm ở `js/khoa-man.js`.
- **Tập**: tập đầu luôn mở. Tập sau mở khi tập liền trước (thứ tự `catalog.json`, đi liền qua các chủ đề, bỏ qua tập chưa `ready`) xong 8 phần học và Thử thách từ 2 sao, ở mức tuổi nào cũng được. Tập đã từng mở thì mở mãi. Cô xem được mọi tập bằng nút Xem trước ở Giao bài: khi vai là cô, khung bài học không ghi gì vào hồ sơ, không tính phút, thoát thì về đúng màn đó (`xemKem()`).
- **Phần học**: xem phim trước, rồi 7 phần làm thứ tự nào cũng được, đủ 8 phần mới tới Thử thách. Phần đã làm và phần cô giao luôn mở, kể cả bài quá hạn; cô giao Thử thách thì phim của tập đó cũng xem lại được. Danh sách tập cho học sinh chọn thì lấy `dsMo()`, không lấy `readyEps()`.
- **Đạt**: đúng ngay lần đầu từ 75% số câu. Làm thẳng Thử thách khi chưa đủ 8 phần (`#lesson-quiz?ep=<tập>&thi=1`): từ 90% mới mở tập sau. Chưa đạt thì làm lại không giới hạn, không trừ gì; bài cô giao là Thử thách thì hiện ở Hành trình tới khi đạt. Bước nào còn diễn sau khi có kết quả thì gọi `ctx.ghi(sao, điểm)` trước, `ctx.done` sau, để em thoát giữa màn diễn vẫn còn kết quả.
- **Đề**: lần đầu là 8 câu `quiz`. Làm lại: tối đa 5 câu vừa sai, còn lại lấy từ `quiz2`, `grammar.items`, `listen`, `read.qs`, ưu tiên câu chưa hỏi. Từ tập 2 thêm 2 câu của tập trước (`cu` = mã tập, mã tiếng ghi `ep01/x16` để `sayX` phát đúng tệp), không tải được thì thay bằng câu của tập đang học.
- **`quiz2`** (nên có, mỗi mức): 8 câu dự trữ, cùng dạng với `quiz` (`mc`, `hear`, `build`, `spell`, `pic`, `tf`), không trùng câu nào ở `quiz`, `grammar.items`, `listen`, `read.qs`; 3 đến 4 câu điểm ngữ pháp mới, 2 câu điểm cũ; câu có `x` thì phải thu tiếng như câu khác. Ô `"skill": "words" | "listen" | "grammar" | "read"` ghi thêm khi máy đoán sai phần nên xem lại.
- **Dữ liệu** `me.khoa`: `da` tập đã mở, `mo` tập được mở hộ trên máy cũ (nay không còn nút mở hộ), `vuot` đạt bằng cách làm thẳng, `thi['ep01a']` = `{ n, hoi, sai }` nhớ câu đã hỏi và câu còn sai, ghi ngay sau mỗi câu nên bỏ giữa chừng rồi vào lại vẫn là đề khác. Tập đã đạt: `dat(mã tập)`.

## Giờ học (`js/nghi.js`, `css/nghi.css`)
Giới hạn phút mỗi ngày và giờ nghỉ, em chỉnh ở Cài đặt, mục Giờ học. `rest()` cho khung bài học biết lúc nào cần nghỉ, `nap()` vẽ màn nghỉ, `tick()` đếm phút. Khoá lưu: `limits` = `{ max, quiet: { on, from, to } }`, `minutes`. "Xóa hết dữ liệu" ở Cài đặt giữ lại `limits` và phần việc của giáo viên. Vai Phụ huynh đã bỏ ngày 31/12/2026: máy cũ còn lưu vai này thì về màn chọn vai.
