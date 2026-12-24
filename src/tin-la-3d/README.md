# Chuyện lạ thế giới 3D khối vuông (TikTok @tranthuong4565)

Video dọc 1080x1920, 30 hình/giây, khoảng 60-65 giây. three.js vẽ trong Chrome không giao diện, từng khung hình được chụp thành JPEG rồi ghép bằng ffmpeg.

## Thư mục
- `mau/`: phần dùng chung. `kit.js` (khối, ánh sáng, nhân vật `person`, dẫn chuyện Rồng Nhí `host`, trái đất...), `actors.js` (hiệu ứng nổ, mảnh vỡ, võ đài, người đá), `render.py`, `shot.py`, `sheet.py`, `asr.py`, font.
- `vi-du-noel/`: tập mẫu người dùng ưng nhất. Đọc kỹ `tts.py`, `sets.js`, `main.js`, `audio.py`.
- `vi-du-danh-nhau/`, `vi-du-3-tin/`: tham khảo cách làm cảnh hành động và bản tin (`vi-du-3-tin` có `kit.js` riêng).

## Làm một tập
1. `bash setup.sh` (một lần), tạo thư mục tập, chép `mau/*` và bốn file của `vi-du-noel/` vào.
2. `tts.py`: viết lại danh sách `L`. Mỗi dòng: mã, lời đọc (số và tên nước ngoài viết theo cách đọc), khoảng nghỉ trước, tốc độ .92, cao độ, chữ phụ đề `từ|trọng số`, vị trí ngắt dòng. Chạy `python3 tts.py`: ra `voice.npy`, `kid.npy`, `t.json` và `data.js` (mốc thời gian `S`, `END`). Dòng `k1` là giọng trẻ em, ghi vào `kid.npy`; không cần thì bỏ, và bỏ chỗ dùng `K['k1']`/`K.k1` trong ba file kia.
3. `sets.js`: `SH` là mốc đầu mỗi cảnh, `BUILD` là danh sách hàm dựng cảnh trả về `{s,c,up(u,T,d)}`. `main.js`: `OV` là chữ lớn của từng cảnh (đúng số cảnh), `block/two/slab/bubble` vẽ chữ. Các chỗ gắn cứng với tập Noel phải sửa: mảng độ sáng trong `draw`, `wipe`, `get10`, `get14`, `thermal`.
4. `audio.py`: nhạc nền và tiếng động tự tổng hợp, gắn vào mốc `K` và `SH`; đổi giai điệu theo chủ đề, bỏ chuông Noel.
5. `render.py`: `SEG` chia khung hình theo ranh giới cảnh, khung cuối = END*30.
6. Mở `python3 -m http.server 8125` trong thư mục tập, chụp thử `python3 shot.py 0.5 3 7 ...` (ít nhất hai khung mỗi cảnh), ghép tờ xem `python3 sheet.py c.jpg 6 0.5 3 7 ...`, MỞ XEM và sửa trước khi render: chữ đè nhau, bị cắt, nhân vật che máy quay, cảnh tối.
7. `python3 asr.py` để nghe lại lời đọc bằng máy. `bash go.sh "Ten video"` để render và ghép (khoảng 10-15 phút).

## Kiểu nội dung người dùng đã duyệt
- Giọng Piper vais1000, tốc độ .92, câu ngắn, dồn dập, nhiều cảm thán. Không kéo chậm.
- Móc câu lạ trong 3 giây đầu; ngay sau đó có câu "Tất cả bắt đầu từ...". Mỗi 3-5 giây đổi cảnh. Có một chỗ "Khoan đã!" lật lại chi tiết hay bị kể sai nếu có thật. Kết bằng câu hỏi dễ bình luận.
- Chữ lớn 3D ở phía trên, phụ đề chạy từng từ ở khoảng y=1500, không để gì sát mép phải và đáy vì nút TikTok che.
- Nhân vật tự thiết kế. Không logo, nhân vật, giao diện của Roblox hay thương hiệu khác, không khuôn mặt người thật.
