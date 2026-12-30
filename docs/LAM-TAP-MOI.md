# Làm một phim mới

Tài liệu này dành cho người quản lý nội dung, không cần biết lập trình. Bạn chọn truyện và duyệt, Claude viết và dựng, máy tự soát lỗi.

## Từ ý tưởng tới app

| Bước | Bạn làm gì | Claude làm gì |
|---|---|---|
| 1. Chọn truyện | Cho biết tên truyện, chủ đề, độ tuổi, điều muốn em nhớ | Tra nguồn truyện, kiểm tên người, năm, địa danh |
| 2. Kịch bản | Đọc bản tiếng Việt, sửa chỗ chưa ưng | Viết 25 đến 35 câu thoại, mỗi câu có một bản cho từng độ tuổi |
| 3. Bài học | Xem 8 từ mới và mẫu câu có hợp với lớp không | Viết đủ 9 phần học và phần cho phụ huynh |
| 4. Hình | Duyệt nhân vật mới, nếu có | Dựng cảnh, cử động, góc máy, ảnh từng câu, ảnh bìa |
| 5. Tiếng | Nghe thử cả phim một lần | Thu lời, ghép nhạc và tiếng động |
| 6. Soát | Xem thử trên điện thoại | Chạy máy soát, sửa hết chỗ sai |
| 7. Mở phim | Đồng ý cho mở | Bật phim trong danh mục, đưa lên mạng |

Trong lúc đang làm, phim vẫn hiện trên bản đồ là "Sắp có", chạm vào thì thấy câu giới thiệu.

Câu có thể gửi cho Claude:

> Làm phim Hai Bà Trưng, chủ đề Lịch sử, cho cả hai độ tuổi. Muốn em nhớ rằng hai chị em đã đứng lên giành lại đất nước. Gửi kịch bản tiếng Việt cho tôi duyệt trước khi thu tiếng.

## Những thứ dùng lại được

- **Nhân vật:** Quân, Queenie, rùa Quy, Hush, Gióng lúc nhỏ, Gióng lúc lớn, người mẹ, bác nông dân, sứ giả, nhà vua, thợ rèn, lính giặc, ngựa sắt, con trâu. Đổi tên và vai theo truyện mới.
- **Nơi chốn:** bảo tàng, làng quê, sân làng ngày hội, lò rèn, chiến trường, đỉnh núi, làng tre vàng.
- **Giọng:** 11 vai đã có giọng riêng, tập nào cũng nghe giống nhau. Nhà vua và Hush chưa có giọng, cần thì tạo thêm một lần.
- **Nhạc, tiếng động:** 7 bản nhạc theo không khí cảnh, 13 tiếng động.
- **Nghĩa của từ:** từ nào phim trước đã có nghĩa thì phim sau lấy lại.

Phim dùng toàn thứ có sẵn thì nhanh nhất. Cần voi, thuyền, cung điện hay nhân vật mới thì phải nặn thêm. Nặn một lần, các phim sau dùng lại.

## Thêm chủ đề

Mọi chủ đề, độ tuổi và phim đều nằm trong một tệp: `content/catalog.json`. Mỗi chủ đề là một dòng trong ô `topics`:

```json
{ "id": "science", "vi": "Khoa học", "color": "#1f7fb0", "icon": "bulb" }
```

- `id`: mã ngắn không dấu, đặt rồi thì giữ nguyên.
- `vi`: tên em nhìn thấy. `color`: màu của chủ đề, chọn màu đậm vì chữ trên nền màu là chữ trắng.
- `icon`: chọn trong `drum flag book star bulb face users heart rice flame trophy home map clock eye mic`.

Chủ đề chỉ hiện trên app khi có ít nhất một phim, kể cả phim sắp có. Mỗi chủ đề là một dãy đảo riêng, nên để tối đa khoảng 12 phim.

## Thêm độ tuổi

Thêm một dòng trong ô `levels`, đặt đúng thứ tự từ dễ đến khó:

```json
{ "id": "c", "vi": "Trên 15 tuổi", "short": "Trên 15", "say": "Khó", "note": "Lời thoại như người lớn nói" }
```

Tên độ tuổi tự hiện ở phần chọn tuổi, cài đặt, màn của cô và phụ huynh. Phim nào chưa có lời cho độ tuổi mới thì em học bản gần nhất. Muốn có bản riêng thì phải viết thêm lời thoại và bài học, rồi thu tiếng cho độ tuổi đó. Một phim cũng có thể chỉ làm cho một độ tuổi: ghi `"levels": ["a"]` ở dòng của phim.

## Chi phí

**Không mất tiền**

- Giọng đọc, nhạc: dùng mô hình mở, chạy ngay trên máy.
- Nhân vật, bối cảnh, ảnh: máy dựng bằng công thức có sẵn trong kho.
- Đăng app: GitHub Pages miễn phí với kho công khai.
- Phần viết và dựng: dùng lượt của gói Claude đang có. Khi hết lượt thì chờ sang lượt sau.

**Chỉ mất tiền khi bạn chọn thêm**

- Thuê người thật thu tiếng, hoặc mua giọng của dịch vụ như ElevenLabs.
- Dịch vụ tạo ảnh, tạo video bằng AI, hoặc thuê họa sĩ.
- Tên miền riêng.
- Máy chủ để đăng nhập và lưu kết quả của nhiều lớp. Hiện kết quả nằm trong máy của từng em.

## Máy soát kiểm những gì

Câu nào cũng có đủ các độ tuổi và tiếng Việt. Từ nào cũng có nghĩa. Nhân vật, nơi chốn, cử động, nhạc đều có thật trong kho. Câu hỏi có đáp án đúng nằm trong các lựa chọn. Tiếng và ảnh đã đủ. Còn một chỗ **SAI** thì chưa mở phim. Mục **NÊN XEM** là lời nhắc, phim vẫn chạy được.

Máy không biết câu chuyện có đúng sử hay không, câu văn có hay không, giọng đọc có tự nhiên không. Ba điều đó cần người nghe và đọc lại.

Các lệnh dành cho người làm kỹ thuật nằm trong [README](../README.md), mục "Thêm một tập mới".
