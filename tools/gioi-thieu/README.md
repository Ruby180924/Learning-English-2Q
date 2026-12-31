# Phim giới thiệu app (gioi-thieu/)

Trang `gioi-thieu/index.html` là phim hoạt ảnh chạy trong trình duyệt, khoảng 111 giây, có trò điền chữ ở cuối. Mọi hình đều lấy từ app: cảnh 3D quay từ bộ dựng phim, màn học chụp lúc thao tác thật, giọng cắt từ phim, nhạc và tiếng động trong `tools/voice`.

Phim đổi (giọng mới, lời mới, thêm tập) thì làm lại phần tương ứng rồi chép đè vào `gioi-thieu/`:

| Tệp | Làm gì |
|---|---|
| `quay.cjs` | quay cảnh phim, bảo tàng, Hush, tủ đồ thành MP4 (ngang `_n`, dọc `_d`) |
| `san.cjs` | quay sân Đấu trường và bản đồ Hành trình |
| `bao.cjs` | dựng ba bảo khí nền trong suốt |
| `buoc.cjs`, `hai.cjs` | chụp chín phần học, phần luyện một mình, trước và sau cú chạm |
| `anh.py` | đổi ảnh chụp sang WebP |
| `am.py` | trộn nhạc, tiếng động, giọng theo mốc cảnh; mốc `C` phải giống `C` trong `phim.js` |
| `thu.cjs`, `chu.cjs` | chụp phim ở từng giây để soát; máy chủ thử có hỗ trợ tua video |

Các tệp này chạy trong một thư mục làm việc có sẵn `app/` (bản chép của app), `web/` (bản chép của `gioi-thieu/`), `clip/`, `khung/`, `tho/`.

Lời trên phim nằm trong `index.html` và mảng `PHAN` của `phim.js`, do ChatGPT viết. Phần Bảo khí và Thi nhiều máy chưa có trong app nên giữ nhãn "Sắp có", làm xong thì bỏ nhãn.
