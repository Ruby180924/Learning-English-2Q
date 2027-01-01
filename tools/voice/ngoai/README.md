# Dàn giọng thu ngoài

Điều kiện dùng tiếng ElevenLabs trong app: `docs/PHIM-MOI.md` mục "Giọng và tiếng" (app chỉ dành cho người từ 18 tuổi trở lên). Phiên chính thu, các phiên dựng hình không thu. Chỉ dùng giọng người lớn để tạo giọng.

Mỗi vai một giọng, giữ nguyên qua mọi tập:

| Vai | Giọng | Mã |
|---|---|---|
| quan | Valf | `loY1uopAz31XyhAEhNSa` |
| queenie | Candy | `Nggzl2QAXh3OijoXD116` |
| quy | Little Dude II | `fBD19tfE58bkETeiwUoC` |
| giongkid | Teddy Twinkle | `XjGYkUkzth8BPs29fmcV` |
| giong | Jett | `6IwYbsNENZgAB1dtBZDp` |
| mother | Nora | `6ooyygnh6gmgrYeRdEjq` |
| nar | Eddie | `l7kNoIfnJKPg7779LI2t` |
| envoy | Clive | `dnHIANkC4u76O6OE22jT` |
| farmer | Scotty | `7QoDxbTwBuOlgOCahTNI` |
| fisher (Lê Thận) | Scotty | `7QoDxbTwBuOlgOCahTNI` |
| king | Adam | `0GL4zY33HUnVVKnVYKku` |
| sontinh | Whitaker | `uUM6lvMQuLeFAQPcgTOo` |
| thuytinh | Edward | `zYcjlYFOd3taleS0gkk3` |
| minuong | Libby | `Wu9A8zlwvFHoEpuX7MGo` |
| lang | Lucas S | `nZzQDMogjqjlMOFgWkpb` |
| antiem | Lukas | `wSqOdjeNqDrHcoK0zorF` |
| prince1 | Harry | `SOYHLrjzK2X1ezoPC6cr` |
| prince2 | Eric | `cjVigY5qzO86Huf0OWal` |
| elder | Bill | `pqHfZKP75CvOlQylNhV4` |
| kimquy | Jerry B | `MDLAMJ0jxkpYkjXbmG4t` |
| leloi | Roger | `CwhRBWXzGAHq8TQ4Fs17` |
| hush | Nib | `orASQhpwBqekbsFnmI9m` |

Vai mới chọn xong thì ghi thêm vào đây trước khi thu. Xem giá trước: có giọng tính gấp 2,4 lần (Clive, Carter Mountain King, Myrddin, Matthew Schmitz).

- Thu gộp: mọi câu của một vai trong một lần, ngăn bằng `[long pause]`, mỗi câu mở đầu bằng chỉ đạo diễn xuất ngắn từ ô `dien`. Rẻ và giọng đều hơn thu lẻ.
- Viết theo cách đọc: Giong thành "Zóng", Quy thành "Kwee", Phu Dong thành "Foo Dong", Son Tinh "Sun Ting", Thuy Tinh "Twee Ting", Mi Nuong "Mee Noong", Lang Lieu "Lahng Lee-oo", An Tiem "Ahn Tee-em", Le Loi "Lay Loy", Le Than "Lay Tun". Tên mới thử một câu ngắn trước.
- Gọi lại lệnh thu là tính tiền lại. Câu nào hỏng thì thu riêng câu đó.
- Cắt câu: `tools/voice/ngoai.py`. Trộn: `LOI=<thư mục>/cau RA=<nơi để> python3 tools/voice/tron.py ep01a phim a`.
- Lời dẫn chuyện chen vào nhịp vốn không lời: ghi `"dan": 1` ở nhịp đó trong `docs/kich-ban/ep0N-beginner.json`, giây cất tiếng ở bảng `DAN` trong `tools/content/ep0Na.py` (chừa chỗ cho tiếng động chính), bản thu để ở vai `nar2`, `nar3` trong cấu hình giọng. Thêm câu thì số câu phía sau đổi theo, sửa cả cấu hình. Câu ngắn ngăn nhau bằng `[pause]` cũng đủ để cắt (khoảng lặng 0,4 đến 1 giây).
- Nghĩa từ cho năm tập mức Beginner: `docs/kich-ban/nghia-tu-beginner.json`.
