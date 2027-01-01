# Sách lật có tiếng (tập 1 mức Beginner, trọn vẹn cảnh 0 đến 68, dài 4 phút 15 giây)

Mở: `truyen/index.html`. Tiếng, lời, mốc từng từ lấy nguyên từ phim `ep01a`, không thu lại.

**Người dùng chốt ngày 01/01/2027:** nhân vật theo bảng `tools/sach/tuthe/dmau.webp` (3D kiểu phim hoạt hình, hơi chibi), giao diện sách lật, nhân vật có cử động. Bộ tranh tả thực kiểu người lớn đã thử và bị chê "người lớn quá".

## Làm thêm một cảnh

1. `tools/sach/ve.py`: thêm mô tả cảnh vào `SH`, khẩu hình vào `V`, tư thế sau vào `P`, rồi vẽ. Mỗi cảnh cần hình gốc `d`, thêm `v` nếu có người nói, `p` nếu có cử động.
2. `tools/sach/quaycanh.py`: khai cảnh ở bảng `C` (chỗ miệng, mắt, đầu, gió theo tỉ lệ khung hình), chạy ra `truyen/ep01/hinh/*.mp4` và `.webp`. Miệng mở theo độ to của giọng đọc (ô `m` trong `audio/<tập>/a.json`).
3. `truyen/dung.py`: xếp cảnh vào trang, đặt bóng thoại, chạy ra `truyen/ep01/truyen.json` và cắt tiếng `tieng.mp3` tới cảnh cuối đã có. Ô cuối của khung là từ bay trong tranh, như chữ can bị Hush nuốt, vì tranh vẽ không có chữ.

Máy mới: chạy `tools/sach/chuanbi.py` trước để đổi ảnh `tuthe/` thành png trong `ve/`, rồi `ve.py dot3`. Ảnh đã có thì tự bỏ qua. Vẽ xong phải đổi sang webp bỏ vào `tuthe/`, thư mục `ve/` không lên GitHub.

## Soát hình

- Sứ giả hay bị vẽ nhầm thành tráng sĩ Gióng: tả rõ áo đỏ, mũ lông chim, ria mép.
- Gióng chưa biết đi thì phải ngồi cho tới câu "I can help!".
- Hai tư thế khác nhau nhiều (thìa, bát) thì khung giữa bị bóng mờ: giữ thay đổi nhỏ hoặc dùng ô `gio`.
- Bóng thoại không che mặt người đang nói.

Gói ChatGPT Plus có giới hạn lượt vẽ: đo ngày 01/01/2027: khoảng 90 hình một lượt, hết thì chờ 5 giờ. Cảnh nào dựa vào cảnh trước phải vẽ nối đuôi nhau, nên chạy thêm một lệnh riêng cho các hình `v`, `p` không phụ thuộc.

## Giao diện cả app theo kiểu sách (người dùng yêu cầu 01/01/2027)

- `css/sach.css` nạp sau cùng, đổi màu và vật liệu toàn app: bàn gỗ, giấy ngà, viền mực. Sửa màu chung ở đây.
- `js/sach.js`: bảng `TRANH` cho biết tập nào đã có tranh mới (`img/sach/<tập>-<cảnh>.webp`) và cảnh nào đại diện cho từng phần học. Tập chưa có thì tự lấy ảnh cũ.
- Hành trình: trang trái là tranh lớn, trang phải là chín phần học xếp như một trang truyện chín khung, phần chưa mở là nét chì. Kệ sách ở dưới thay bản đồ đảo 3D.
- Sổ từ và cổng Đấu trường không dựng cảnh 3D nữa. Còn hình 3D cũ: trận đấu, tủ đồ nhân vật, tập 2 đến 5.
- Ảnh từng câu của mức Beginner (`img/ep01a/`) cắt từ tranh mới, nên bài Nghe, Đọc, Thử thách đổi theo. Bài Đọc dùng phim câm của đúng cảnh làm tranh động.
- Tập 1 đã có tranh mới ở mọi phần học, cả hai mức. Xem mục "Tranh sống trong bài học".

## Sách lật trong màn Xem phim

- `truyen/truyen.js` xuất hàm `mo(ô, tuỳ chọn)`, chạy trong shadow DOM nên kiểu chữ không lẫn với app. Trang `truyen/index.html` và `js/steps/watch.js` dùng chung.
- Tập nào có sách thì thêm `"sach": "<thư mục trong truyen/>"` vào ô `phim` của mức đó trong `content/catalog.json`. Không có ô này, hoặc sách mở lỗi, thì màn Xem phim chạy phim 3D như cũ.
- Trong app: chạm một từ để xem nghĩa, chạm phần còn lại của bóng thoại để nghe lại. Nút đầu hàng đổi giữa sách và từng cảnh.
- Mất mạng: máy chỉ giữ tranh tĩnh (12 MB) và tiếng. Phim câm 45 MB phải có mạng mới tải, không có thì sách hiện tranh tĩnh.
- Đổi tệp trong `truyen/<tập>/hinh/` thì tăng số MEDIA ở `sw.js`.

## Tranh sống trong bài học

- `js/tranh-song.js` trộn hình gốc, hình nhắm mắt đổi miệng và hình đổi tư thế bằng WebGL, nên tranh chớp mắt, nhép theo giọng, đung đưa. Máy không có WebGL hoặc bật giảm chuyển động thì hiện ảnh tĩnh.
- Tập có trong `js/tranh-bai.js` (hàm `coTranh`) dùng tranh, tập khác vẫn dựng nhân vật 3D. Tệp này tự sinh, không sửa tay.
- Thêm tranh: tả hình ở `tools/sach/bai01.py`, vẽ bằng `tools/sach/ve.py bai1 bai2 bai3 bai4`, khai chỗ mắt, miệng ở `tools/sach/bai.py` rồi chạy nó. Hình chưa vẽ thì tự bỏ qua, vẽ xong chạy lại. Xong tăng MEDIA ở `sw.js`.
- Sách mức Intermediate: `python3 tools/sach/quaycanh.py b` ra `truyen/ep01b/hinh/`, `python3 truyen/dung.py b` ra `truyen/ep01b/truyen.json`. Tiếng dùng thẳng `audio/ep01/b.mp3`. Tranh có dấu `/` là lấy từ thư mục khác trong `truyen/`.
