# Kịch bản phân cảnh

Bản nháp để duyệt lời trước khi dựng. Chưa đưa vào app: app vẫn đọc `content/<tập>.json`.

- `ep01-beginner.json`: Thánh Gióng, mức Beginner. ChatGPT viết, hai vòng. Mỗi `nhip` là một câu (`loai: "loi"`, có `dien` là chỉ đạo giọng) hoặc một đoạn không lời (`loai: "hinh"`), `giay` đã gồm khoảng nghỉ.

Hướng làm: chia theo trình độ Beginner, Intermediate, Advanced thay cho độ tuổi. Lời ít, hình và tiếng động kể chuyện, người kể tối đa 3 câu, cảnh sau nối cảnh trước bằng một vật hoặc một tiếng động.

Khi dựng cần thêm ở `js/stage/film.js`: nhịp không lời, và mất màu, đứng hình lúc Hush nuốt chữ. Các câu phải giữ nguyên văn vì bài học dùng lại nằm trong `content/ep01.lesson.json`; số thứ tự câu (`b`) trong đó phải nối lại theo phim mới.
