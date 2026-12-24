ROOT=196.0; BPM=112
TOPIC="den-giao-thong-1868"
REP={"1868":"một nghìn tám trăm sáu mươi tám","1865":"một nghìn tám trăm sáu mươi lăm","1869":"một nghìn tám trăm sáu mươi chín","1925":"một nghìn chín trăm hai mươi lăm","1926":"một nghìn chín trăm hai mươi sáu","John Peake Knight":"Giôn Pích Nai","Knight":"Nai","Richard Mayne":"Rích chớt Mên","Westminster":"Út min xtơ","London":"Lân đơn","Bridge Street":"Brít Xtrít","Great George Street":"Grết Giọc Xtrít","Smithsonian":"Xmít xô ni ần","semaphore":"xê ma pho","Semaphore":"Xê ma pho","LED":"e lê đê"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
SUM=("Đèn giao thông đầu tiên đặt ở London, ngày chín tháng mười hai năm 1868","Nó là cột tín hiệu kiểu đường sắt, do một cảnh sát điều khiển","Ban đêm dùng đèn khí đốt đỏ và xanh","Vài tuần sau, đèn bị nổ do rò khí và bị gỡ bỏ","Bài học: đèn xanh không có nghĩa là tuyệt đối an toàn")
LES=("Phát minh nào cũng có thể có lỗi, và lỗi giúp ta cải tiến","Đèn xanh chỉ là tín hiệu, mắt mình vẫn phải quan sát","Giảm tốc khi thấy đèn vàng, đừng ép nhau ở ngã tư")
SCENES=[
S("hook","","navy",[
 L("Chiếc đèn giao thông đầu tiên trên thế giới đã phát nổ. Bạn có tin không?",B("ĐÈN GIAO THÔNG","ĐẦU TIÊN ĐÃ NỔ?"),0.4),
 L("Và nó được đặt ở thủ đô nước Anh, từ thời chưa có ô tô chạy đầy đường.",("light","all","LONDON, 1868"),0.4),
 L("Mình là Bíp. Hôm nay mình kể chuyện chiếc đèn xanh đỏ đầu tiên, một chuyện vừa hay vừa hơi sợ.",B("CHUYỆN ĐÈN XANH ĐỎ","ĐẦU TIÊN"),0.5),
]),
S("before","TRƯỚC KHI CÓ ĐÈN","navy",[
 L("Hãy tưởng tượng thành phố London giữa thế kỷ mười chín. Đường phố đầy xe ngựa, xe chở hàng, và người đi bộ.",B("XE NGỰA","NGƯỜI ĐI BỘ"),0.3),
 L("Không có đèn, không có vạch kẻ. Mỗi ngã tư là một cuộc chen lấn.",("warn","CHEN LẤN Ở NGÃ TƯ"),0.3),
 L("Người đi bộ muốn qua đường thì phải tự canh khoảng trống giữa những chiếc xe.",B("QUA ĐƯỜNG","TỰ CANH KHE HỞ"),0.3),
 L("Ai đó cần một cách ra hiệu chung, để mọi người cùng hiểu một luật.",B("CẦN MỘT","TÍN HIỆU CHUNG"),0.5),
]),
S("knight","AI NGHĨ RA?","sky",[
 L("Người nghĩ ra là ông John Peake Knight, một quản lý đường sắt.",B("ÔNG KNIGHT","QUẢN LÝ ĐƯỜNG SẮT"),0.3),
 L("Theo bài viết của tạp chí Smithsonian, năm 1865 ông đề xuất dùng tín hiệu xê ma pho cho đường phố, giống thứ đã dùng trên đường ray.",("stat","1865","ĐỀ XUẤT TỪ ĐƯỜNG RAY"),0.3),
 L("Thiết kế có hai cánh tay màu đỏ. Hạ xuống nghĩa là xe cứ đi.",("semaphore",False,"CÁNH TAY HẠ: ĐI"),0.3),
 L("Nâng lên nghĩa là xe phải dừng, để người đi bộ qua đường.",("semaphore",True,"CÁNH TAY NÂNG: DỪNG"),0.5),
]),
S("first","NGÀY ĐẦU TIÊN","navy",[
 L("Và ngày chín tháng mười hai năm 1868, London trở thành thành phố đầu tiên có đèn giao thông.",("stat","9/12/1868","LONDON, ANH"),0.3),
 L("Cột tín hiệu đứng giữa đường, giữa phố Bridge Street và phố Great George Street, ngay gần tòa nhà quốc hội.",B("GẦN QUỐC HỘI","GIỮA ĐƯỜNG"),0.3),
 L("Ban ngày dùng cánh tay xê ma pho. Ban đêm dùng đèn khí đốt, màu đỏ và màu xanh.",("light","red","BAN ĐÊM: ĐÈN KHÍ ĐỐT"),0.3),
 L("Điều đặc biệt là chưa có máy móc tự động. Một viên cảnh sát đứng cạnh để điều khiển bằng tay.",B("CẢNH SÁT","ĐIỀU KHIỂN BẰNG TAY"),0.3),
 L("Cảnh sát trưởng Richard Mayne còn cho in mười nghìn tờ rơi để báo cho người dân biết.",B("10.000 TỜ RƠI","BÁO CHO DÂN"),0.5),
]),
S("boom","SỰ CỐ","red",[
 L("Nhưng chuyện không êm đẹp lâu. Theo bài viết, vào tháng giêng sau đó, một ống khí đốt dưới vỉa hè bị rò.",("warn","ỐNG KHÍ ĐỐT BỊ RÒ"),0.3),
 L("Khí tràn vào bên trong cột đèn rỗng, và cột đèn phát nổ.",("light","all","BÙM!"),0.3),
 L("Viên cảnh sát đứng gần đó bị bỏng nặng ở mặt.",B("CẢNH SÁT","BỊ BỎNG NẶNG"),0.3),
 L("Có nguồn nói người ấy đã mất, nhưng chính bài viết cũng nói đây chỉ là một số tường thuật, nên chưa chắc.",("warn","CHƯA CÓ XÁC NHẬN"),0.3),
 L("Sau vụ nổ, chiếc đèn bị gỡ đi và không được dựng lại.",B("BỊ GỠ BỎ","KHÔNG DỰNG LẠI"),0.5),
]),
S("after","SAU ĐÓ","sky",[
 L("Vậy là ý tưởng hay nhưng công nghệ chưa đủ an toàn. Đèn khí đốt và đường phố đông người là một cặp không hợp.",B("Ý TƯỞNG HAY","CÔNG NGHỆ CHƯA TỚI"),0.3),
 L("Phải đợi rất lâu sau. Theo cùng bài viết, tới năm 1925 London mới lại có tín hiệu do cảnh sát điều khiển.",("stat","1925","TÍN HIỆU LẠI XUẤT HIỆN"),0.3),
 L("Và đèn tự động đầu tiên của London xuất hiện năm 1926.",("stat","1926","ĐÈN TỰ ĐỘNG ĐẦU TIÊN"),0.5),
]),
S("why","VÌ SAO ĐỎ VÀ XANH?","green",[
 L("Còn một câu hỏi nhỏ. Vì sao dừng là màu đỏ, và đi là màu xanh?",("light","red","ĐỎ = DỪNG"),0.3),
 L("Ý tưởng này đến từ ngành đường sắt, nơi ông Knight làm việc, vì tín hiệu ở đó cũng là cánh tay và đèn màu.",B("MƯỢN TỪ","ĐƯỜNG SẮT"),0.3),
 L("Bây giờ, cả thế giới cùng hiểu một ngôn ngữ màu. Đỏ là dừng, xanh là đi.",("light","green","XANH = ĐI"),0.3),
 L("Một ngôn ngữ chung như vậy giúp người lạ, ở bất kỳ đâu, cũng hiểu nhau ngay.",B("NGÔN NGỮ CHUNG","AI CŨNG HIỂU"),0.5),
]),
S("tips","MẸO NGÃ TƯ","green",[
 L("Bây giờ là vài mẹo nhỏ khi qua ngã tư.",B("MẸO NHỎ","QUA NGÃ TƯ")),
 L("Một: đèn xanh chỉ là tín hiệu. Hãy nhìn hai bên trước khi đi.",("light","green","NHÌN HAI BÊN"),0.3),
 L("Hai: khi thấy đèn vàng, hãy giảm tốc nếu còn đủ chỗ để dừng an toàn.",("light","yellow","ĐÈN VÀNG: GIẢM TỐC"),0.3),
 L("Ba: đừng phóng vào ngay lúc đèn vừa đổi, vì có thể còn xe đang qua.",("warn","ĐỪNG PHÓNG LÚC ĐÈN ĐỔI"),0.3),
 L("Bốn: người đi bộ nhớ chờ đèn và nhìn xe trước khi bước xuống đường.",B("CHỜ ĐÈN","NHÌN XE"),0.3),
 L("Năm: nếu đèn hỏng hay nhấp nháy, hãy đi chậm và nhường nhau.",("light","blink","ĐÈN HỎNG: ĐI CHẬM"),0.5),
]),
S("idea","VÌ SAO CẦN TÍN HIỆU?","navy",[
 L("Vì sao một cột tín hiệu lại quan trọng đến vậy? Vì nó biến một chuyện cãi nhau thành một luật chung.",B("TÍN HIỆU","= LUẬT CHUNG"),0.3),
 L("Không cần ai quát to, không cần ai nhường ai. Chỉ cần nhìn màu là biết mình làm gì.",B("NHÌN MÀU","LÀ BIẾT LÀM GÌ"),0.3),
 L("Tín hiệu còn giúp người đi bộ. Khi cánh tay nâng lên, xe phải dừng, người đi bộ mới có khoảng trống để qua.",("semaphore",True,"XE DỪNG, NGƯỜI QUA"),0.3),
 L("Đó chính là lý do ông Knight muốn đặt nó gần quốc hội, nơi đông người qua lại.",B("NƠI ĐÔNG NGƯỜI","CẦN TÍN HIỆU"),0.3),
 L("Một thiết bị đơn giản, nhưng nó đã mở đường cho mọi chiếc đèn mà chúng ta thấy hôm nay.",B("MỞ ĐƯỜNG","CHO MỌI CHIẾC ĐÈN"),0.5),
]),
S("walk","NGƯỜI ĐI BỘ","sky",[
 L("Nói tới người đi bộ, có vài thói quen nhỏ mà ai cũng nên nhớ.",B("THÓI QUEN","AN TOÀN")),
 L("Một: đừng vừa đi vừa nhìn điện thoại khi qua đường. Một giây mất tập trung cũng đủ gây chuyện.",("warn","ĐỪNG NHÌN ĐIỆN THOẠI"),0.3),
 L("Hai: dù có đèn xanh cho người đi bộ, vẫn nhìn xem xe rẽ có đang tới không.",("light","green","XANH VẪN PHẢI NHÌN XE"),0.3),
 L("Ba: dắt tay trẻ nhỏ và người lớn tuổi khi qua đường.",B("DẮT TAY","TRẺ NHỎ, NGƯỜI GIÀ"),0.3),
 L("Bốn: qua đường ở nơi có vạch kẻ hoặc có đèn, đừng băng chéo.",B("QUA Ở CHỖ","CÓ VẠCH, CÓ ĐÈN"),0.3),
 L("Bài học nhỏ: an toàn là chuyện của cả hai phía, người lái xe và người đi bộ.",B("AN TOÀN","LÀ CHUYỆN CỦA CẢ HAI"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Chuyện chiếc đèn nổ cho ta ba bài học nhỏ.",B("3 BÀI HỌC","TỪ CHIẾC ĐÈN")),
 L("Một: phát minh nào cũng có thể có lỗi, và lỗi giúp ta cải tiến.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: đèn xanh chỉ là tín hiệu, mắt mình vẫn phải quan sát.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: giảm tốc khi thấy đèn vàng, đừng ép nhau ở ngã tư.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Đèn giao thông đầu tiên thế giới đặt ở thành phố nào?",Q("Đèn giao thông đầu tiên ở đâu?"),1.8),
 L("London, nước Anh, năm 1868.",Q("Đèn giao thông đầu tiên ở đâu?","LONDON, NĂM 1868"),0.5),
 L("Ban đầu, ai điều khiển chiếc đèn?",Q("Ai điều khiển đèn ban đầu?"),1.8),
 L("Một viên cảnh sát, bằng tay.",Q("Ai điều khiển đèn ban đầu?","CẢNH SÁT, BẰNG TAY"),0.5),
 L("Vì sao chiếc đèn bị gỡ?",Q("Vì sao đèn bị gỡ?"),1.8),
 L("Vì một vụ nổ do rò khí đốt.",Q("Vì sao đèn bị gỡ?","NỔ DO RÒ KHÍ ĐỐT"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: đèn giao thông đầu tiên ở London, ngày chín tháng mười hai năm 1868.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: nó là cột tín hiệu kiểu đường sắt, do cảnh sát điều khiển.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: ban đêm dùng đèn khí đốt đỏ và xanh.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: ít lâu sau đèn bị nổ do rò khí và bị gỡ bỏ.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: đèn xanh không có nghĩa là tuyệt đối an toàn.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Bạn nghĩ ngã tư nào ở thành phố bạn khó đi nhất? Kể trong phần bình luận nhé.",("ask","Ngã tư khó đi nhất ở chỗ bạn?")),
 L("Gửi cho người bạn hay chạy xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
