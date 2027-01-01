# Bàn giao phim tập 5 bản Beginner: The Turtle and the Sword (Sự tích Hồ Gươm)

**Nhánh:** `claude/brave-mccarthy-g7titd`, tách từ `claude/sharp-hamilton-b9wpfx`.

**Trạng thái:** dàn cảnh xong cả 7 cảnh, 72 nhịp, 41 câu, 261,1 giây. Kịch bản tập 5 được người dùng duyệt ngày 31/12/2026 ("Ok, dựng nhá."). Chưa thu giọng, chưa trộn tiếng, chưa vào danh mục.

| Tệp | Là gì |
|---|---|
| `tools/content/ep05a.py` | Dàn cảnh. Chạy lại ra `content/ep05a.json` |
| `content/ep05a.json` | Dữ liệu phim |
| `js/stage/ep05a.js` | Đồ vật, dáng người, bối cảnh riêng của bản dựng lại. Lấy gươm, vảy, vỏ trứng, hồ, nhà, gốc đa có sẵn trong `ep05.js` |
| `js/stage/tap.js` | Thêm một dòng `import './ep05a.js'` |
| `js/stage/ep03.js` | Thêm một dòng `export` cuối tệp để tập 5 dùng lại mấy hàm dáng người |
| `models/fisher.json` | Đổi màu da bác Lê Thận từ `#eeb183` sang `#ffc79c`, đúng màu da của mọi nhân vật khác. Phim tập 5 cũ dùng chung tệp này nên cũng đổi theo |

Không sửa tệp dùng chung nào khác, không sửa `js/stage/ep05.js`.

## Cảnh

| Cảnh | Bối cảnh | Nhịp | Giây bắt đầu |
|---|---|---|---|
| 1. Tiếng gọi dưới hồ | `lake` | 0 đến 8 | 0 |
| 2. Chiếc nón đi đâu | `bensong` (mới) | 9 đến 15 | 32,5 |
| 3. Hai tiếng ngân | `nhathan` (nhà cũ, đèn sáng hơn) | 16 đến 20 | 58,5 |
| 4. Dưới một chiếc lá | `gocda` (gốc đa cũ, trăng sáng hơn) | 21 đến 27 | 79,2 |
| 5. Chú cũng hứa | `dong` (mới), lúa đổi từ xanh sang vàng theo `mua` | 28 đến 37 | 103,9 |
| 6. Trả gươm ở đâu | `thuyen` (thuyền rồng cũ) | 38 đến 57 | 140,2 |
| 7. Lần này được giữ | `swordlake` | 58 đến 71 | 206,9 |

Khung hình lặp lại ba lần: `TAY` (hai bàn tay từ từ mở ra, nhịp 12, 55, 63).

Ở cảnh 6, Lê Lợi mặc áo vua nên vai trong `cast` tên là `vua`. Nhịp có lời của `leloi` tự ghi thêm `noi='vua'` để miệng cử động đúng người.

## Bảng tiếng động

Giây tính từ đầu nhịp. Mốc của nhịp nằm trong cột thứ hai (giây trong phim, lúc chưa có giọng).

| Nhịp | Trong phim | Giây trong nhịp | Tiếng | To nhỏ |
|---|---|---|---|---|
| 0 | 0,0 | 0 tới 3,3 | Chân Quy chạy trên cỏ, dừng lại; sóng hồ | vừa, nền nhỏ |
| 1 | 3,5 | 0 tới 1,3; 1,7 tới hết | Chân trên cỏ thưa dần; tiếng ù trầm dưới nước gần dần | nhỏ, lên vừa |
| 3 | 10,0 | 0,25; 0,55 tới 1,8 | Bong bóng vỡ lụp bụp; nước đổ ào hai bên mai rồi lắng | to, rồi nhỏ |
| 8 | 28,4 | 0,45; 2,02; cuối nhịp | Hai tiếng ngân tách xa nhau; một tiếng thình êm; lưới xòe phạch | vừa, thình to |
| 9 | 32,5 | cả nhịp | Dây lưới sàn sạt, cá quẫy trong giỏ, nan nón sột soạt | nhỏ, nền |
| 12 | 41,5 | 0,4; 2,55; cuối nhịp | Chân Quy dừng; nan nón kêu khẽ; dây lưới căng đánh phựt | nhỏ, phựt to |
| 13 | 46,0 | 0,35 và 1,0 | Nước bắn hai đợt khi kéo lưới | vừa |
| 15 | 55,0 | 0,88; 1,45 tới hết | Một tiếng cộp dưới đáy giỏ; tiếng ngân mỏng kéo dài | vừa, rồi nhỏ |
| 19 | 71,7 | 0 tới 1,5; 2,0 và 3,0 | Lưới tre cọ nhẹ trên sắt; hai tiếng ngân trong | nhỏ |
| 20 | 75,7 | 0,3; 1,0 tới hết | Một tiếng ngân từ xa; gió lùa qua lá đa | nhỏ |
| 21 | 79,2 | cả nhịp; 3,2 | Chân diễu đều nhỏ dần; lá khô sột soạt sát máy quay | nhỏ dần, rồi vừa |
| 24 | 89,7 | 0 tới 2,0; 2,5 | Lá sột soạt, chân giặc mất hẳn; một tiếng ngân rơi từ trên cao | nhỏ, ngân vừa |
| 27 | 99,9 | 0,95; 2,05; 2,6 tới hết | Cành đa bật lên; ngọc chạm khóa đánh cạch; bước chân trên cỏ | vừa |
| 31 | 112,6 | 0,35 tới 2,2; 2,28; 2,65 tới hết | Hai tiếng ngân hòa làm một; tiếng khớp chắc nịch; gió ào qua đồng | to |
| 32 | 117,6 | 0,82; 1,7 | Vỏ gươm sượt trên tay áo; Quân hít vào ngắn | nhỏ |
| 35 | 126,6 | 0 tới 1,0; 2,05; 3,0 | Vải áo sột soạt; gió luồn qua lúa; tiếng trống đầu tiên từ xa | nhỏ |
| 37 | 134,7 | 0,8 tới hết | Trống vang rộng, bước chân xa dần, đàn chim bay lên | to rồi xa |
| 39 | 144,9 | 0,2 và 1,1; 0,3 tới 2,9 | Mái chèo khua hai lần rồi dừng; bong bóng vỡ lụp bụp | nhỏ, rồi vừa |
| 40 | 148,9 | 0,05 tới 1,1 | Nước đổ xuống khi cụ Rùa Vàng nhô lên | vừa |
| 42 | 155,5 | 3,0 | Khóa thắt lưng bật khẽ, sóng vỗ mạn thuyền rõ hơn | nhỏ |
| 43 | 159,5 | 0,3; 1,75 tới hết | Bụng Hush réo khe khẽ; tiếng ngáp kéo dài thành tiếng hút hơi | nhỏ, rồi vừa |
| 44 | 162,5 | 0,48 sau khi dứt lời | Hush nuốt ực | to |
| 45 | 165,9 | 0,85 | Một tiếng cộc trên mái gỗ, nhạc hụt một nhịp | vừa |
| 46 | 168,4 | 0,90 | Một tiếng cạch dưới gầm ghế, nhạc chậm thêm một nhịp | vừa |
| 47 | 170,9 | 0,80; 0,95 tới 1,9 | Nan nón kêu rộp; tiếng ngân chao đi rồi tắt | vừa |
| 48 | 173,9 | 0,35 | Mọi tiếng cắt hẳn | không có tiếng |
| 52 | 184,9 | cả nhịp | Lặng trọn ba giây | không có tiếng |
| 53 | 187,9 | 0,12; 0,56 | Chữ bật khỏi miệng Hush; chữ vào đúng chỗ | to |
| 54 | 189,9 | 0,35; 0,90 | Tiếng hồ và gió trở lại; giọt nước rơi tõm | nhỏ, giọt vừa |
| 55 | 193,9 | 0,1; 2,0 tới 3,3; sau đó | Một tiếng trống đồng trầm; tiếng gươm ngân dài; chỉ còn sóng vỗ | to, rồi nhỏ |
| 57 | 202,9 | 0,8 tới hết | Nước rẽ hai bên, mái chèo lùi xa, lá ven hồ | vừa xuống nhỏ |
| 60 | 213,5 | 0,2; 0,70 | Nước róc rách trên mai; một tiếng ngân nhỏ khi vảy rời mai | nhỏ |
| 63 | 224,0 | 0,4; 2,3 tới hết | Hơi thở ấm của cụ; sóng nhỏ tràn lên rồi rút | nhỏ |
| 65 | 231,5 | 1,8 tới hết | Hush thở khò khè, hai nốt nhạc cuối tan dần | rất nhỏ |
| 67 | 239,0 | cả nhịp | Lá cọ nhau, hơi thở của Hush | rất nhỏ |
| 69 | 247,5 | 1,5 tới 3,4; 2,2 tới 5,5 | Tiếng nước sâu và êm; tiếng gươm ngân xa dần rồi im | vừa xuống im |
| 70 | 253,0 | 0,7 tới 1,8; 3,2 | Nước chảy ào khỏi lòng vỏ; tiếng rạn khe khẽ | to, rồi nhỏ |

Các nhịp có lời thoại sẽ đổi độ dài khi có giọng thật. Hiệu ứng trong những nhịp đó bám theo chữ (`chu`) hoặc theo lúc dứt lời (`het`), không bám theo giây.

## Đồ vật, dáng người đã thêm

- Đồ vật: `nonla` (nón đội, đặt, lật ngửa, úp lên bụng), `guomtran`, `guomvo` (gươm trần, gươm trong vỏ, có act cầm, giơ, ôm, đeo, ngậm, trao), `chuoi`, `luoiguom`, `luoibay`, `satrong`, `luoikeo`, `gioca`, `giosang`, `vetsang`, `cuanha`, `bongbong`, `vongho`, `bongleloi`, `bongrua`, `nuakiem`, `nuachuoi`, `latrum`, `canhthap`, `domvang`, `khungre`, `dainang`, `maithap`, `ghedai`, `giot`, `bachu`, `vay`, `maicu` (mai cụ Rùa Vàng, tháo được chiếc vảy), `trunglon`, `anhguom`, `badau`, `suong`, `lorong` và năm chữ `chuPut`, `chuThe`, `chuSword`, `chuNuoc`, `chuThan`.
- Dáng người: 50 dáng ghi ở đầu `js/stage/ep05a.js`. Nhóm hay dùng lại được: `ronren`, `nepcay`, `nghekho`, `nhinquanh`, `cuinhin`, `omhush`, `omnguc`, `xoetay`, `quynang`, `quymo`, `nghieng3`. Nhóm riêng của cụ Rùa Vàng khi nổi trên nước: `boi`, `boichao`, `boicui`, `boilac`, `boidui`, `boinhin`, `boinghieng`.

## Khác kịch bản

- Nhịp 48 đến 53: ba bạn, Hush và hàng chữ giữ màu, cử động được. Vua và cụ Rùa Vàng đứng yên, mất màu cùng mặt hồ, giống cách làm ở tập 1.
- Nhịp 59 và 69: thanh gươm trong miệng cụ Rùa Vàng được phóng to 1,6 lần và có quầng sáng nhẹ, vì đúng cỡ thật thì chìm trong chòm râu trắng, không nhìn ra.
- Nhịp 71: nửa đầu quay thẳng mặt ba bạn để thấy Queenie nói, dứt lời mới cắt sang lòng vỏ trứng có ba cái đầu cùng nghiêng.

Không có câu nào cần đổi lời.

## Đã kiểm

- Chụp và xem đủ 72 nhịp khổ ngang. Nhịp có trò cười chụp 2 đến 4 thời điểm.
- Chụp và xem đủ 72 nhịp khổ dọc. Các nhịp có hàng chữ (44, 48 đến 54), nhịp 0, 55 và 63 có góc máy dọc riêng.
- Xem lại phim tập 5 cũ ở 8 nhịp có bác Lê Thận sau khi đổi màu da: không hỏng gì.
- Quay cả phim, xem mỗi giây một khung. Đã sửa: Lê Lợi bị cắt đầu ở nhịp 8, 27, 28; nón che Queenie ở nhịp 12; Hush che miệng Quy ở nhịp 50.
- Dò khung nháy ngay sau từng nhát cắt. Đồ cầm trên tay hay đội trên đầu phải khai **sau** nhân vật trong `vai`, không thì chậm một khung khi nhân vật đổi chỗ. Hàm `canh()` trong `ep05a.py` tự xếp `nonla`, `chuoi`, `guomvo` xuống cuối.
- Chưa nghe với giọng thật. Cần xem lại chỗ chữ sáng theo lời ở nhịp 44 và 54 sau khi thu.
