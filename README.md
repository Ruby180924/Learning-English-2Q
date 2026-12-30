# 2Q English

App học tiếng Anh cho học sinh Việt Nam 6 đến 15 tuổi. Mỗi tập là một phim hoạt hình 3D về truyền thuyết hoặc lịch sử nước ta, kèm 9 phần học: xem phim, từ mới, nghe, phát âm, nói, đọc, ngữ pháp, viết, thử thách.

Tập 1: **The Boy Who Grew** (Thánh Gióng), 34 câu thoại, hai mức: 6 đến 10 tuổi và 11 đến 15 tuổi.

| Vai | Vào bằng | Có gì |
|---|---|---|
| Học sinh | `#home` | Bản đồ các tập, 9 phần học, sổ từ, đấu trường, tủ đồ nhân vật |
| Giáo viên | `#teacher` | Lớp học, soạn phim, giao bài, câu đố, báo cáo, nhắn phụ huynh |
| Phụ huynh | `#parent` | Tuần này con nói được gì, cùng nghe 1 phút, ba câu hỏi tối nay, giới hạn học |

Đây là bản mẫu. Tên học sinh và số liệu lớp trong `content/class.json` là dữ liệu minh họa. Kết quả học lưu trong trình duyệt của từng máy, chưa có máy chủ, chưa có đăng nhập. Phòng đấu nối được nhiều máy khi mở app trong Claude; trên GitHub Pages chỉ nối được hai thẻ của cùng một máy.

## Cây thư mục

```
index.html              trang duy nhất, mọi màn mở bằng #hash
manifest.webmanifest    tên, biểu tượng khi cài lên máy
sw.js                   mở app khi mất mạng (cách gỡ ghi ở đầu tệp)
css/                    app.css dùng chung, còn lại mỗi phần một tệp
js/app.js               điều hướng, bản đồ, khung bài học
js/ui.js                đồ dùng chung: biểu tượng, lưu trữ, âm thanh, tra từ
js/speech.js            phát tiếng thu sẵn, đọc chậm, chấm nói
js/net.js  js/qr.js     phòng đấu nhiều máy, mã QR để vào phòng
js/three3d.js           khung vẽ 3D dùng chung
js/stage/               bộ máy 3D: nhân vật, cử động, bối cảnh, chiếu phim
js/steps/               9 phần của một tập, mỗi phần một tệp
js/screens/             các màn: sổ từ, đấu trường, nhân vật, giáo viên, phụ huynh
js/vendor/              three.js
content/                kịch bản, bài học, dữ liệu lớp mẫu
audio/ep01/             phim đã trộn nhạc, bản chỉ có giọng, từ đơn, câu lẻ, mốc thời gian
audio/fx/               tiếng động
models/                 nhân vật, đồ vật 3D
img/  fonts/            ảnh, phông chữ
tools/                  công cụ tạo nội dung, không cần khi chạy app
docs/DEV.md             quy ước cho người viết mã
```

Không có bước dựng, không cần cài gói. Sửa tệp rồi mở lại trang là thấy.

## Chạy thử trên máy

```bash
python3 -m http.server 8931
```

Mở <http://localhost:8931/>. Không mở thẳng `index.html` từ thư mục, vì trình duyệt chặn tải mô-đun và âm thanh.

## Thêm một tập mới

Cần Python 3 và `ffmpeg`:

```bash
pip install numpy scipy scikit-image fast-simplification kokoro-onnx faster-whisper
```

Tải hai tệp của Kokoro, đặt vào một thư mục với tên `kokoro.onnx` và `voices.bin`, rồi chỉ đường dẫn:

```bash
export KOKORO=/đường/dẫn/kokoro
```

1. **Kịch bản.** Chép `tools/content/ep01.py` thành `ep02.py`, đổi `id`, tên tập và chỗ ghi tệp ở cuối. Mỗi nhịp có lời cho hai mức `a`, `b`, góc máy và cử động.
   ```bash
   python3 tools/content/ep02.py        # ra content/ep02.json
   ```
2. **Bài học.** Chép `tools/content/lesson01.py` thành `lesson02.py`, đổi các chỗ ghi `ep01`. Máy in ra từ nào còn thiếu nghĩa tiếng Việt, bổ sung cho hết.
   ```bash
   python3 tools/content/lesson02.py    # ra ep02.lesson.json, ep02.words.json
   ```
3. **Nhân vật, đồ vật mới (nếu có).** Nặn bằng công thức trong `tools/sculpt/`, kết quả nằm ở `models/`.
   ```bash
   python3 tools/sculpt/people.py king  # một nhân vật; bỏ tên để làm lại tất cả
   python3 tools/sculpt/props.py        # đồ vật
   python3 tools/sculpt/beasts.py       # ngựa, trâu
   ```
   Bối cảnh mới viết trong `js/stage/sets.js`, cử động mới trong `js/stage/actions.js`.
4. **Giọng đọc, nhạc.** Mỗi nhân vật có một giọng, khai báo ở `VOICE` trong `tools/voice/build_ep.py`.
   ```bash
   python3 tools/voice/build_ep.py ep02 a        # phim mức 6 đến 10 tuổi
   python3 tools/voice/build_ep.py ep02 b        # phim mức 11 đến 15 tuổi
   python3 tools/voice/build_ep.py ep02 lesson   # từ đơn và câu trong bài
   ```
   Máy nghe lại từng câu và in ra câu đọc lệch chữ. Nghe thử các câu đó trước khi dùng.
5. **Ảnh từng câu.** Đặt ở `img/ep02/00.webp`, `01.webp`… theo thứ tự câu trong phim.
6. **Mở tập trong app.** Trong `js/app.js`, sửa danh sách `SERIES` cho tập đó `id` và `ready: 1`. Hiện `data()`, `progress()` và một số tệp trong `js/` còn ghi thẳng `ep01`, nên khi làm tập 2 phải cho các chỗ này nhận mã tập.
7. **Phần phụ huynh.** Trong `js/screens/parent.js`, các bảng `CAN`, `TRACK`, `TONIGHT`, `HORSE` đang viết riêng cho Thánh Gióng. Mỗi tập cần một bộ riêng. Từ mới thì thêm mẹo đọc vào bảng `TIP`. Mã `x..` lấy ở mục `lines` của bài học. Số giây đi kèm là chỗ cắt trong câu thu sẵn, thu lại tiếng thì phải nghe và chỉnh lại.

Đổi tiếng, mô hình, ảnh hoặc phông đã đăng: tăng số ở `MEDIA` trong `sw.js`.

## Đăng lên GitHub Pages

1. Đẩy mã lên nhánh `main` của kho `Learning-English-2Q`.
2. Vào **Settings**, chọn **Pages**. Mục **Source** chọn *Deploy from a branch*, nhánh `main`, thư mục `/ (root)`, bấm **Save**.
3. Đợi khoảng 1 phút, mở `https://<tên tài khoản>.github.io/Learning-English-2Q/`.

Đổi tên kho thì sửa `id`, `start_url`, `scope`, `shortcuts` trong `manifest.webmanifest` theo tên mới.

Cài lên máy: Chrome, Edge và Android có nút cài ở thanh địa chỉ hoặc trong trình đơn. iPhone, iPad mở bằng Safari, bấm Chia sẻ, chọn **Thêm vào MH chính**.

## Dữ liệu của trẻ

- Trẻ dùng biệt danh. App không hỏi tên thật, ngày sinh, số điện thoại, không xin ảnh.
- Kết quả học nằm trong bộ nhớ trình duyệt, các khóa bắt đầu bằng `eng2q:`. Phụ huynh xóa được ở mục **Giới hạn**.
- Không lưu tiếng nói. Khi luyện nói, trình duyệt đổi lời thành chữ, app chỉ giữ mức đạt. Trên Chrome, bước đổi thành chữ do dịch vụ của Google xử lý.
- Không thu tiền, không quảng cáo, không gắn mã theo dõi.

## Bản quyền thành phần

| Thành phần | Dùng cho | Giấy phép |
|---|---|---|
| [three.js](https://threejs.org) | Vẽ 3D | MIT, xem `js/vendor/three.LICENSE` |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | Giọng đọc tiếng Anh | Apache 2.0 |
| [Baloo 2](https://fonts.google.com/specimen/Baloo+2), [Nunito](https://fonts.google.com/specimen/Nunito) | Phông chữ | SIL Open Font License 1.1 |
| Nhạc, tiếng động | Cả app | Tự tổng hợp bằng `tools/voice/synth.py` |
| Nhân vật, bối cảnh, ảnh | Cả app | Tự nặn bằng `tools/sculpt/` và `js/stage/` |

Whisper (MIT) chỉ dùng lúc tạo nội dung để lấy mốc thời gian từng từ, không đi kèm app.
