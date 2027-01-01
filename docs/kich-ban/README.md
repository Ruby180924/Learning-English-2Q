# Kịch bản phân cảnh

Bản nháp để duyệt lời trước khi dựng. Chưa đưa vào app: app vẫn đọc `content/<tập>.json`.

- `ep01-beginner.json`: Thánh Gióng, mức Beginner. ChatGPT viết, hai vòng. Mỗi `nhip` là một câu (`loai: "loi"`, có `dien` là chỉ đạo giọng) hoặc một đoạn không lời (`loai: "hinh"`), `giay` đã gồm khoảng nghỉ.

  **Người dùng đã duyệt** ngày 31/12/2026. Đã dựng: `tools/content/ep01a.py`.
- `ep02-beginner.json` Sơn Tinh Thủy Tinh, `ep04-beginner.json` Mai An Tiêm: ChatGPT viết, hai vòng, ngày 31/12/2026. **Người dùng đã duyệt** ngày 31/12/2026.
- `ep03-beginner.json` Bánh chưng bánh giầy, `ep05-beginner.json` Sự tích Hồ Gươm: ChatGPT viết, hai vòng, ngày 31/12/2026. **Người dùng đã duyệt** ngày 31/12/2026.

  Cả 4 tập đã dựng hình: `tools/content/ep02a.py` đến `ep05a.py`, bàn giao ở `docs/ban-giao/`.

Cách dựng: `docs/PHIM-MOI.md`. Đề bài gửi ChatGPT và máy đếm câu, từ, giây: `tools/kich_ban.py`.

Hướng làm: chia theo trình độ Beginner, Intermediate, Advanced thay cho độ tuổi. Lời ít, hình và tiếng động kể chuyện, người kể tối đa 3 câu, cảnh sau nối cảnh trước bằng một vật hoặc một tiếng động.

Các câu phải giữ nguyên văn vì bài học dùng lại nằm trong `content/ep01.lesson.json`; số thứ tự câu (`b`) trong đó phải nối lại theo phim mới.
