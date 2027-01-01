# 2Q English

App học tiếng Anh cho người từ 18 tuổi trở lên và giáo viên, hai mức học Beginner và Intermediate. Mỗi tập là một phim hoạt hình 3D, xếp theo chủ đề (truyền thuyết, lịch sử, thêm được chủ đề khác), kèm 9 phần học: xem phim, từ mới, nghe, phát âm, nói, đọc, ngữ pháp, viết, thử thách.

Tập 1: **The Boy Who Grew** (Thánh Gióng), hai mức: Beginner (phim riêng `ep01a`, 69 nhịp, 37 câu thoại) và Intermediate (34 câu thoại).

| Vai | Vào bằng | Có gì |
|---|---|---|
| Học viên | `#home` | Bản đồ phim theo chủ đề, 9 phần học, sổ từ, đấu trường, tủ đồ nhân vật |
| Giáo viên | `#teacher` | Lớp học, soạn phim, giao bài, câu đố, báo cáo, nhắn học viên |

Đây là bản mẫu. Tên học viên và số liệu lớp trong `content/class.json` là dữ liệu minh họa. Kết quả học lưu trong trình duyệt của từng máy, chưa có máy chủ, chưa có đăng nhập. Phòng đấu nối được nhiều máy khi mở app trong Claude; trên GitHub Pages chỉ nối được hai thẻ của cùng một máy.

## Cây thư mục

```
index.html              trang duy nhất, mọi màn mở bằng #hash
manifest.webmanifest    tên, biểu tượng khi cài lên máy
sw.js                   mở app khi mất mạng (cách gỡ ghi ở đầu tệp)
css/                    app.css dùng chung, còn lại mỗi phần một tệp
js/app.js               điều hướng, bản đồ, khung bài học
js/ui.js                đồ dùng chung: biểu tượng, lưu trữ, âm thanh, tra từ
js/nghi.js              giờ học: giới hạn mỗi ngày, giờ nghỉ, màn nghỉ
js/speech.js            phát tiếng thu sẵn, đọc chậm, chấm nói
js/net.js  js/qr.js     phòng đấu nhiều máy, mã QR để vào phòng
js/three3d.js           khung vẽ 3D dùng chung
js/stage/               bộ máy 3D: nhân vật, cử động, bối cảnh, chiếu phim
js/steps/               9 phần của một tập, mỗi phần một tệp
js/screens/             các màn: sổ từ, đấu trường, nhân vật, giáo viên
js/vendor/              three.js
content/catalog.json    danh mục: mức học, chủ đề, các phim. Thêm phim chỉ cần sửa tệp này
content/                kịch bản và bài học của từng tập, dữ liệu lớp mẫu
audio/<mã tập>/         phim đã trộn nhạc, bản chỉ có giọng, từ đơn, câu lẻ, mốc thời gian
audio/fx/               tiếng động
models/                 nhân vật, đồ vật 3D
img/<mã tập>/           ảnh từng câu của tập
img/  fonts/            ảnh bìa, biểu tượng, phông chữ
tools/                  công cụ tạo nội dung, không cần khi chạy app
docs/LAM-TAP-MOI.md     cách làm phim mới, viết cho người không lập trình
docs/DEV.md             quy ước cho người viết mã
```

Không có bước dựng, không cần cài gói. Sửa tệp rồi mở lại trang là thấy.

## Chạy thử trên máy

```bash
python3 -m http.server 8931
```

Mở <http://localhost:8931/>. Không mở thẳng `index.html` từ thư mục, vì trình duyệt chặn tải mô-đun và âm thanh.

## Thêm một tập mới

Bản tóm tắt cho người không lập trình: [docs/LAM-TAP-MOI.md](docs/LAM-TAP-MOI.md).

1. **Mở tập.** Máy tạo sẵn kịch bản, bài học có ghi chú từng ô và một dòng "sắp có" trong danh mục.
   ```bash
   python3 tools/new_ep.py ep02 "The River Trap" "Ngô Quyền trên sông Bạch Đằng" history
   ```
2. **Kịch bản.** Sửa `tools/content/ep02.py`: mỗi câu có lời cho từng mức, góc máy, cử động. Chạy xong, máy in số thứ tự các câu để dùng trong bài học.
   ```bash
   python3 tools/content/ep02.py        # ra content/ep02.json
   ```
3. **Bài học.** Sửa `tools/content/ep02_bai.py`. Máy in ra từ nào còn thiếu nghĩa tiếng Việt, bổ sung cho hết. Tập đã làm đủ để xem theo: `tools/content/lesson01.py`.
   ```bash
   python3 tools/content/ep02_bai.py    # ra ep02.lesson.json, ep02.words.json
   ```
4. **Nhân vật, đồ vật mới (nếu có).** Nặn bằng công thức trong `tools/sculpt/` (cần `numpy scipy scikit-image fast-simplification`), kết quả nằm ở `models/`.
   ```bash
   python3 tools/sculpt/people.py king  # một nhân vật; bỏ tên để làm lại tất cả
   python3 tools/sculpt/props.py        # đồ vật
   python3 tools/sculpt/beasts.py       # ngựa, trâu
   ```
   Bối cảnh mới viết trong `js/stage/sets.js`, cử động mới trong `js/stage/actions.js`.
5. **Thu lời thoại.** Mỗi nhân vật có một giọng mẫu trong `tools/voice/giong/` để giữ giọng nhất quán giữa các tập. Mỗi câu có hướng dẫn diễn riêng trong ô `dien` của kịch bản. Máy thu mỗi câu vài bản, tự chấm điểm rồi chọn bản thu có điểm cao nhất.

   Viết một hoặc hai câu ngắn bằng tiếng Anh trong ô `dien`. Nêu hành động của nhân vật, cách đổi giọng và từ cần nhấn. Nếu hai mức học cần cách diễn khác nhau, ghi riêng cho từng mức. Nếu để trống, máy dùng cách nói quen thuộc của nhân vật.
   ```python
   dien='Tiptoeing. Whispers, then bursts out laughing on the last word.'
   dien={'a': 'Sudden idea, a bit too loud.', 'b': 'Thinks it over quietly, really touched.'}
   ```
   Cần `ffmpeg` và các biến: `QWEN_VD` (thư mục mô hình Qwen3-TTS VoiceDesign), `CAMPP` (tệp `campplus.onnx`), `SPEECHMOS` (thư mục SpeechMOS), `KOKORO` (thư mục có `kokoro.onnx`, `voices.bin` cho từ đơn), `TAKES` (chỗ để bản thu).
   ```bash
   cd tools/voice
   python3 thu.py ep02 phim             # thu lời thoại, mỗi câu ba bản
   python3 thu.py ep02 bai              # thu câu luyện tập
   python3 thu.py ep02 phim xem         # bảng điểm từng câu
   python3 tron.py ep02 phim a          # ghép lời, nhạc, tiếng động: mức Beginner
   python3 tron.py ep02 phim b          # mức Intermediate
   python3 tron.py ep02 bai             # từ đơn và câu trong bài
   python3 bai.py ep02                  # hoặc: từ đơn và câu trong bài bằng giọng Kokoro, nhanh, không cần thu.py
   python3 do.py ../../audio/ep02/a-v.mp3   # mức thay đổi ngữ điệu
   ```
   Máy loại các bản thu sai lời, sai giọng nhân vật hoặc có tốc độ đọc quá nhanh hay quá chậm so với mức học. Trong số còn lại, máy chọn bản thu có ngữ điệu tự nhiên nhất và khác câu trước. Máy chỉ chấm điểm theo số liệu, không biết câu nào nghe hay. Trước khi chiếu phim, hãy nghe thử toàn bộ phim một lần. Câu nào cần chỉnh thì sửa `dien` rồi thu lại câu đó.

   Tên tiếng Việt trong lời thoại được phiên âm theo cách đọc tiếng Anh gần nhất với tên gốc. Máy chỉ dùng phiên âm khi thu. Phụ đề vẫn giữ tên gốc. Bảng phiên âm nằm ở đầu tệp `thu.py`.
6. **Ảnh.** Ảnh từng câu đặt ở `img/ep02/00.webp`, `01.webp`… theo số thứ tự câu. Ảnh bìa ghi ở ô `cover` trong danh mục.
7. **Soát rồi mở.** Hết mục SAI thì đổi `ready` của tập thành `true` trong `content/catalog.json`.
   ```bash
   python3 tools/check_ep.py ep02
   ```

Không phải sửa mã trong `js/` khi thêm phim, chủ đề hay mức học.

### Các ô trong `content/catalog.json`

| Ô | Ý nghĩa |
|---|---|
| `levels` | Mức học, xếp từ dễ đến khó. `teen: true`: dùng giao diện dành cho em lớn |
| `topics` | Chủ đề: tên, màu, biểu tượng (tên trong bảng `P` của `js/ui.js`). Chủ đề chưa có phim thì không hiện |
| `episodes` | Phim, thứ tự trong cùng chủ đề là thứ tự đảo trên bản đồ |
| `ready` | `false`: hiện "sắp có". `true`: em học được |
| `tieng` | `false`: tập mở khi chưa thu giọng. Phim chạy hình và phụ đề, bài học dùng giọng đọc của máy. Thu xong thì bỏ ô này |
| `levels` của phim | Các mức phim đã có. Em ở mức khác thì học mức gần nhất |
| `cover`, `stills` | Ảnh bìa, thư mục ảnh từng câu |
| `isle` | Cảnh trên đảo: `village mount rice beach camp bamboo lake home` |
| `focus` | Câu nào cần thấy phần nào của ảnh khi điện thoại cắt ảnh thành dải ngang, phần trăm tính từ trên xuống |

### Bộ nhớ của `sw.js`

Máy của em giữ trọn bộ phim đầu tiên và các phim em đã mở, để xem được khi mất mạng. Phim khác chưa mở thì chưa tải. Sửa mã trong `js/`, `css/` thì tăng số ở `CODE`. Đổi tiếng, mô hình, ảnh, phông đã đăng thì tăng số ở `MEDIA`.

## Đăng lên GitHub Pages

1. Đẩy mã lên nhánh `main` của kho `Learning-English-2Q`.
2. Vào **Settings**, chọn **Pages**. Mục **Source** chọn *Deploy from a branch*, nhánh `main`, thư mục `/ (root)`, bấm **Save**.
3. Đợi khoảng 1 phút, mở `https://<tên tài khoản>.github.io/Learning-English-2Q/`.

Đổi tên kho thì sửa `id`, `start_url`, `scope`, `shortcuts` trong `manifest.webmanifest` theo tên mới.

Cài lên máy: Chrome, Edge và Android có nút cài ở thanh địa chỉ hoặc trong trình đơn. iPhone, iPad mở bằng Safari, bấm Chia sẻ, chọn **Thêm vào MH chính**.

## Dữ liệu của trẻ

- Trẻ dùng biệt danh. App không hỏi tên thật, ngày sinh, số điện thoại, không xin ảnh.
- Kết quả học nằm trong bộ nhớ trình duyệt, các khóa bắt đầu bằng `eng2q:`. Xóa ở **Cài đặt**, nút **Xóa hết dữ liệu**.
- Không lưu tiếng nói. Khi luyện nói, trình duyệt đổi lời thành chữ, app chỉ giữ mức đạt. Trên Chrome, bước đổi thành chữ do dịch vụ của Google xử lý.
- Không thu tiền, không quảng cáo, không gắn mã theo dõi.

## Bản quyền thành phần

| Thành phần | Dùng cho | Giấy phép |
|---|---|---|
| [three.js](https://threejs.org) | Vẽ 3D | MIT, xem `js/vendor/three.LICENSE` |
| [ElevenLabs](https://elevenlabs.io) | Giọng các nhân vật ở phim mức Beginner của tập 1 đến 5. Điều kiện dùng ghi ở `docs/PHIM-MOI.md` | Theo điều khoản ElevenLabs, không thuộc giấy phép của kho này |
| [Qwen3-TTS 1.7B VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) | Giọng các nhân vật ở phim mức Intermediate của tập 1, 2, câu luyện tập của tập 1. Máy tạo giọng theo mô tả bằng lời, không bắt chước giọng người thật | Apache 2.0 |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | Giọng đọc từ đơn ở mọi tập, câu luyện tập từ tập 2 đến 5 | Apache 2.0 |
| [Baloo 2](https://fonts.google.com/specimen/Baloo+2), [Nunito](https://fonts.google.com/specimen/Nunito) | Phông chữ | SIL Open Font License 1.1 |
| [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) | Nhạc nền | MIT |
| [BigSoundBank](https://bigsoundbank.com), [Freesound](https://freesound.org) | Tiếng động thực tế trong cảnh gồm tiếng gió, mưa, chim, ngựa và trống đồng. Nguồn từng tệp tại `tools/voice/tieng/NGUON.md` | CC0 |
| Tiếng báo đúng, sai, chạm nút | Cả app | Tự tổng hợp bằng `tools/voice/synth.py` |
| Nhân vật, bối cảnh, ảnh | Cả app | Tự nặn bằng `tools/sculpt/` và `js/stage/` |

Các công cụ dưới đây chỉ chạy lúc tạo nội dung, không đi kèm app:

| Công cụ | Dùng để | Giấy phép |
|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Kiểm tra lời thoại, lấy mốc thời gian từng từ | MIT |
| [CAM++, 3D-Speaker](https://github.com/modelscope/3D-Speaker) | Điểm khớp giọng nhân vật | Apache 2.0 |
| [UTMOS22, SpeechMOS](https://github.com/tarepan/SpeechMOS) | Điểm tự nhiên của giọng | MIT |
| [Praat, parselmouth](https://github.com/YannickJadoul/Parselmouth) | Mức thay đổi ngữ điệu | GPL 3.0 |
