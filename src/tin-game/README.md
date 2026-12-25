# TIN NÓNG ROBLOX (YouTube ngang 1920x1080, khoảng 4 phút, cho NGƯỜI LỚN)

Nhân vật cố định: **Tèo** (`teo`, ông chú hài hước), **Nụ** (`nu`, dẫn tin), **Bấm** (`bam`, tay cầm chơi game màu tím biết nói), cư dân thạch `jelly`.
Tập đã làm: xem `EPISODES.md`. `sc_giam.py` là mẫu chuẩn về nhịp và độ sinh động.

## Làm một tập mới, mã `<ep>` (chữ thường, không dấu)
1. Chép thư mục này ra chỗ làm việc ngoài repo, `bash setup.sh` một lần (tải giọng đọc và máy nghe, vài phút).
2. `script.py`: thêm `EP['<ep>']=[(ai, lời đọc, cảnh, nghỉ sau giây), ...]`, khoảng 46-50 câu ngắn cho 3 phút 50 đến 4 phút 10. Mỗi câu một tag cảnh KHÁC NHAU. Số viết bằng chữ, rồi thêm cặp (chữ đọc, chữ hiện) vào `SHOW` để phụ đề hiện số. `Roblox`, `Robux`, `robot`, `AI` cứ viết bình thường: `tts.py` tự đổi cách đọc (bảng `SAY`). Tên riêng nước ngoài: viết phiên âm trong lời, thêm vào `SHOW` để hiện đúng tên.
3. `sc_<ep>.py`: `from rb16 import *`, khai báo `HEAD`, `SRC={cảnh:'nguồn'}` (hiện dòng Nguồn ở góc), `SHAKE={cảnh: giây rung}`, `SOFT=()`, `COVER=(dòng1,dòng2,dòng3)`, `draw(g,n,t,d,T,o)`, `sfx(s)`. Hàm vẽ sẵn trong `rb16.py`: bgl sun big pill jelly pad island world room scr studio crowd door mystery arrow phone lock coin paper teo; trong `lib.py`: person head limb star bubble box ell ln blob poly tx... Mỗi cảnh phải có chuyển động đúng nội dung.
4. `python3 tts.py <ep>`: in câu máy nghe khác lời viết và tổng độ dài (DUR 230-250 giây). Câu sai số hoặc tên quan trọng thì đổi cách viết. Lời đã thu được lưu trong `w/`, chạy lại rất nhanh.
5. `python3 main.py <ep> sheet .7` rồi MỞ XEM `w/<ep>_0.jpg`...; `python3 main.py <ep> fr hook:.6` xem khung to. Phụ đề ở y 920-1010, nhãn đỏ ở góc trên trái (x<340, y<95): đừng để chữ ở đó.
6. `python3 cover.py <ep>` -> `w/<ep>_cover.png`, mở xem.
7. `bash go.sh <ep> /duong/dan/ra.mp4` chạy nền bằng nohup (khoảng 6-10 phút), chờ dòng `DONE`.

## Phần giới thiệu đầu video (người dùng nhắc 24/12/2026)
Đọc NHANH và MƯỢT hơn phần thân: 4 câu đầu gói trong khoảng 12 giây. `tts.py` tự lo bằng `INTRO`, `FAST` và chọn bản thu ít ngắt nhất. Khi viết: mỗi câu mở đầu là một hơi, không quá một dấu phẩy, không mở bằng từ cảm thán rồi ngắt ("Nóng!", "Ơ,", "Khoan đã!"), khoảng nghỉ sau câu 0,1 giây. Trong 4 cảnh đầu, hình phải hiện xong trước 1,7 giây.

## Quy tắc
- Tin phải mới, có nguồn, mỗi con số khớp ít nhất 2 nguồn hoặc nguồn chính thức. Cáo buộc thì nói là cáo buộc, ghi cả phản hồi của công ty.
- Không vẽ logo, nhân vật, giao diện của Roblox hay game khác.

## Shorts dọc 1080x1920 (từ 25/12/2026)
Mỗi tin làm thêm 1 Short 45-60 giây, ghép từ câu của tập dài (giọng đã có trong bộ nhớ đệm w/c_*.npz) + câu mời xem video dài.
1. Trong script.py thêm `EP['<mã>_s']=_pick('<mã>',[các tag cần giữ, đúng thứ tự])+[_cs]` (3 câu đầu phải là 3 câu đầu của tập dài để dùng lại giọng đọc nhanh; nếu đổi thì sửa INTRO trong tts_s.py).
2. Tạo `sc_<mã>_s.py`: `from sc_<mã> import *`, HOOKV=(dòng lớn, dòng nhỏ), SRCV='Nguồn: ...', WHO, `draw=make(SC,WHO);sfx=sfx_make(SC)`.
3. `python3 tts_s.py <mã>_s` → `python3 main_v.py <mã>_s sheet .5` (xem w/<mã>_s_0.jpg) → `bash go_v.sh <mã>_s out.mp4`.
4. Đặt lịch youtubeData.type "short", không gắn ảnh bìa (Shorts không nhận ảnh bìa qua Metricool).
Khung dọc: cảnh ngang thu vào dải giữa (không cắt), tiêu đề lớn phía trên, phụ đề to phía dưới, nút "xem đủ ở video dài" và nguồn ở y~1470-1560 (tránh vùng giao diện Shorts ở đáy).
