# Video luật giao thông vui (TikTok dọc 1080x1920)

Tập đã làm: 01 `den` (vượt đèn đỏ), 02 `bia` (nồng độ cồn). Danh sách đầy đủ ở `EPISODES.md`.

## Làm một tập mới, mã `<ep>` (chữ thường không dấu)
1. `bash setup.sh` một lần.
2. `script.py`: thêm `EP['<ep>']=[(ai, lời đọc, cảnh, nghỉ sau giây), ...]`. Khoảng 28-32 câu ngắn cho ~1 phút 50 đến 2 phút sau khi tăng tốc. Mỗi câu một tag cảnh KHÁC NHAU. Tiền: viết "củ" thay cho "triệu đồng" (ví dụ "bốn đến sáu củ"). Số viết bằng chữ.
3. `sc_<ep>.py`: `from lib import *`, `from sc_den import title,dash,smoke,tag,ride,cross,licence,stopline`, rồi khai báo
   - `HEAD='TÊN LOẠT'` (góc trên), `FINE_TAGS=(...)` cảnh hiện dòng "Mức phạt cập nhật", `SOFT=(...)` cảnh nhạc dịu, tùy chọn `VOICES={'ma':(speaker 0-9,1.1,cao độ)}`
   - `def draw(g,n,t,d,T,o)`: n = tag cảnh, t = giây trong cảnh, d = độ dài cảnh, T = giây toàn phim, o(ai) = độ mở miệng 0..1
   - `def sfx(s)`: tiếng động, ví dụ `s.A('hook',.5,s.pop(),.3)`; có pop ding whoosh boing shutter thud buzz beep horn motor coin up down sw
   Hàm vẽ trong `lib.py`: person, head, bike, rider, lamp (Cô Đèn), Street, house, tree, rays, heart, bill, bubble, box, ell, ln, blob, poly, tx, eye, mouth, limb, hand. Xem `sc_den.py`, `sc_bia.py` làm mẫu.
   Nhân vật: Tèo (`teo`), Cô Đèn (`co`), Nụ (`nu`), xe biết nói (`xe`).
4. `python3 tts.py <ep>` (nhớ giọng từng câu trong `w/c_*.wav`, sửa câu nào chỉ thu lại câu đó; in ra câu máy nghe khác lời viết; câu nào sai rõ thì sửa lời).
5. `python3 main.py <ep> sheet .5` và `.85` -> ảnh `w/<ep>_0.jpg`, `_1.jpg`...; `python3 fr.py <ep> hook:.6 canh:.9` xem khung to. Sửa chữ bị che, tay che mắt, chữ tràn. Phụ đề ở y khoảng 1460-1560, đừng để chữ quan trọng dưới 1400.
6. `bash go.sh <ep> "/mnt/user-data/outputs/luat-NN-ten.mp4"` (khoảng 5-9 phút; chạy nền với setsid nohup rồi chờ dòng DONE).

## Giọng đọc phải mượt (người dùng nhắc kỹ)
- Không dùng atempo/rubberband để tua nhanh hay đổi cao độ: làm nhòe phụ âm. `tts.py` đã tạo giọng nhanh ngay từ đầu.
- Viết câu ngắn, tự nhiên, dấu phẩy đúng chỗ ngắt hơi. Câu nào `tts.py` in ra mà máy nghe sai từ quan trọng (số, mức phạt, tên lỗi) thì đổi cách viết rồi chạy lại.
- Chỉ muốn thu lại giọng, giữ nguyên hình: `python3 revoice.py <ep>`, `python3 snd.py <ep>`, rồi ghép tiếng với `-c:v copy`.
- Trước khi đăng, cho máy nghe lại vài đoạn của file mp4 cuối cùng để chắc lời vẫn rõ khi có nhạc và tiếng động.
- Giọng nam `6` (cao độ 1 đến 2) đọc rõ "trừ", "củ", "phạt" hơn giọng `5`; tránh các từ "né", "bóng bay", "giải chạy" vì máy hay đọc sai.

## Đăng lên Buffer
- `uploads.buffer.com` bị chặn mạng và `upload_client_file` không chạy trong phiên đám mây (25/12/2026): đẩy mp4 lên `videos/` rồi `upload_asset` bằng link raw.githubusercontent.com theo mã commit.
- `bubble()` trong lib.py không tự `g.pop()`: vẽ nội dung bên trong theo tọa độ của bong bóng rồi tự gọi `g.pop()`, nếu quên thì khung hình trôi dần.
