ROOT=196.0; BPM=112
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
TIPS=("Tạch tạch dồn dập: thường là ắc quy yếu","Không nghe gì, đèn tối: ắc quy có thể cạn","Đề quay đều mà không nổ: xem xăng, đánh lửa","Đừng giữ đề quá lâu, nghỉ vài giây")
LES=("Phát minh tốt bắt đầu từ một vấn đề rất cụ thể","Giải pháp tốt làm việc khó thành việc dễ cho mọi người","Một thiết bị làm hai việc giúp gọn và tiết kiệm")
SUM=("Ngày xưa nổ máy bằng tay quay, rất nguy hiểm","Máy nổ ngược có thể làm tay quay giật lại","Kettering chế bộ đề điện cho Cadillac","1912: Cadillac được chào bán kèm bộ đề điện","Nổ máy dễ hơn, nhiều người lái xe hơn")
SCENES=[
S("hook","","navy",[
 L("Ngày xưa, muốn nổ máy ô tô, bạn không bấm nút hay xoay chìa. Bạn phải ra trước mũi xe, và quay tay.",B("NỔ MÁY","BẰNG TAY QUAY"),0.4),
 L("Nghe như chuyện vui, nhưng cái tay quay đó từng làm nhiều người bị thương, thậm chí mất mạng.",("crank","spin"),0.4),
 L("Và chính một tai nạn như thế đã dẫn tới phát minh làm thay đổi cả ngành xe hơi.",B("MỘT TAI NẠN","ĐỔI CẢ NGÀNH XE"),0.4),
 L("Mình là Bíp. Hôm nay mình kể câu chuyện về bộ đề điện.",B("BỘ ĐỀ ĐIỆN","RA ĐỜI THẾ NÀO?"),0.5),
]),
S("crank","NỔ MÁY BẰNG TAY","cream",[
 L("Trước hết, tay quay hoạt động thế nào? Người lái gắn một thanh quay vào phía trước động cơ, rồi dùng sức tay quay thật mạnh.",("crank","spin"),0.3),
 L("Cú quay đó làm trục động cơ quay theo, cho tới khi máy bắt lửa và tự chạy.",("crank","spin"),0.3),
 L("Nghe đơn giản, nhưng cần sức khỏe và cần đúng kỹ thuật.",B("CẦN SỨC","VÀ KỸ THUẬT"),0.3),
 L("Theo tạp chí xe Hagerty, việc quay tay là một thử thách, và là thử thách nguy hiểm.",("warn","QUAY TAY RẤT NGUY HIỂM"),0.3),
 L("Nhiều người đàn ông bị thương, đôi khi tử vong.",B("NHIỀU NGƯỜI","BỊ THƯƠNG"),0.3),
 L("Và nhiều phụ nữ đơn giản là không đủ sức ở phần thân trên để quay nổi.",B("KHÔNG ĐỦ SỨC","ĐỂ QUAY"),0.5),
]),
S("kick","KHI MÁY NỔ NGƯỢC","red",[
 L("Nguy hiểm nhất là lúc động cơ nổ ngược.",B("MÁY","NỔ NGƯỢC")),
 L("Nếu động cơ bắt lửa không đúng nhịp, tay quay có thể bị giật ngược lại, rất mạnh.",("crank","kick"),0.6),
 L("Người đang cầm tay quay gần như không kịp phản ứng.",("warn","KHÔNG KỊP PHẢN ỨNG"),0.3),
 L("Chấn thương từ cú giật ngược này có thể rất nặng.",B("CÚ GIẬT","RẤT MẠNH"),0.5),
]),
S("carter","MỘT TAI NẠN Ở DETROIT","sky",[
 L("Năm một chín một không, hãng Cadillac do ông Henry Leland điều hành.",("year","1910","Cadillac · Detroit"),0.4),
 L("Theo Hagerty, bạn của ông Leland là ông Byron Carter, trên đường tới đảo Belle Isle, đã dừng lại giúp một phụ nữ có xe chết máy trên cầu.",B("BYRON CARTER","DỪNG LẠI GIÚP NGƯỜI"),0.3),
 L("Ông quay tay để nổ máy giúp cô ấy. Động cơ nổ ngược, tay quay giật lại, đập vào hàm của ông và làm gãy hàm.",("crank","kick"),0.6),
 L("Vết thương bị nhiễm trùng, dẫn tới nhiễm trùng máu, và ông không qua khỏi.",B("MỘT CÁI CHẾT","RẤT ĐÁNG TIẾC"),0.4),
 L("Bài báo kể rằng cái chết của người bạn đè nặng lên ông Leland, nhất là vì đó là một chiếc Cadillac.",B("ÔNG LELAND","KHÔNG THỂ BỎ QUA"),0.3),
 L("Ông quyết định đi tìm một cách khác, an toàn hơn, và nhờ một kỹ sư tên là Charles Kettering.",B("TÌM CÁCH","AN TOÀN HƠN"),0.5),
]),
S("kett","KỸ SƯ KETTERING","green",[
 L("Charles Kettering là kỹ sư, người sau này đứng đầu bộ phận nghiên cứu và phát triển của General Motors.",B("CHARLES","KETTERING"),0.3),
 L("Theo Hagerty, ông có ít nhất một trăm bốn mươi bằng sáng chế.",("stat","140+","bằng sáng chế (ít nhất)"),0.3),
 L("Trước đó, ông cùng người bạn Edward Deeds lập công ty Dayton Engineering Laboratories, sau này được gọi là Delco.",B("DELCO","KỸ SƯ ĐIỆN Ô TÔ"),0.3),
 L("Bài toán đã rất rõ ràng: làm sao nổ máy xe mà không cần tay quay?",("warn","KHÔNG CẦN TAY QUAY?"),0.5),
]),
S("starter","BỘ ĐỀ ĐIỆN","navy",[
 L("Giải pháp của Kettering là một mô tơ điện, gắn vào động cơ và chạy bằng ắc quy.",("starter",1),0.3),
 L("Khi kích hoạt, mô tơ sẽ quay động cơ thay cho bàn tay người.",("starter",2),0.3),
 L("Theo Hagerty, giữa mô tơ và trục động cơ có bộ bánh răng giảm tốc, giúp một mô tơ nhỏ vẫn đủ lực quay.",("starter",3),0.3),
 L("Kết quả là động cơ bắt lửa và tự chạy, mà người lái chỉ việc ngồi trong xe.",("starter",4),0.5),
 L("Và còn một điểm thông minh nữa. Khi động cơ đã chạy, chính hệ thống đó hoạt động như máy phát điện để nạp lại ắc quy.",("two","KHI KHỞI ĐỘNG","KHI ĐÃ NỔ","QUAY ĐỘNG CƠ","PHÁT ĐIỆN"),0.4),
 L("Một thiết bị làm được hai việc.",B("MỘT THIẾT BỊ","HAI VIỆC"),0.5),
]),
S("y1912","NĂM 1912","sky",[
 L("Ông Leland cho lắp hệ thống này lên chiếc Cadillac đời một chín một hai.",("year","1912","Cadillac có bộ đề điện"),0.3),
 L("Theo Hagerty, đó là chiếc xe đầu tiên được chào bán kèm bộ đề điện.",("carshow","CADILLAC 1912",(214,70,60),True),0.3),
 L("Ông Kettering nhận bằng sáng chế của Mỹ cho phát minh này vài năm sau đó.",B("BẰNG SÁNG CHẾ","VÀI NĂM SAU"),0.3),
 L("Từ đó, người ta không còn phải ra mũi xe quay tay mỗi lần muốn đi.",B("HẾT CẢNH","QUAY TAY"),0.5),
]),
S("cmp","SO SÁNH","navy",[
 L("Đặt hai cách cạnh nhau cho dễ thấy.",B("TAY QUAY","VS BỘ ĐỀ ĐIỆN")),
 L("Tay quay cần sức người, và có nguy cơ bị giật ngược.",("two","TAY QUAY","BỘ ĐỀ ĐIỆN","CẦN SỨC","BẤM LÀ NỔ"),0.3),
 L("Bộ đề điện chỉ cần bấm hoặc xoay chìa, và an toàn hơn nhiều.",("two","TAY QUAY","BỘ ĐỀ ĐIỆN","CẦN SỨC","BẤM LÀ NỔ"),0.3),
 L("Một sự đổi khác nhỏ trên giấy, nhưng rất lớn với người lái.",B("NHỎ TRÊN GIẤY","LỚN VỚI NGƯỜI LÁI"),0.5),
]),
S("impact","AI ĐƯỢC LÁI XE?","cream",[
 L("Hệ quả lớn nhất của bộ đề điện nằm ở chuyện ai có thể lái xe.",B("AI CÓ THỂ","LÁI XE?")),
 L("Theo Hagerty, hầu như mọi tài liệu về Kettering đều ghi nhận bộ đề điện giúp phần lớn phụ nữ có thể lái xe.",B("PHỤ NỮ","LÁI XE DỄ HƠN"),0.3),
 L("Vì không cần sức mạnh để quay tay, việc nổ máy trở nên dễ với gần như tất cả mọi người.",B("DỄ VỚI","MỌI NGƯỜI"),0.3),
 L("Tác giả bài viết còn cho rằng đây là một trong những bằng sáng chế có ý nghĩa xã hội lớn nhất ở nước Mỹ. Đó là nhận định của riêng ông.",("warn","NHẬN ĐỊNH CỦA TÁC GIẢ"),0.3),
 L("Một nút bấm nhỏ, nhưng mở cánh cửa cho rất nhiều người.",B("NÚT BẤM NHỎ","CÁNH CỬA LỚN"),0.5),
]),
S("today","NGÀY NAY","navy",[
 L("Bây giờ, nổ máy chỉ là một cái xoay chìa hoặc bấm nút.",B("BÂY GIỜ","CHỈ CẦN BẤM")),
 L("Nhưng bên trong, nguyên lý vẫn tương tự: ắc quy cấp điện, mô tơ đề quay động cơ cho tới khi nó tự chạy.",("starter",4),0.3),
 L("Vì vậy ắc quy yếu là nguyên nhân rất hay gặp khiến xe không nổ được.",B("ẮC QUY YẾU","RẤT HAY GẶP"),0.5),
]),
S("tips","KHI XE KHÓ NỔ","green",[
 L("Một mẹo nhỏ cho người lái xe: khi xe khó nổ, hãy lắng nghe âm thanh.",B("XE KHÓ NỔ","HÃY LẮNG NGHE")),
 L("Một: nghe tiếng tạch tạch dồn dập thì thường là ắc quy yếu.",V("MẸO",TIPS,1,"ok")),
 L("Hai: không nghe gì và đèn trong xe tối đi thì ắc quy có thể đã cạn.",V("MẸO",TIPS,2,"ok")),
 L("Ba: đề quay đều nhưng máy không nổ thì nên xem xăng và hệ thống đánh lửa.",V("MẸO",TIPS,3,"ok")),
 L("Bốn: đừng giữ đề quá lâu, nghỉ vài giây rồi thử lại.",V("MẸO",TIPS,4,"ok"),0.4),
 L("Nếu không chắc, hãy gọi cứu hộ hoặc đưa xe tới gara uy tín.",("warn","KHÔNG CHẮC THÌ GỌI CỨU HỘ"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Gỡ chuyện xe cộ ra, câu chuyện này để lại ba bài học.",B("3 BÀI HỌC","TỪ BỘ ĐỀ ĐIỆN")),
 L("Một: phát minh tốt thường bắt đầu từ một vấn đề rất cụ thể. Ở đây, đó là một tai nạn đáng tiếc.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: giải pháp tốt biến việc khó thành việc dễ, cho gần như tất cả mọi người, chứ không riêng ai.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: một thiết bị làm được hai việc, vừa quay động cơ vừa phát điện, giúp hệ thống gọn và tiết kiệm.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Bộ đề điện được chào bán đầu tiên trên xe hãng nào?",Q("Bộ đề điện đầu tiên trên xe hãng nào?"),1.8),
 L("Cadillac, đời một chín một hai.",Q("Bộ đề điện đầu tiên trên xe hãng nào?","CADILLAC 1912"),0.5),
 L("Ai là kỹ sư thiết kế bộ đề điện đó?",Q("Ai thiết kế bộ đề điện?"),1.8),
 L("Charles Kettering.",Q("Ai thiết kế bộ đề điện?","CHARLES KETTERING"),0.5),
 L("Khi động cơ đã chạy, bộ đề còn làm thêm việc gì?",Q("Bộ đề còn làm thêm việc gì?"),1.8),
 L("Phát điện để nạp lại ắc quy.",Q("Bộ đề còn làm thêm việc gì?","PHÁT ĐIỆN NẠP ẮC QUY"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: ngày xưa nổ máy bằng tay quay, rất nguy hiểm.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: máy nổ ngược có thể làm tay quay giật lại rất mạnh.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: Kettering chế ra bộ đề điện cho hãng Cadillac.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: năm một chín một hai, Cadillac được chào bán kèm bộ đề điện.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: nổ máy dễ hơn, nên nhiều người hơn có thể lái xe.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Bạn có từng thấy xe nổ máy bằng tay quay ngoài đời không? Kể trong phần bình luận nhé.",("ask","Bạn từng thấy xe quay tay chưa?")),
 L("Gửi cho người thân mê xe. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
