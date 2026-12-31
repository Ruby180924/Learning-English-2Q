# Trang hướng dẫn cho học viên

Địa chỉ: https://ruby180924.github.io/Learning-English-2Q/huong-dan/

`huong-dan/index.html`: 24 đoạn quay từ app thật, có giọng đọc, nhạc nền, tiếng động. Xem lần lượt hoặc chọn từng đoạn. Cùng nội dung có một tệp HTML tự chứa để gửi Zalo.

| Tệp | Việc |
|---|---|
| `noi-dung.json` | tiêu đề, câu trên màn hình, lời đọc của từng đoạn (ChatGPT viết, sửa ở đây rồi dựng lại) |
| `quay.cjs` | thao tác trên app bằng dữ liệu mẫu, quay màn hình, ghi mốc cú chạm. `node tools/huong-dan/quay.cjs <thư mục quay> <mã…>`, cần máy chủ thử cổng 8931, mỗi lần chạy tối đa 3 luồng |
| `giong.py` | đọc lời thành mp3 bằng Supertonic 3 (`sherpa-onnx`, tải mô hình `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` ở trang phát hành `tts-models` của k2-fsa/sherpa-onnx), giọng nữ số 2. `python3 tools/huong-dan/giong.py <mô hình> <thư mục giọng>` |
| `trang.html` | khung trang, kiểu dáng, máy phát |
| `dung.py` | ghép tất cả: `python3 tools/huong-dan/dung.py <thư mục quay> <thư mục giọng> <tệp gửi Zalo>` |

Nhạc lấy từ `tools/voice/nhac` (village, happy). Tiếng động lấy từ `gioi-thieu/am`. Giấy phép của mô hình giọng (OpenRAIL-M) yêu cầu nói rõ giọng do máy tạo, nên giữ dòng cuối trang.

Không đưa vào trang: vào trận bằng mã, bài cô giao (hiện chỉ chạy trên cùng một máy), bảo khí, khu Phụ huynh.
