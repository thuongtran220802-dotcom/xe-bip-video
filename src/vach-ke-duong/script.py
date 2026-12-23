ROOT=196.0; BPM=112
TOPIC="vach-ke-duong"
REP={"1911":"một nghìn chín trăm mười một","1917":"một nghìn chín trăm mười bảy","1924":"một nghìn chín trăm hai mươi bốn","1867":"một nghìn tám trăm sáu mươi bảy","2002":"hai nghìn không trăm lẻ hai","3.500":"ba nghìn năm trăm","5.600":"năm nghìn sáu trăm","Michigan":"Mích i gần","California":"Ca li phoóc ni a","Indio":"In đi ô","McCarroll":"Mắc Ca rôn","June":"Giun","Edward Hines":"Ét uốt Hai nơ","Hines":"Hai nơ","Wayne":"Uên","Sawyer":"Sô i ơ","Kenneth":"Ken nét","Marquette":"Ma két","Caltrans":"Can trăn","Detroit":"Đi troi","Wikipedia":"Uy ki pi đi a"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
STEPS=()
SUM=("Vạch giữa đường từng không hề tồn tại","Michigan: ý tưởng 1911 và vạch quốc lộ 1917","Bác sĩ McCarroll tự sơn vạch sau vụ suýt tai nạn","California áp dụng chính thức năm 1924","Ai là người đầu tiên? Vẫn còn tranh cãi")
LES=("Thấy vấn đề rồi thì đừng chờ người khác làm","Bị từ chối chưa có nghĩa là ý tưởng sai","Thứ nhỏ quen thuộc nào cũng có một câu chuyện")
SCENES=[
S("hook","","navy",[
 L("Bạn nhìn thấy vạch kẻ giữa đường cả nghìn lần rồi. Nhưng bạn có biết nó từng không tồn tại?",B("VẠCH KẺ ĐƯỜNG","TỪNG KHÔNG TỒN TẠI?"),0.4),
 L("Thời đầu của xe hơi, đường chỉ là một mặt phẳng trống, không có vạch nào chia hai chiều.",B("ĐƯỜNG TRỐNG","KHÔNG CÓ VẠCH"),0.4),
 L("Và câu hỏi ai là người vẽ vạch đầu tiên, tới nay vẫn còn tranh cãi.",("warn","AI VẼ ĐẦU TIÊN? VẪN TRANH CÃI"),0.4),
 L("Mình là Bíp. Hôm nay mình kể chuyện một vạch kẻ nhỏ đã thay đổi cách chúng ta lái xe.",B("CHUYỆN VẠCH KẺ","GIỮA ĐƯỜNG"),0.5),
]),
S("before","TRƯỚC KHI CÓ VẠCH","navy",[
 L("Trước khi có xe hơi, đường chủ yếu dành cho người đi bộ và xe ngựa, ai cũng đi chậm.",B("TRƯỚC Ô TÔ","AI CŨNG ĐI CHẬM"),0.3),
 L("Rồi xe hơi xuất hiện, chạy nhanh hơn và ngày càng nhiều hơn.",B("XE NHANH HƠN","VÀ NHIỀU HƠN"),0.3),
 L("Không có vạch, mỗi người tự đoán mình nên chạy bên nào, và tự đoán xe đối diện sẽ tránh sang đâu.",("warn","MỖI NGƯỜI TỰ ĐOÁN"),0.3),
 L("Ở khúc cua hay ban đêm, hai xe ngược chiều rất dễ lấn vào đường của nhau.",B("KHÚC CUA · ĐÊM","DỄ LẤN ĐƯỜNG"),0.3),
 L("Người ta cần một thứ thật đơn giản, rẻ, và ai nhìn cũng hiểu. Đó chính là một vạch sơn.",B("ĐƠN GIẢN · RẺ","AI CŨNG HIỂU"),0.5),
]),
S("hines","NHÂN VẬT THỨ NHẤT","sky",[
 L("Nhân vật thứ nhất là ông Edward Hines, làm ở ủy ban đường bộ hạt Wayne, bang Michigan của Mỹ.",B("EDWARD HINES","HẠT WAYNE · MICHIGAN"),0.3),
 L("Theo trang của Sở Giao thông bang Michigan, ông nghĩ ra ý tưởng vạch giữa đường vào năm 1911.",("stat","1911","Ý TƯỞNG VẠCH GIỮA ĐƯỜNG"),0.3),
 L("Theo Wikipedia, ông cũng được ghi nhận đã sơn vạch giữa đường ở khu vực Detroit, trên một con phố.",B("SƠN VẠCH","KHU VỰC DETROIT"),0.3),
 L("Nhưng câu chuyện chưa dừng ở đây.",B("CHƯA HẾT","CÒN NGƯỜI THỨ HAI"),0.5),
]),
S("sawyer","NHÂN VẬT THỨ HAI","navy",[
 L("Nhân vật thứ hai là ông Kenneth Sawyer, ở hạt Marquette, cũng thuộc bang Michigan.",B("KENNETH SAWYER","HẠT MARQUETTE"),0.3),
 L("Cơ quan quản lý đường cao tốc liên bang Mỹ ghi nhận ông sơn vạch giữa đường quốc lộ đầu tiên, vào năm 1917.",("stat","1917","VẠCH QUỐC LỘ ĐẦU TIÊN"),0.3),
 L("Ảnh chụp mùa hè năm đó cho thấy vạch này có trước chuyện của nhân vật thứ ba, mà ta sắp kể.",B("ẢNH MÙA HÈ 1917","CÓ TRƯỚC"),0.3),
 L("Theo Wikipedia, vì hai trường hợp này, chưa ai chắc chắn nhận được danh hiệu người đầu tiên của cả nước Mỹ.",("warn","AI LÀ NGƯỜI ĐẦU TIÊN? CHƯA CHẮC"),0.5),
]),
S("june","BÁC SĨ MCCARROLL","red",[
 L("Nhân vật thứ ba là một bác sĩ, bà June McCarroll, sống ở thị trấn Indio, bang California.",B("BÁC SĨ MCCARROLL","INDIO · CALIFORNIA"),0.3),
 L("Mùa thu năm 1917, bà đang lái xe gần Indio thì một chiếc xe tải chạy ngược chiều suýt đẩy bà ra khỏi đường.",("warn","XE TẢI SUÝT ĐẨY BÀ RA KHỎI ĐƯỜNG"),0.3),
 L("Bà nghĩ ngay: nếu có một vạch trắng chạy giữa đường, ai cũng biết mình nên chạy phía nào.",B("Ý TƯỞNG","VẠCH TRẮNG GIỮA ĐƯỜNG"),0.3),
 L("Bà đã đề nghị với phòng thương mại và hội đồng giám sát hạt, nhưng ban đầu không thành công.",B("ĐỀ NGHỊ","BỊ TỪ CHỐI"),0.3),
 L("Vậy là bà tự cầm cọ, tự sơn một vạch trắng trên đại lộ Indio.",B("TỰ CẦM CỌ","TỰ SƠN VẠCH"),0.3),
 L("Tháng mười một năm 1924, ủy ban đường cao tốc California chính thức áp dụng ý tưởng của bà.",("stat","1924","CALIFORNIA ÁP DỤNG CHÍNH THỨC"),0.3),
 L("Theo một số tài liệu, khi đó có khoảng 3.500 dặm đường được sơn vạch, tức khoảng 5.600 ki lô mét.",("stat","5.600 KM","ĐƯỜNG ĐƯỢC SƠN (THEO MỘT SỐ TÀI LIỆU)"),0.3),
 L("Sở Giao thông California ghi công bà, và năm 2002 một đoạn xa lộ gần Indio được đặt tên bà.",B("2002","ĐOẠN XA LỘ MANG TÊN BÀ"),0.5),
]),
S("debate","AI LÀ NGƯỜI ĐẦU TIÊN?","navy",[
 L("Vậy rốt cuộc ai mới là người đầu tiên? Cơ quan liên bang và bang Michigan nói rằng hai người ở Michigan đã sơn vạch trước bà.",B("MICHIGAN","NÓI: CÓ TRƯỚC"),0.3),
 L("Còn bang California thì ghi công cho bà McCarroll.",B("CALIFORNIA","GHI CÔNG CHO BÀ"),0.3),
 L("Thực tế, một ý tưởng tốt thường nảy ra ở nhiều nơi cùng lúc, khi ai cũng gặp chung một vấn đề.",B("CÙNG VẤN ĐỀ","CÙNG Ý TƯỞNG"),0.3),
 L("Điều quan trọng là có người dám làm tới nơi tới chốn.",B("DÁM LÀM","TỚI CÙNG"),0.5),
]),
S("why","VÌ SAO VẠCH HỮU ÍCH?","green",[
 L("Vì sao một vạch sơn lại hữu ích đến thế? Vì nó nói thay lời, không cần ai giải thích.",B("VẠCH SƠN","NÓI THAY LỜI"),0.3),
 L("Nó cho mọi người một thỏa thuận chung: tôi chạy phần này, bạn chạy phần kia.",B("THỎA THUẬN","CHUNG KHÔNG LỜI"),0.3),
 L("Ban đêm, vạch còn giúp mắt người lái đoán được đường sẽ uốn sang đâu.",B("BAN ĐÊM","VẠCH DẪN ĐƯỜNG"),0.3),
 L("Nhưng khi trời mưa to hay có sương mù, vạch sẽ khó nhìn. Hãy giảm tốc độ và giữ khoảng cách an toàn.",("warn","MƯA · SƯƠNG MÙ: GIẢM TỐC"),0.3),
 L("Và nếu vạch ở đoạn đường bạn hay đi đã mờ hết, bạn có thể báo cho cơ quan quản lý đường.",B("VẠCH ĐÃ MỜ","HÃY BÁO LẠI"),0.5),
]),
S("tips","NHÌN VẠCH NHƯ THẾ NÀO","sky",[
 L("Bây giờ mình có vài mẹo nhỏ để dùng vạch kẻ đường cho đúng khi lái xe.",B("MẸO NHỎ","VỚI VẠCH KẺ")),
 L("Một: ban đêm, vạch là cách dễ nhất để biết đường phía trước sẽ cong sang bên nào.",B("VẠCH BÁO","ĐƯỜNG SẼ CONG"),0.3),
 L("Hai: đừng dán mắt vào xe phía trước. Hãy nhìn xa hơn một chút để thấy vạch sớm.",B("NHÌN XA","HƠN MỘT CHÚT"),0.3),
 L("Ba: giữ xe ở giữa làn của mình, đừng lấn qua vạch, nhất là ở khúc cua.",("warn","KHÚC CUA: ĐỪNG LẤN VẠCH"),0.3),
 L("Bốn: giảm tốc trước khi vào cua, chứ đừng đợi tới giữa cua mới giảm.",B("GIẢM TỐC","TRƯỚC KHI VÀO CUA"),0.3),
 L("Năm: khi trời mưa, hãy chạy chậm hơn, vì vạch sơn ướt có thể trơn, nhất là với xe máy.",("warn","MƯA: VẠCH SƠN CÓ THỂ TRƠN"),0.5),
]),
S("imagine","THỬ HÌNH DUNG","navy",[
 L("Bạn thử hình dung một buổi tối mưa, trên con đường hai chiều quen thuộc, mà mọi vạch kẻ đều biến mất.",B("THỬ HÌNH DUNG","MỌI VẠCH BIẾN MẤT"),0.3),
 L("Bạn sẽ chạy sát lề, hay chạy giữa đường? Còn người ngược chiều thì sao?",B("CHẠY SÁT LỀ?","HAY GIỮA ĐƯỜNG?"),0.3),
 L("Chỉ một vạch sơn mỏng, mà đã giúp hàng triệu người mỗi ngày không phải đoán những chuyện đó.",B("KHÔNG PHẢI ĐOÁN","MỖI NGÀY"),0.3),
 L("Vì vậy lần tới đi qua một vạch kẻ, bạn có thể nhớ tới những người đã tin vào ý tưởng giản dị này.",B("NHỚ TỚI","NGƯỜI VẠCH ĐẦU"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Câu chuyện này để lại ba bài học nhỏ.",B("3 BÀI HỌC","TỪ MỘT VẠCH SƠN")),
 L("Một: thấy vấn đề rồi thì đừng chờ người khác làm.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: bị từ chối chưa có nghĩa là ý tưởng sai.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: thứ nhỏ quen thuộc nào quanh ta cũng có một câu chuyện.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Ai suýt bị xe tải đẩy ra khỏi đường vào năm 1917?",Q("Ai suýt bị xe tải đẩy ra khỏi đường?"),1.8),
 L("Là bác sĩ June McCarroll, ở Indio.",Q("Ai suýt bị xe tải đẩy ra khỏi đường?","BÁC SĨ MCCARROLL"),0.5),
 L("Ông Edward Hines nghĩ ra ý tưởng vạch giữa đường vào năm nào?",Q("Hines nghĩ ra ý tưởng vào năm nào?"),1.8),
 L("Năm 1911.",Q("Hines nghĩ ra ý tưởng vào năm nào?","NĂM 1911"),0.5),
 L("Vạch giữa đường giúp ích gì?",Q("Vạch giữa đường giúp ích gì?"),1.8),
 L("Giúp ai cũng biết mình nên chạy phía nào.",Q("Vạch giữa đường giúp ích gì?","AI CŨNG BIẾT CHẠY PHÍA NÀO"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: vạch giữa đường từng không hề tồn tại.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: ở Michigan có ý tưởng năm 1911 và vạch trên quốc lộ năm 1917.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: bác sĩ McCarroll tự sơn vạch sau vụ suýt tai nạn.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: California áp dụng chính thức năm 1924.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: ai là người đầu tiên, tới nay vẫn còn tranh cãi.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Bạn nghĩ ai xứng đáng được gọi là người đầu tiên? Cho mình biết trong phần bình luận nhé.",("ask","Ai xứng đáng là người đầu tiên?")),
 L("Gửi cho người bạn hay đi xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
