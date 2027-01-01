# Dựng lại phim tập 2 đến 5 theo kiểu mới

Dành cho Claude ở các phiên làm song song. Người dùng xem phim cũ và chê: "mạch phim bị nhanh, bị cụt, không chuyển mượt mà. Cảm giác xem phim nhưng thuần túy là cần đưa ra các câu". Tập 1 (Thánh Gióng) đã viết và dựng lại theo kiểu mới, là **tập mẫu**. Việc của bạn: dựng lại tập của mình cho cùng một tay nghề.

**Đây là dựng lại phim, không phải làm lại từ đầu.** Nhân vật, bối cảnh, đồ vật, cử động, bài học của tập giữ nguyên và dùng tiếp. Phần làm mới là dàn cảnh: ai đứng đâu, làm gì, máy quay ở đâu, cảnh nối cảnh ra sao.

Chỗ nào tệp này khác `docs/LAM-SONG-SONG.md`, `docs/LAM-TAP-MOI.md` thì theo tệp này. Mục không nhắc tới (kho công khai, không ghi dữ liệu học sinh, nguồn truyện, bảo khí) vẫn giữ nguyên.

## Ai làm gì

| Phiên | Việc |
|---|---|
| **Phiên chính** | Tập 1. Kịch bản cả 5 tập (ChatGPT viết, người dùng duyệt). Thu giọng, trộn tiếng cả 5 tập. Gộp vào app |
| **Phiên dựng hình** | Mỗi lần một tập: dàn cảnh, đồ vật riêng, quay bản xem thử không tiếng, bàn giao |

Phiên dựng hình **không** viết lại lời, **không** thu giọng, **không** trộn tiếng, **không** đưa lên app. Nhờ vậy năm tập cùng một giọng văn, cùng một dàn giọng, và không tốn credit hai lần.

## Bắt đầu

```bash
git fetch origin claude/sharp-hamilton-b9wpfx && git merge --no-edit FETCH_HEAD
```

1. Làm trên nhánh riêng của phiên. Gộp nhánh trên vào trước, sau này thấy phiên chính báo có bản mới thì gộp lại.
2. Đọc hết: tệp này, `docs/kich-ban/epNN-beginner.json` (lời, nhịp, hình, tiếng đã duyệt), `docs/kich-ban/ep01-beginner.json` và `tools/content/ep01a.py` (tập mẫu), phần đầu `js/stage/film.js`, `docs/ban-giao/epNN.md` (nhân vật, đồ vật tập của bạn đã có gì).
3. Kịch bản chưa có dòng "Người dùng đã duyệt" ở `docs/kich-ban/README.md` thì **dừng, báo người dùng**, đừng dựng.
4. Xem tập mẫu chạy: chụp vài nhịp của `ep01a` bằng lệnh ở mục Xem thử.

## Phim kiểu mới khác gì

- **Hình kể chuyện, lời chỉ nói điều hình không nói được.** Khoảng một phần ba số nhịp là nhịp im. Nhịp im phải có chuyện xảy ra: một cử chỉ, một ánh mắt, một trò đùa.
- **Mỗi nhịp một hành động chính.** Đọc ô `hinh`, chọn điều quan trọng nhất, cho máy quay nhìn đúng vào đó.
- **Góc máy nối nhau.** Góc cuối nhịp trước trùng hoặc gần góc đầu nhịp sau thì cảnh trôi mượt. Muốn cắt thì cắt hẳn sang góc khác rõ rệt (khác cỡ cảnh hoặc lệch hơn 30 độ).
- **Đổi cỡ cảnh theo cảm xúc.** Toàn cảnh khi sang nơi mới, trung cảnh khi nói chuyện, cận mặt khi xúc động hay buồn cười. Đừng để cả phim một cỡ.
- **Cảnh nối cảnh bằng thứ nhìn thấy được**, theo ô `noi_sang` của kịch bản: `noi=dict(vong=[x, y], dur=1.0)` mở ra từ một vòng tròn, `noi='tan'` tan vào nhau, `noi='cat'` cắt thẳng khi hai hình khớp nhau. Không ghi thì tối đi rồi sáng lại, chỉ dùng khi thời gian trôi qua lâu.
- **Mọi người trong khung đều sống.** Ai không nói thì nghe, nhìn, phản ứng. Ba bạn luôn có việc.
- **Hình ảnh chủ đạo lặp lại ba lần** thì cùng góc máy, cùng cỡ cảnh.
- **Đoạn mất chữ**: màu rút hết, mọi thứ đứng im, chỉ ba bạn, Hush và chữ còn màu. Chữ to ở nửa trên màn hình, chừa phụ đề ở dưới. Ba giây chờ không hiện đáp án. Xem nhịp 40 đến 48 của `ep01a.py`.

## Điều cấm về hình

- **Không tô đen, đổi màu da hay màu mặt nhân vật**, kể cả để gây cười (người dùng đã bắt sửa). Cũng xem lại cảnh ánh sáng cam, cảnh đêm: da không được sậm thành màu khác.
- Không che mặt nhân vật đang diễn, không cắt mất đầu, không để chữ đè lên mắt.
- Người đang nói phải thấy mặt, không quay lưng. Lúc ôm nhau, đứng vòng quanh một vật: xếp người sang hai bên, chừa giữa cho mặt nhân vật chính. Tập 1 mắc lỗi này ba lần, chỉ lộ ra khi xem cả phim.
- Đồ cầm trên tay phải chạm tay, vật nặng phải có người đỡ, không lơ lửng, không xuyên qua mặt.
- Tay tròn không ngón, không khóc ra nước mắt. Không tả chết chóc. Trẻ em không làm việc nguy hiểm.

## Lưu ý riêng từng tập

- **Tập 2**: điện, cổng, lũ, đê đã có đủ. Cần thêm: thúng bánh nổi trên mai Quy, vua ngủ gật ngồi lên mai Quy, vòng âm thanh vàng của tiếng gáy (dùng lại `vongam` ở `ep01.js`), chữ `are` và `ing`.
- **Tập 3**: "gian bếp" quay ở góc nhà trong bối cảnh `village`, chưa có trong nhà. Cần thêm: thùng gạo, cú lùi máy lộ những bàn tay đỡ, chữ `don't`.
- **Tập 4**: có đủ các bối cảnh. Cần thêm: mâm và hai chiếc bát nhìn từ trên xuống, giày cua, chữ khắc trên dưa `There are people here.` và `There is food!`, chữ `There`, `are`.
- **Tập 5**: `field` đang là trại giặc của tập 1, kịch bản mới cần cánh đồng lúa: dựng bối cảnh riêng trong `js/stage/ep05.js` (mẫu `CANH.bosong` ở `js/stage/ep03.js`). Da bác Lê Thận đang sậm và xám trong cảnh đêm: đổi màu `head` trong `models/fisher.json` từ `#eeb183` sang `#ffc79c` như các nhân vật khác, rồi xem lại cảnh sông và cảnh nhà tranh.

## Dựng

Sinh khung một lần, sau khi kịch bản đã duyệt:

```bash
python3 tools/khung_canh.py ep03
```

Có ngay `tools/content/ep03a.py` đủ mọi nhịp, mỗi nhịp kèm lời, hình, tiếng ở dạng ghi chú, nhân vật đứng sẵn trong đúng bối cảnh của phim cũ, chạy được luôn. Việc còn lại là dàn từng nhịp: góc máy thật, cử động, nét mặt, trò đùa. Lời và thời lượng tự lấy từ kịch bản, không gõ lại. Tệp này sinh ra `content/ep03a.json`.

- `canh(bối cảnh, nhạc, dict(vai=dict(p=[x, z], r=hướng, act=…)), noi=…)` mở một cảnh. `B(số nhịp, [góc đầu, góc cuối], …việc…, cuts=[…])` là một nhịp, số nhịp đếm liền từ 0.
- Mốc: `s` giây từ đầu nhịp, `chu=[từ thứ mấy]` đúng lúc từ đó vang lên, `tu`, `het`, `at`. Trò đùa, phản ứng thì bám `chu` để lúc có giọng thật vẫn khớp. Kịch bản chỉ có một mức nên ghi `ch(3)`.
- Đi tới: `to=[x, z], dur=`. Thêm `lui=1` thì vừa di chuyển vừa giữ nguyên hướng mặt và cử động. `dur=.001` là đặt lại chỗ ngay lúc cắt cảnh.
- Mặt: `face=[mắt, miệng]`, nhìn sang: `look`. Cử động có sẵn: xem các tên trong `js/stage/actions.js`, có cả những cái mới như `gocui` (cúi nhìn), `kneel`, `apma` (áp tay vào má), `nghieng`, `apla` (áp vật vào má), `quyom` (quỳ ôm), `carry`, `cheer`, `shrug`, `hips`.
- Đứng hình và mất màu: `dict(dung=1, tru=[vai còn cử động], s=…)`, `dict(dung=0, …)`, `dict(xam=1, tai='hush', dur=…)`, `dict(xam=0, tai=[x, y, z], dur=…, giu=[…])`.
- Chữ nổi: trong `js/stage/epNN.js` viết `import { chuNoi } from './ep01.js'; VAT.chuAre = chuNoi('are', 1);` rồi dùng như một vai. `lo` là khung nét đứt ở chỗ chữ bị nuốt.
- Mưa: `dict(rain=1, …)`. Trời sầm: `dict(dark=1, …)`. Rung: `dict(shake=.5, …)`. Hiệu ứng: `dict(fx='dust' | 'spark' | 'smoke' | 'splash' | 'fire' | 'glow', …)`.
- Đồ vật, cử động mới: đặt trong `js/stage/epNN.js` (chưa có thì tạo, thêm một dòng import vào `js/stage/tap.js`). Mẫu ở `js/stage/ep01.js`, `ep03.js`.

## Xem thử

Chưa có giọng vẫn dựng được: máy ước thời gian từng từ.

```bash
tools/xem/xem.sh ep03a /tmp/xem/canh1.jpg 640x360 4 b0-9 b4:.3 b4:.9
```

Chụp **mọi nhịp** ít nhất một lần, nhịp có trò đùa hay di chuyển thì chụp hai ba thời điểm. Nhìn từng ảnh và tự hỏi: ai đang làm gì, có hiểu không cần đọc lời không, có gì che, lơ lửng, cắt đầu không. Sửa rồi chụp lại, thường cần 3 vòng.

Rồi quay cả phim để xem chuyển động (chạy nền, khoảng 15 đến 25 phút):

```bash
node tools/xem/quay.cjs $PWD/content/ep03a.json /tmp/moc/ep03a/a.json khong /tmp/xem/ep03a.mp4 --kho 960x540 --phan 3
```

Tách mp4 thành ảnh mỗi giây một tấm để soát chỗ giật, chỗ đứng đờ, chỗ chuyển cảnh. Xong **gửi mp4 cho người dùng xem**.

## Nhân vật không đè lên nhau, cầm đồ cho thật

- Xong chỗ đứng thì chạy `node tools/xem/tach.cjs epNNa <tệp mốc a.json>`: đo từng nhát quay ở khổ ngang và khổ dọc, tìm độ xê nhỏ nhất để không ai che mặt ai, ghi vào `tools/content/tach/epNNa.json`. Chạy lại `tools/content/epNNa.py` để gắn vào nội dung. Đổi lời, đổi mốc hay đổi chỗ đứng thì làm lại. Nhát xếp tay thì thêm `"khoa": 1`.
- Đồ cầm tay khai ở `js/stage/cam.js` (bảng `GRIP`): hai bàn tay tự áp vào hai bên món đồ, món đồ đi theo tay. Món do bối cảnh đặt giữa hai tay thì gọi `giuaTay(nhân vật, món, xa, cao, bán kính, tay)`.

## Không giẫm chân nhau

- Chỉ tạo và sửa tệp mang mã tập của mình: `tools/content/epNNa.py`, `content/epNNa.json`, `js/stage/epNN.js`, `docs/ban-giao/epNNa.md`, thêm một dòng import ở `js/stage/tap.js`.
- Tệp chung `js/stage/film.js`, `stage.js`, `actions.js`, `chibi.js`, `sets*.js`, `ep01.js`, `tools/voice/**`, `tools/xem/**`: **không sửa**. Thiếu gì thì viết trong `js/stage/epNN.js`. Thật sự phải đổi tệp chung thì sửa ít nhất có thể, ghi rõ vào phần bàn giao.
- Không đụng `content/catalog.json`, `sw.js`, `audio/**`, `img/**`, phim cũ `content/epNN.json`, bài học `content/epNN.lesson.json`.
- Không đẩy vào nhánh app `claude/eager-tesla-n0pqu5`, không mở pull request.
- Thấy lời thoại chưa ổn khi dựng: ghi lại đề nghị, hỏi người dùng, không tự sửa. Lời đã duyệt.
- Tên bối cảnh, đồ vật, cử động mới không được trùng tập khác: mọi tập nạp chung một sổ, tệp nạp sau đè tệp nạp trước. Đã từng trùng `dien`, `vongnuoc`, `bongquy`, `boi`. Tên của tập 4, tập 5 thì gắn thêm chữ riêng của tập (`dientiem`, `boibien`).
- Đẩy lên nhánh riêng sau mỗi cảnh xong, để hết lượt giữa chừng thì phiên khác nối tiếp được.

## Giọng và tiếng (phiên chính làm)

**Người dùng chốt ngày 31/12/2026: lời phim dùng ElevenLabs, và xác nhận app chỉ dành cho người từ 18 tuổi trở lên, không dành cho trẻ em.** Chữ trong app đã đổi theo: gọi người học là "bạn", ghi rõ "Dành cho người từ 18 tuổi trở lên" ở màn hình đầu, không còn phần nhắn phụ huynh. Viết thêm chữ mới thì giữ đúng như vậy.

Điều kiện đi kèm: ElevenLabs cấm dùng trong sản phẩm hướng tới người dưới 18 tuổi khi họ chưa đồng ý bằng văn bản. Ngày nào app đổi sang cho người dưới 18 tuổi, hoặc giao cho lớp có người dưới 18 tuổi, thì gỡ hết tiếng ElevenLabs trước, thay bằng giọng mã nguồn mở (`tools/voice/thu.py`). Không lấy giọng người dưới 18 tuổi để tạo giọng.

Giọng thu trong tài khoản ElevenLabs của người dùng, mỗi vai một giọng cố định cho cả 5 tập, ghi ở `tools/voice/ngoai/`. Phiên dựng song song vẫn để tập mới ở giọng mã nguồn mở; phiên đạo diễn thay tiếng ElevenLabs sau khi người dùng duyệt. Nhạc và tiếng động đều miễn phí hoặc tự tạo, khai ở `tools/voice/canh.py`. Tập 2 đến 5 bản mới khai riêng ở `tools/voice/rieng_moi.py`; tiếng tự tạo thêm (tù và, gươm ngân, chày giã, bong bóng, dế đêm) ở `tools/voice/synth_them.py`. Trộn xong thì kiểm ba việc: lời nổi hơn nền từ 7 dB ở mọi câu, chỗ chữ bị nuốt im hẳn, và máy nghe lại bản đã trộn vẫn ra đúng lời.

Phiên dựng hình giúp phần tiếng bằng cách ghi trong bàn giao: nhịp nào, giây thứ mấy, có tiếng gì (cửa đóng lúc 1,2 giây ở nhịp 14).

## Nối vào app (phiên chính làm, xem mẫu ở tập 1)

1. Tiếng: `tron.py epNNa phim a` với `RA=audio/epNN`, ra `a.mp3`, `a-v.mp3`, `a.json`. Tiếng và bài học vẫn để theo mã tập `epNN`, chỉ kịch bản và ảnh mang mã `epNNa`.
2. Danh mục `content/catalog.json`, dòng của tập: thêm `"phim": { "a": { "id": "epNNa" } }`. Mức không khai thì dùng phim chung như cũ.
3. Ảnh từng nhịp: `TIENG=epNN node tools/anh_canh.cjs epNNa a`, ra `img/epNNa/00.webp`…
4. Bài học mức a: mọi số cảnh (`b`, `o`) đếm theo phim riêng, kể cả nhịp không lời. Từ mới trong lời phim cần có nghĩa (`vi`) và tiếng (`words.mp3`, `dict.json`).
   Cả 5 tập: sửa thẳng `content/epNN.lesson.json`, giữ nguyên các mã câu `x…` vì đã có tiếng. Đừng chạy lại `lessonNN.py`: nó ghi đè số cảnh mới và đánh số câu lại.
   Bước Nói: câu trùng hẳn lời phim thì app phát luôn giọng trong phim, nên lấy đúng lời phim (`t`, `vi`, `who`).
   Từ đơn và câu luyện: `python3 tools/voice/bai.py epNN` (giọng Kokoro, không tốn credit), ra `words.mp3`, `extra.mp3`, `dict.json`.
5. Tăng `CODE`, `MEDIA` trong `sw.js`, rồi chạy `python3 tools/check_ep.py epNN` và mở thử 9 phần học ở hai mức.

## Bàn giao: `docs/ban-giao/epNNa.md`

- Đã dựng những cảnh nào, nhịp nào còn chưa ưng và vì sao.
- Bảng tiếng động: nhịp, giây, tiếng gì, to hay nhỏ.
- Đồ vật, cử động đã thêm. Tệp chung đã sửa (nếu có).
- Đề nghị đổi lời (nếu có), chỗ nào khác kịch bản.
- Đã kiểm: số nhịp đã chụp, có lỗi trang không, có xem khổ dọc 390x560 không.

Đẩy nhánh, báo người dùng tên nhánh. Phiên chính thu giọng, trộn, gộp, rồi gửi người dùng bản có tiếng.

## Lời dặn mở phiên

Người dùng dán đoạn này vào phiên mới, đổi số tập:

> Làm việc trên kho Ruby180924/Learning-English-2Q. Dựng lại phim tập 2, xong thì làm tập 4, theo đúng kiểu tập 1 mới. Lấy nhánh claude/sharp-hamilton-b9wpfx về, đọc docs/PHIM-MOI.md rồi làm đúng theo đó. Chỉ dàn cảnh, không viết lại lời, không thu giọng, không đưa lên app. Xong mỗi tập gửi tôi video xem thử không tiếng và tên nhánh.
