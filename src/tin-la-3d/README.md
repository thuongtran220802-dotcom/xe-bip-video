# Chuyện lạ thế giới 3D khối vuông (TikTok @tranthuong4565)

Video dọc 1080x1920, 30 hình/giây, khoảng 60-65 giây. three.js vẽ trong Chrome không giao diện, từng khung hình được chụp thành JPEG rồi ghép bằng ffmpeg.

## BẮT BUỘC GIỮ NGUYÊN (người dùng yêu cầu ngày 24/12/2026)
- **Nhân vật Rồng Nhí**: dùng đúng hàm `host` trong `mau/kit.js`, không sửa hình dáng, màu, mũ rồng, khuôn mặt, tỷ lệ. Ảnh chuẩn: `nhan-vat-chuan.jpg`; so lại với ảnh này khi xem ảnh thử. Rồng Nhí phải có mặt ở đầu và cuối mỗi video. Chỉ được đổi cảnh, đồ vật và nhân vật phụ.
- **Giọng đọc**: Piper `vi_VN-vais1000-medium`, cao độ 1, `noise_scale=.45`, `noise_w_scale=.5`. Không đổi sang giọng khác.
- **Tốc độ**: `length_scale` .92 cho mọi câu (chỉ .95 cho vài câu nhấn, như tập Noel); khoảng nghỉ giữa các câu .15-.55 giây như tập Noel. Lời dài quá thì cắt chữ, không đổi tốc độ.
- Nếu giọng này không tải được thì dừng và báo người dùng, không thay giọng khác rồi đăng.

## BẮT BUỘC: chuyển cảnh sinh động (người dùng yêu cầu ngày 24/12/2026)
- Dùng `mau/trans.js`: khai báo `TR=[[mốc, kiểu, hướng, màu]]` trong `sets.js`, gọi `warp(x,T,TR)` sau khi vẽ hình 3D và `cover(x,T,TR)` sau chữ lớn, trước phụ đề. Kiểu: `whip`, `drop`, `zoom`, `spin`, `shake`, `blocks`, `ink`, `iris`, `bars`.
- Cứ 1-3 giây đổi cảnh hoặc đổi góc máy (toàn, cận, góc thấp, đi ngang), mỗi video ít nhất 3 bối cảnh khác màu. Hai lần chuyển liền nhau không dùng cùng kiểu, mỗi video ít nhất 5 kiểu. Mỗi lần chuyển có tiếng vút.
- Màn phủ kín không quá 0,2 giây; không lóe sáng liên tiếp. Không đặt chuyển cảnh trúng khung ảnh bìa.
- Mẫu đầy đủ, mới nhất: `tap/2026-12-24-bach-tuoc/`. Ưu tiên bắt đầu từ tập này (chép kèm `mau/*`).

## BẮT BUỘC: đoạn kết cảm ơn (người dùng yêu cầu ngày 24/12/2026)
- Mọi video kết bằng cảnh `outroScene` và chữ `outroText` trong `mau/outro.js`, kèm hai dòng đọc `z1` "Cảm ơn mọi người đã xem!" và `z2` "Cho kênh xin một đăng ký, một lượt thích, và chia sẻ nha!". Ba nút hiện đúng lúc đọc tới. Có thể cho nhân vật chính của tập đứng cạnh Rồng Nhí (tham số `guest`).
- Đoạn kết dài khoảng 5 giây, tính trong tổng thời lượng video.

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
