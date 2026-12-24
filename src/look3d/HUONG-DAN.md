# Nâng cấp hình ảnh 3D (look3d.py)

Áp dụng cho bộ code video (art.py, common.py…), chép look3d.py vào cùng thư mục rồi:

1. Thêm vào CUỐI art.py:
```python
import sys as _sys, look3d as _l3
_l3.install(_sys.modules[__name__])
```
2. Trong common.py, hàm install(): thay dòng `    R.render_frame = rf` bằng
```python
    import look3d
    R.render_frame = lambda si, t, cache: look3d.grade(rf(si, t, cache))
```
Hiệu ứng: nhân vật, cây, nhà, mây, bánh xe thành khối nổi có ánh sáng và điểm bóng loáng;
bóng đổ mềm dưới xe; núi xa mờ sương (chiều sâu); quầng nắng; mặt đường đổ dốc sáng tối;
chữ tiêu đề nổi khối 3D; chỉnh màu ấm + viền tối (vignette). Cần numpy, scipy.

Bộ mẫu đã áp dụng sẵn: src/mau-3d (bản sao src/tap33-tap34 có look3d; chỉ cần viết epA.py/epB.py mới).

## Kịch tính (drama.py, đã có trong src/mau-3d)
Mỗi đoạn gặp bạn có 5 nhịp: SỰ CỐ (0–3 giây: viền đỏ nhấp nháy, rung màn hình, chữ cảnh báo f['alarm'], nhạc căng thẳng)
→ CỨU TINH lao tới (6 giây: phóng to, vệt tốc độ, chữ f['hero'], còi) → HÀNH ĐỘNG (camera tiến dần)
→ HOAN HÔ (31 giây: pháo giấy, rung, tiếng reo) → ĐẾM NGƯỢC có trống dồn và nhịp tim.
Khi viết bạn mới, đặt l0/l1 là lời Bíp gặp sự cố (vd 'Ôi không! Có khói bốc lên kìa!', 'Cháy rồi! Ai giúp với?!'),
alarm (vd 'CHÁY RỒI!'), hero (vd 'XE CỨU HỎA ĐẾN!'), fl là lời sau khi giải quyết xong + bài học an toàn.

## Video ngắn ~1 phút 30 (short.py) — ĐỊNH DẠNG MẶC ĐỊNH TỪ 25/12
Đặt `short=True` trong CFG của epA/epB. Video = mở đầu 9 giây + 2 tình huống x 34 giây + tạm biệt 16 giây = 93 giây,
cộng ảnh bìa 1,5 giây ở cuối = 94,5 giây (thumbnailOffset = 93750 ms).
FRIENDS: 2 bạn chính đứng ĐẦU danh sách (tình huống 1 và 2), các bạn sau chỉ dùng làm đáp án nhiễu trong câu đố (cần ít nhất 2 bạn nữa).
Lời thoại mỗi tình huống: l0 (Bíp kêu cứu, ≤ 2,7 giây), hero/hero_v (cứu tinh đến), act (người dẫn, ≤ 5,5 giây),
fl (lời dặn, ≤ 6 giây), bye, câu đố quiz_voice. Không còn ôn bài và bảng đếm 9 bạn.

## Khán giả 3–60 tuổi (từ 25/12)
Video cho MỌI LỨA TUỔI, không chỉ trẻ nhỏ. CFG['hook'] là chữ to 0–4 giây đầu (vd 'CÓ BIẾN RỒI!', 'XEM ĐẾN CUỐI NHÉ!'),
teaser là câu hỏi gây tò mò (vd 'TẬP 35: AI SẼ ĐẾN CỨU BÍP?'). Không mở đầu bằng 'BÉ ƠI!'.
Lời thoại vui kiểu gia đình: chơi chữ, tình huống hài, một "sự thật thú vị" người lớn cũng bất ngờ; câu đố mọi người cùng đoán.

## Khung dọc 9:16 kiểu video luật giao thông (vert.py) — MẶC ĐỊNH TỪ 25/12
build.sh tự chạy vert.sh: final.mp4 (ngang) -> final_doc.mp4 1080x1920 -> final720.mp4 720x1280 (bản ĐĂNG) + cover_doc.png (ảnh bìa dọc).
Bố cục: nhãn tên loạt góc trên trái (CFG['vhead'], mặc định "<COVER[0]> • <COVER[2]>"), câu hỏi CFG['vq'] dưới nhãn,
cảnh hoạt hình ở giữa (cắt 1300px của cảnh ngang, tâm lệch CFG['vcx'], mặc định -40), phụ đề chữ to chạy theo từng chữ ở y≈1330
(chữ đang đọc tô màu người nói, lấy từ lines.json do voice.py ghi), nền mờ. 1,5 giây cuối là ảnh bìa dọc.
Đặt nhân vật và chữ quan trọng trong khoảng x 270–1570 của cảnh ngang để không bị cắt.
