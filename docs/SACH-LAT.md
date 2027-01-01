# Sách lật có tiếng (bản thử, tập 1 mức Beginner, giây 33 đến 84)

Mở: `truyen/index.html`. Tiếng, lời, mốc từng từ lấy nguyên từ phim `ep01a`, không thu lại.

**Người dùng chốt ngày 01/01/2027:** nhân vật theo bảng `tools/sach/tuthe/dmau.webp` (3D kiểu phim hoạt hình, hơi chibi), giao diện sách lật, nhân vật có cử động. Bộ tranh tả thực kiểu người lớn đã thử và bị chê "người lớn quá".

## Làm thêm một cảnh

1. `tools/sach/ve.py`: thêm mô tả cảnh vào `SH`, khẩu hình vào `V`, tư thế sau vào `P`, rồi vẽ. Mỗi cảnh cần hình gốc `d`, thêm `v` nếu có người nói, `p` nếu có cử động.
2. `tools/sach/quaycanh.py`: khai cảnh ở bảng `C` (chỗ miệng, mắt, đầu, gió theo tỉ lệ khung hình), chạy ra `truyen/ep01/hinh/*.mp4` và `.webp`. Miệng mở theo độ to của giọng đọc (ô `m` trong `audio/<tập>/a.json`).
3. `truyen/dung.py`: xếp cảnh vào trang, đặt bóng thoại, chạy ra `truyen/ep01/truyen.json`.

## Soát hình

- Sứ giả hay bị vẽ nhầm thành tráng sĩ Gióng: tả rõ áo đỏ, mũ lông chim, ria mép.
- Gióng chưa biết đi thì phải ngồi cho tới câu "I can help!".
- Hai tư thế khác nhau nhiều (thìa, bát) thì khung giữa bị bóng mờ: giữ thay đổi nhỏ hoặc dùng ô `gio`.
- Bóng thoại không che mặt người đang nói.

Gói ChatGPT Plus có giới hạn lượt vẽ: một đoạn 51 giây dùng khoảng 45 hình thì hết lượt, phải chờ vài giờ.
