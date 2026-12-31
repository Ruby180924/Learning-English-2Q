"""Soạn đề bài kịch bản phim mức Beginner cho một tập, để gửi ChatGPT viết (skill gpt-soat-chu, lệnh hoi).
  python3 tools/kich_ban.py ep03 > de-bai.md            vòng 1
  python3 tools/kich_ban.py ep03 ban-1.json sua.md > de-bai-2.md    vòng 2: bản cũ + những chỗ phải sửa
  python3 tools/kich_ban.py soat docs/kich-ban/ep03-beginner.json    đếm câu, từ, nhịp im, thời lượng"""
import json, re, sys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); J = lambda p: json.load(open(f'{R}/{p}'))
T = dict(
 ep02=dict(np='be + động từ -ing (am / is / are + V-ing)', mo='Nối ngay từ cuối tập 1: ba bạn ở làng Gióng, mưa đổ sầm sập, Queenie vừa hỏi "Who can stop it?". Tập 2 mở trong chính cơn mưa đó.', ket='Trên đê, ba bạn được mời bánh chưng. Quân hỏi ai làm chiếc bánh đầu tiên, Hush nuốt gọn chiếc bánh trên tay Quân. Quy mời đi gặp một hoàng tử nghèo.', cam='Vua Hùng (king), Mị Nương (minuong) tự quyết đời mình, không phải phần thưởng. Thủy Tinh (thuytinh) nóng tính chứ không ác.', soi='Mị Nương muốn được lắng nghe. Cuối phim cả làng cùng nghe theo nàng.'),
 ep03=dict(np="have / has, don't have, Do you have…?", mo='Trên con đê bờ sông. Hush nhả nguyên chiếc bánh nó nuốt ở cuối tập 2 ("Cake? No! Words!"). Quy đưa hai bạn tới gặp hoàng tử nghèo Lang Liêu.', ket='Ba bạn ra bến sông. Một quả xanh tròn to trôi ngược dòng về phía bờ, chưa ai biết là quả gì.', cam='Lang Liêu (lang), vua Hùng (king), hai hoàng tử giàu (prince1 khoe khoang vui, prince2 hay trêu) không ác, cụ già trong mơ (elder).', soi='Lang Liêu nghĩ mình không có gì. Cuối phim cậu nhận ra mình có gạo, có bạn, có cha.'),
 ep04=dict(np="there is / there are, There isn't, Is there…?", mo='Quả xanh tròn dạt vào bờ, trên vỏ có khắc mặt cười. Ba bạn bổ ra ăn, Hush lẻn tới. Quy đưa đi tìm người đã khắc quả dưa.', ket='An Tiêm trao hạt dưa. Quy bỗng nghe tiếng ai gọi tên mình từ một cái hồ.', cam='An Tiêm (antiem) tự tin, vui tính. Vợ An Tiêm (mother). Vua (king) nóng giận rồi hối hận. Truyền thuyết có hai con nhỏ nhưng app chưa có nhân vật này.', soi='Cha con nhà vua giận nhau. Những quả dưa trôi về mang lời nhắn của người con, cuối phim hai cha con gặp lại.'),
 ep05=dict(np="Where is…? It's in / on / under…", mo='Bờ hồ, Quy lần theo tiếng gọi tên mình. Người gọi là Rùa Vàng (kimquy), cụ của Quy.', ket='Gươm chìm xuống hồ. Một mảnh vỏ trứng khổng lồ, bên trong màu xanh, nổi lên giữa hồ. Queenie hỏi trứng của ai.', cam='Lê Lợi (leloi), bác đánh cá Lê Thận (fisher), Rùa Vàng (kimquy), lính giặc (foe). Gọi giặc là the invaders, không tả trận đánh.', soi='Của mượn thì trả. Quy giấu một bí mật về Hush, Rùa Vàng hỏi nhỏ "Do they know?" và Quy lảng đi.'))
def soat(p):
    K = json.load(open(p)); N = [b for c in K['canh'] for b in c['nhip']]; L = [b for b in N if b.get('en')]; im = [b for b in N if not b.get('en')]; tu = lambda s: len(re.findall(r"[A-Za-z']+", s))
    print(p, len(K['canh']), 'cảnh ·', len(N), 'nhịp ·', len(L), 'câu ·', len(im), 'nhịp im ·', round(sum(b['giay'] for b in N)), 'giây ·', sum(tu(b['en']) for b in L), 'từ · người kể', sum(b['ai'] == 'nar' for b in L), '· câu dài quá 9 từ:', [b['en'] for b in L if tu(b['en']) > 9])
def cu(ep):
    E = J(f'content/{ep}.json'); i = 0; o = []
    for s in E['scenes']:
        o.append(f"[{s['set']}]")
        for b in s['beats']: o.append(f"{b['w']}: {b['a'][0]} / {b['a'][1]}")
    return '\n'.join(o)
def giu(ep):
    E = J(f'content/{ep}.json'); B = [b for s in E['scenes'] for b in s['beats']]; L = J(f'content/{ep}.lesson.json')['a']; U = set()
    def d(o):
        if isinstance(o, dict): isinstance(o.get('b'), int) and U.add(o['b']); [d(v) for v in o.values()]
        elif isinstance(o, list): [d(v) for v in o]
    d(L); return [B[i]['a'][0] for i in sorted(U)], [w['w'] for w in L['words']]
def khung(ep):
    s = open(f'{R}/docs/KHUNG-CHUONG-TRINH.md').read(); k = int(ep[2:]); return re.search(rf'### Tập {k}\. .*?(?=\n\|  \|)', s, re.S).group(0)
def de(ep):
    t = T[ep]; E = J(f'content/{ep}.json'); G, W = giu(ep); co = sorted({k for s in E['scenes'] for k in s['cast']}); M = J('docs/kich-ban/ep01-beginner.json')
    mau = json.dumps(dict(y_tuong=M['y_tuong'], canh=[{**M['canh'][k]} for k in (0, 1, 4)]), ensure_ascii=False)
    return f"""# Viết kịch bản phim hoạt hình 3D ngắn "{E['title'][0]}" ({E['title'][1]}), mức Beginner

Bạn là biên kịch phim hoạt hình. Phim nằm trong app học tiếng Anh cho người Việt mới bắt đầu (A1), xem trên điện thoại, có phụ đề Anh và Việt. Bạn đã viết tập 1 (Thánh Gióng), người đặt hàng rất ưng và đã duyệt. Tập này phải cùng tay nghề, cùng nhịp kể, cùng tính cách nhân vật với tập 1. Trích tập 1 để bám giọng nằm cuối đề bài.

## Vì sao viết lại
Người đặt hàng chê bản cũ: "mạch phim bị nhanh, bị cụt, không chuyển mượt mà. Cảm giác xem phim nhưng thuần túy là cần đưa ra các câu". Bản cũ câu nối câu cách đều nhau, hình chỉ minh họa cho lời.

## Yêu cầu
- Đây là PHIM. Hình, cử chỉ, tiếng động, nhạc, khoảng lặng kể chuyện, lời chỉ nói điều hình không nói được.
- Dài 220 đến 255 giây, 60 đến 72 nhịp, trong đó 24 đến 32 nhịp KHÔNG LỜI (mỗi nhịp 2 đến 7 giây) đặt đúng chỗ chờ đợi, bất ngờ, buồn cười, hùng tráng, chia tay.
- 32 đến 38 câu thoại, tổng 190 đến 230 từ tiếng Anh, mỗi câu thoại tối đa 9 từ (được là hai, ba câu rất ngắn liền nhau). Người kể (nar) tối đa 3 câu, không tả điều đang thấy trên hình.
- Nhân vật nói với nhau: câu sau đáp câu trước, có người ngắt lời, có người im lặng thay câu trả lời. Có đúng 3 chỗ buồn cười bằng hình.
- Cảnh nối cảnh bằng một tiếng động, một vật hoặc một động tác của cảnh trước kéo sang cảnh sau. Không cắt cụt.
- Một sợi chỉ cảm xúc xuyên phim: {t['soi']}
- Một hình ảnh chủ đạo lặp lại ba lần với nghĩa lớn dần (như bàn tay mẹ và chiếc lá ở tập 1).
- Điểm ngữ pháp duy nhất: **{t['np']}**. Có ở ít nhất 10 câu, trải đều các cảnh, dùng tự nhiên. Nó phải là xương sống của truyện.
- Lúc gay cấn nhất: Hush nuốt đúng điểm ngữ pháp đó. Trên hình hiện câu bị khuyết, cảnh mất màu, mọi thứ đứng im, tiếng tắt. Ba bạn phát hiện chữ nào mất, chừa 3 giây cho người xem tự nghĩ rồi cùng hô to. Màu trở lại, nhân vật nói trọn câu, làm được việc lớn.
- Ba bạn Quân, Queenie, rùa Quy có mặt và có việc làm ở mọi cảnh. Quân làm trước nghĩ sau. Queenie để ý và hay hỏi. Quy cuống quýt, hài, có câu cửa miệng "My shell isn't a ...!".
- Hush là đám mây nhỏ đói chữ, đáng thương và ngốc nghếch, không phải kẻ ác.
- Tiếng Anh tự nhiên như người thật nói, từ rất dễ, có rút gọn (it's, don't). Chỉ dùng thì hiện tại. Ngữ pháp các tập sau chưa dạy thì tránh.
- Nhân vật là búp bê đất nặn: bàn tay tròn KHÔNG có ngón, không khóc ra nước mắt, không làm động tác tinh. Không bôi đen hay đổi màu da, màu mặt nhân vật. Không để trẻ làm việc nguy hiểm.
- Tiếng Việt là lời dịch tự nhiên, đúng miệng nhân vật, xưng hô nhất quán cả phim. Không gạch ngang dài, không emoji.
- Có đủ 8 từ: {', '.join(W)}.
- Bài học dùng lại các câu sau. Giữ nguyên văn được câu nào thì giữ, câu nào phá mạch phim thì bỏ hoặc sửa và liệt kê ở ghi_chu: {' · '.join(G)}

## Điểm nối với tập trước và tập sau (bắt buộc, vì các tập được dựng song song)
- Mở phim: {t['mo']}
- Kết phim: {t['ket']}

## Khung nội dung của tập
{khung(ep)}

## Nhân vật và điều phải tránh
{t['cam']} Đúng truyền thuyết, không nêu tên nước khi có giặc, không tả chết chóc.

## Có sẵn để dựng
Bối cảnh của tập: {', '.join(dict.fromkeys(s['set'] for s in E['scenes']))}. Dùng chung: museum, village, forge, feast, field, peak, dawn. Chỉ dùng bối cảnh có sẵn.
Nhân vật và đồ vật của tập: {', '.join(co)}. Người kể: nar.
Cử động: đứng, nói, vẫy, đi, chạy, nhảy, reo, chỉ tay, nghĩ, giật mình, sợ, ngồi, ngủ, ăn, đưa, cúi chào, cưỡi ngựa, đánh, diễu bước, ngã, bay, bế, vỗ tay, nâng, ngáp, trôi, thở dốc, bê, quỳ, giậm chân, ợ, chống nạnh, cười, nhún vai, gật, kéo, suỵt, ôm, giơ, với, áp tay vào má.
Nhạc: wonder, village, forge, happy, battle, peak, dawn, storm, court, contest, river.

## Lời của bản cũ, để biết cốt truyện, không bắt buộc giữ
{cu(ep)}

## Trả về
Chỉ trả về MỘT khối JSON hợp lệ, không chữ nào ngoài JSON:
{{"y_tuong":"2 câu tiếng Việt","canh":[{{"so":1,"noi":"tên bối cảnh","ten":"tên cảnh tiếng Việt 2 đến 5 từ","y":"cảnh này làm truyện đổi thế nào, 1 câu","noi_sang":"cầu nối sang cảnh sau, 1 câu","nhac":"nhạc và cách nhạc thay đổi","nhip":[{{"loai":"hinh","giay":4,"hinh":"điều người xem thấy, 1 đến 2 câu ngắn","tieng":"tiếng động nghe được"}},{{"loai":"loi","ai":"quan","en":"...","vi":"...","dien":"chỉ đạo giọng bằng tiếng Anh, ngắn, tả đang làm gì và giọng đổi ra sao","hinh":"hình trong lúc nói, 1 câu ngắn","giay":2.5}}]}}],"cho_cuoi":["3 chỗ buồn cười"],"ghi_chu":["điều người dựng cần biết, tối đa 5"]}}
"giay" của câu thoại đã tính cả khoảng nghỉ trước khi người khác đáp. "ai" dùng đúng mã nhân vật ở trên.

## Trích tập 1 đã duyệt, để bám giọng và cách viết
{mau}
"""
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'soat': [soat(p) for p in a[1:]]
    else: print(de(a[0]) + (f"\n# VÒNG 2: sửa bản của chính bạn\nGiữ những chỗ đang hay, sửa đúng các chỗ sau, trả về TOÀN BỘ kịch bản theo cùng mẫu JSON.\n\n{open(a[2]).read()}\n\n## Bản vòng 1\n{open(a[1]).read()}" if len(a) > 2 else ''))
