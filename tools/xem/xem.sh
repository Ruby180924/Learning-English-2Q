#!/bin/bash
# Xem dàn cảnh: sinh lại content/<tập>.json và mốc thời gian (có giọng thì theo giọng, chưa có thì ước) rồi chụp các thời điểm ghép vào một ảnh.
#   tools/xem/xem.sh ep03a ra.jpg 640x360 4 b0-7 b12:.5 b20+1.2 95.5
#   bN hay bN-M: nhịp thứ N (tới M), chụp ở 60% nhịp · bN:tỉ lệ · bN+giây · hoặc giây của cả phim. Khổ dọc: 390x560. Chạy song song tối đa 3 đến 4 lệnh.
#   LOI=<thư mục lời thu sẵn> nếu đã có giọng · MOC=<thư mục để tệp mốc>, mặc định /tmp/moc
set -e; cd "$(dirname "$0")/../.."; EP=$1; shift; M=${MOC:-/tmp/moc}/$EP; python3 tools/content/$EP.py > /dev/null; CHIMOC=1 RA=$M python3 tools/voice/tron.py $EP phim a; node tools/xem/chup.cjs "$PWD/content/$EP.json" "$M/a.json" "$@"
