ROOT=185.0; BPM=116
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
TIPS=("Đạp phanh mạnh và dứt khoát","Giữ chặt chân, đừng nhồi phanh","Nhìn hướng muốn đi, đánh lái nhẹ","Bàn đạp rung thì vẫn giữ nguyên")
MY=("Có ABS không có nghĩa là chạy quá nhanh vẫn ổn","ABS không thay được khoảng cách an toàn","Lốp mòn thì phanh tốt đến mấy cũng khó cứu")
HAB=("Dầu phanh và má phanh đúng lịch","Lốp còn gai, đủ hơi","Đèn cảnh báo không sáng bất thường","Giữ khoảng cách đủ xa")
SUM=("ABS ngăn bánh bị khóa khi phanh gấp","Bánh còn quay thì xe còn lái được","1978: S-Class, xe hàng loạt đầu tiên có ABS","Cảm biến, máy tính, van phanh làm việc liên tục","Bàn đạp rung: giữ chặt chân, đừng nhả")
SCENES=[
S("hook","","navy",[
 L("Bạn đang chạy xe, bất ngờ có vật cản ngay phía trước. Bạn đạp phanh hết cỡ. Chuyện gì xảy ra tiếp theo?",B("ĐẠP PHANH","HẾT CỠ"),0.4),
 L("Với xe không có ABS, bánh xe có thể bị khóa cứng. Xe vẫn trượt thẳng về phía trước, dù bạn đã đánh lái.",("dodge","lock"),0.4),
 L("Còn xe có ABS thì khác. Bạn vẫn đánh lái được, ngay cả khi đang phanh gấp.",("dodge","both"),0.4),
 L("Trong video này, mình giải thích nó làm được điều đó thế nào, và cách phanh đúng để tận dụng nó.",B("PHANH ABS","HOẠT ĐỘNG RA SAO?"),0.5),
]),
S("lock","KHI BÁNH BỊ KHÓA","navy",[
 L("Mình là Bíp. Trước hết, hãy hiểu vì sao bánh xe bị khóa lại nguy hiểm đến vậy.",B("BÁNH XE","BỊ KHÓA")),
 L("Khi đạp phanh quá mạnh, đặc biệt trên mặt đường trơn, bánh xe có thể ngừng quay trong khi cả chiếc xe vẫn lao tới.",("wheels",),0.3),
 L("Lúc đó lốp không còn lăn nữa, mà bắt đầu trượt trên mặt đường.",("wheels",),0.3),
 L("Trang của Mercedes-Benz nói rõ: khi hai bánh trước bị khóa, không còn cơ hội để tránh vật cản một cách an toàn.",B("KHÓA BÁNH","HẾT CƠ HỘI NÉ"),0.3),
 L("Nói đơn giản, bánh đã trượt thì xe không còn nghe lời tay lái nữa.",("warn","BÁNH TRƯỢT = MẤT LÁI"),0.5),
]),
S("before","THỜI CHƯA CÓ ABS","cream",[
 L("Vậy ngày xưa, người lái xe xoay xở ra sao?",B("NGÀY XƯA","LÀM THẾ NÀO?")),
 L("Theo Mercedes-Benz, các giáo viên dạy lái xe từng khuyên đạp phanh thành nhiều nhịp ngắn, để bánh không bị khóa và xe còn lái được.",B("ĐẠP, NHẢ","NHIỀU NHỊP NGẮN"),0.3),
 L("Nghĩa là người lái phải tự làm việc mà sau này một chiếc máy tính nhỏ làm thay.",B("NGƯỜI LÁI","TỰ LÀM HẾT"),0.3),
 L("Trong tình huống hoảng hốt, không phải ai cũng làm đúng được.",("warn","HOẢNG HỐT DỄ LÀM SAI"),0.3),
 L("Vì thế, các kỹ sư muốn giao việc đó cho máy.",B("GIAO VIỆC","CHO MÁY"),0.5),
]),
S("year","BƯỚC NGOẶT","sky",[
 L("Bước ngoặt đến vào năm một chín bảy tám.",("year","1978","Có ABS trên xe hàng loạt"),0.4),
 L("Theo Mercedes-Benz, từ năm đó, dòng xe sang S-Class là chiếc xe sản xuất hàng loạt đầu tiên trên thế giới có thể trang bị hệ thống chống bó cứng phanh.",("carshow","MERCEDES S-CLASS"),0.3),
 L("Hãng phát triển hệ thống này cùng với Bosch.",B("MERCEDES","CÙNG BOSCH"),0.3),
 L("Chữ ABS viết tắt từ tiếng Đức, nghĩa là hệ thống chống bó cứng phanh.",B("ABS","CHỐNG BÓ CỨNG PHANH"),0.3),
 L("Một cựu kỹ sư của Mercedes kể lại: nhờ nó có thể phanh gấp hết cỡ mà vẫn tránh được vật cản, và quãng phanh ngắn hơn.",("dodge","abs"),0.5),
]),
S("how","HOẠT ĐỘNG RA SAO?","green",[
 L("Vậy nó hoạt động thế nào? Chỉ có ba bước.",B("3 BƯỚC","RẤT NHANH")),
 L("Một: cảm biến đo tốc độ quay của từng bánh xe, liên tục.",("flow",1)),
 L("Hai: máy tính theo dõi. Nếu một bánh quay chậm đột ngột, nghĩa là nó sắp bị khóa.",("flow",2)),
 L("Ba: van phanh nhả bớt áp lực cho bánh đó, rồi ép lại. Việc này lặp đi lặp lại nhiều lần mỗi giây.",("flow",3),0.4),
 L("Kết quả là bánh xe luôn ở gần mức bám đường tốt nhất, mà không bị trượt.",("pulse",),0.4),
 L("Chân bạn chỉ cần đạp. Phần nhả và ép, hệ thống lo.",B("BẠN ĐẠP","MÁY LO PHẦN CÒN LẠI"),0.5),
]),
S("scene","TÌNH HUỐNG","sky",[
 L("Thử tưởng tượng một ngày mưa, bạn đang chạy trên đường quen thuộc.",B("MỘT NGÀY","TRỜI MƯA")),
 L("Xe phía trước bất ngờ phanh gấp. Bạn có chưa tới một chớp mắt để quyết định.",("warn","XE TRƯỚC PHANH GẤP"),0.3),
 L("Bạn đạp phanh. Mặt đường ướt, bánh xe bám kém, nên nguy cơ bị khóa rất cao.",("wheels",),0.3),
 L("Nếu bánh khóa, bạn trượt thẳng vào chiếc xe phía trước, dù tay lái đã đánh sang một bên.",("dodge","lock"),0.3),
 L("Nếu có ABS, bánh vẫn quay, và bạn có thể vừa phanh vừa lách nhẹ sang làn trống.",("dodge","abs"),0.3),
 L("Nhưng nhớ nhé, lách chỉ là lựa chọn cuối cùng. Giữ khoảng cách đủ xa mới là cách tốt nhất.",B("KHOẢNG CÁCH","LÀ CÁCH TỐT NHẤT"),0.5),
]),
S("feel","BẠN SẼ CẢM THẤY GÌ","red",[
 L("Lần đầu phanh gấp trên xe có ABS, nhiều người giật mình.",B("LẦN ĐẦU","SẼ GIẬT MÌNH")),
 L("Bàn đạp phanh rung lên dưới chân, và có thể nghe tiếng lách cách phát ra.",("pedal",),0.4),
 L("Đó không phải là hỏng. Đó là hệ thống đang làm việc.",("warn","RUNG = ĐANG HOẠT ĐỘNG"),0.3),
 L("Sai lầm hay gặp là nhả chân vì tưởng xe có vấn đề. Làm vậy là bạn tự bỏ mất sự trợ giúp.",B("ĐỪNG","NHẢ PHANH"),0.5),
]),
S("tips","CÁCH PHANH ĐÚNG","green",[
 L("Vậy phanh gấp đúng cách là gì? Bốn điều ngắn gọn.",B("4 ĐIỀU","NHỚ NGAY")),
 L("Một: đạp phanh mạnh và dứt khoát.",V("PHANH GẤP",TIPS,1,"ok")),
 L("Hai: giữ chặt chân, đừng nhồi phanh liên tục như xe đời cũ.",V("PHANH GẤP",TIPS,2,"ok")),
 L("Ba: nhìn về hướng bạn muốn đi, và đánh lái nhẹ nhàng.",V("PHANH GẤP",TIPS,3,"ok")),
 L("Bốn: bàn đạp rung thì cứ giữ nguyên, đừng nhả.",V("PHANH GẤP",TIPS,4,"ok"),0.4),
 L("Lưu ý: cách này dành cho xe có ABS. Xe đời cũ không có thì nên nhấp nhả phanh nhiều nhịp ngắn.",("warn","XE KHÔNG ABS: NHẤP NHẢ"),0.5),
]),
S("light","ĐÈN ABS","navy",[
 L("Trên bảng đồng hồ có một đèn nhỏ ghi chữ ABS.",("abslight",),0.3),
 L("Đèn sáng một lúc khi vừa bật xe là bình thường, vì hệ thống đang tự kiểm tra.",("abslight",),0.3),
 L("Nếu đèn sáng liên tục khi đang chạy, hệ thống có thể gặp lỗi. Hãy mang xe đi kiểm tra.",("abslight",),0.3),
 L("Thường thì phanh thông thường vẫn hoạt động, nhưng bạn sẽ không còn sự hỗ trợ chống bó cứng.",("warn","MẤT HỖ TRỢ CHỐNG BÓ CỨNG"),0.5),
]),
S("habit","GIỮ PHANH TỐT","green",[
 L("Hệ thống phanh tốt đến đâu cũng cần được chăm sóc. Có bốn việc đơn giản.",B("4 VIỆC","CHĂM SÓC PHANH")),
 L("Một: thay dầu phanh và má phanh đúng lịch bảo dưỡng của hãng xe.",V("CHĂM PHANH",HAB,1,"ok")),
 L("Hai: kiểm tra lốp, gai còn đủ sâu và áp suất đủ hơi.",V("CHĂM PHANH",HAB,2,"ok")),
 L("Ba: để ý đèn cảnh báo trên bảng đồng hồ, đừng bỏ qua khi nó sáng bất thường.",V("CHĂM PHANH",HAB,3,"ok")),
 L("Bốn: giữ khoảng cách đủ xa, nhất là khi trời mưa.",V("CHĂM PHANH",HAB,4,"ok"),0.5),
]),
S("faq","HỎI NHANH ĐÁP GỌN","cream",[
 L("Một vài câu hỏi hay gặp.",B("HỎI NHANH","ĐÁP GỌN")),
 L("ABS có làm xe dừng ngắn hơn không? Trên nhiều mặt đường thì có, nhưng lợi ích lớn nhất là giữ cho bạn còn lái được.",B("LỢI ÍCH LỚN NHẤT","CÒN LÁI ĐƯỢC"),0.3),
 L("Có cần nhồi phanh khi xe có ABS không? Không. Hãy đạp mạnh và giữ.",B("CÓ CẦN","NHỒI PHANH? KHÔNG"),0.3),
 L("Xe cũ có lắp thêm ABS được không? Điều này tùy từng xe, bạn nên hỏi gara uy tín hoặc hãng.",("warn","HỎI GARA UY TÍN"),0.3),
 L("Xe máy có ABS không? Có nhiều mẫu xe máy hiện đại được trang bị, bạn có thể xem thông số của xe.",B("XE MÁY","CŨNG CÓ ABS"),0.5),
]),
S("myth","ĐỪNG HIỂU LẦM","red",[
 L("Cuối cùng, ba điều đừng hiểu lầm.",B("3 ĐIỀU","ĐỪNG HIỂU LẦM")),
 L("Một: có ABS không có nghĩa là chạy quá nhanh vẫn ổn. Vật lý vẫn là vật lý.",V("ĐỪNG HIỂU LẦM",MY,1,"x")),
 L("Hai: nó không thay được khoảng cách an toàn. Giữ khoảng cách vẫn là cách phanh sớm nhất.",V("ĐỪNG HIỂU LẦM",MY,2,"x")),
 L("Ba: lốp mòn thì phanh tốt đến mấy cũng khó cứu. Hãy kiểm tra lốp định kỳ.",V("ĐỪNG HIỂU LẦM",MY,3,"x"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("ABS ngăn điều gì xảy ra với bánh xe khi phanh gấp?",Q("ABS ngăn điều gì?"),1.8),
 L("Bánh bị khóa cứng.",Q("ABS ngăn điều gì?","BÁNH BỊ KHÓA CỨNG"),0.5),
 L("Năm nào xe sản xuất hàng loạt đầu tiên có ABS?",Q("Xe hàng loạt đầu tiên có ABS?"),1.8),
 L("Năm một chín bảy tám, trên Mercedes S-Class.",Q("Xe hàng loạt đầu tiên có ABS?","1978"),0.5),
 L("Bàn đạp rung khi phanh gấp thì nên làm gì?",Q("Bàn đạp rung thì sao?"),1.8),
 L("Giữ chặt chân, đừng nhả.",Q("Bàn đạp rung thì sao?","GIỮ CHẶT CHÂN"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: ABS ngăn bánh bị khóa khi phanh gấp.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: bánh còn quay thì xe còn lái được.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: năm một chín bảy tám, S-Class là xe hàng loạt đầu tiên có ABS.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: cảm biến, máy tính và van phanh làm việc liên tục.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: bàn đạp rung thì giữ chặt chân, đừng nhả.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Xe của bạn có ABS chưa? Kể trong phần bình luận nhé.",("ask","Xe bạn có ABS chưa?")),
 L("Gửi cho người thân hay chạy xe. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
