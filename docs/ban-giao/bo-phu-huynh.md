# Bàn giao: bỏ màn Phụ huynh, khung hình tập 5

Làm trên nhánh `claude/sharp-hamilton-b9wpfx`, gộp vào nhánh app ngày 31/12/2026, sau bản mở tập 2.

## Đã làm

- Gỡ vai và màn Phụ huynh: xoá `js/screens/parent.js`, `css/parent.css`, nút chọn vai, nút mở hộ tập trong `js/khoa-man.js`. Máy cũ còn lưu vai này, hoặc mở đường dẫn `#parent`, thì về màn chọn vai và giữ nguyên tiến độ của em.
- Bốn chức năng chuyển sang Cài đặt của học sinh: giới hạn phút mỗi ngày, giờ nghỉ (`js/nghi.js`, `css/nghi.css`), tiếng khi bấm nút, xoá hết dữ liệu (`js/app.js`). Giới hạn đã đặt trước đây vẫn có hiệu lực.
- Tập đã được ba mẹ mở hộ vẫn mở. Từ nay muốn mở sớm một tập thì cô giao bài của tập đó.
- Cô vẫn soạn và chép lời nhắn cho gia đình. Bỏ dòng "Lời nhắn hiện ở mục Phụ huynh".
- `tools/new_ep.py`, `tools/check_ep.py`, `README.md`, `docs/`: bỏ phần phụ huynh.
- `js/steps/speak.js`: khai cỡ người cho `leloi`, `vualoi`, `kimquy`, `fisher`.
- `sw.js`: `CODE` 11, `MEDIA` 7. Hai phiên cùng tăng thì lấy số lớn hơn cả hai.

## Để lại cho phiên thu giọng

- **Tập 3: bỏ phần phụ huynh trước khi thu.** Trong `tools/content/lesson03.py` xoá khối `NHA` và `parent=NHA`, chạy lại tệp, rồi mới thu. Khối này nằm trước các câu của phần Nói, Đọc nên bỏ đi thì mã câu `x..` đổi. Nhánh này chưa đụng vào để không lệch mã với bản thu đang làm.
- **Tập 2:** `NHA` trong `tools/content/lesson02.py` và ô `parent` trong `content/ep02.lesson.json` không còn chỗ dùng. Để nguyên cũng không ảnh hưởng gì, vì tiếng đã thu theo mã câu hiện có.
- **Tập 1:** `HOME` và `PARENT` trong `tools/content/lesson01.py` không còn chỗ dùng. Trong 26 câu của phần đó có 4 câu (`x35`, `x92`, `x93`, `x95`) bài học vẫn dùng, nên khi thu lại giọng mới chỉ bỏ được 22 câu.
- `docs/KHUNG-CHUONG-TRINH.md` còn hai chỗ dặn "ghi cho phụ huynh" (nguyên tắc 9 và mục tham chiếu chương trình). Cần chọn nơi khác để ghi.
- An Tiêm (tập 4) chưa khai trong `TALL`: búi tóc chạm mép trên khi gọi hình.
