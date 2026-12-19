ROOT=196.0; BPM=108
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
VO="Vôn vô"
OLD=("Dây ngang bụng: dễ trượt, dồn lực vào bụng","Dây chéo + khóa ở sườn: có thể hại nội tạng","Chưa đủ để đạt mục tiêu an toàn")
IDEA=("Dây ngang hông, neo thấp cạnh ghế","Dây chéo qua vai và ngực","Hai dây gặp nhau ở một khóa, hình chữ V")
LES=("Thấy vấn đề thật, đừng chỉ vá tạm","Thử nghiệm trước khi tung ra","Chia sẻ để cứu được nhiều người hơn")
SUM=("1958: đơn xin bằng sáng chế dây 3 điểm","1959: lên xe Volvo Amazon và PV 544","Mở bằng sáng chế cho mọi hãng xe","1963 vào Mỹ, 1967 cho hàng ghế sau","Ít nhất một triệu mạng sống (theo Volvo)")
SCENES=[
S("hook","","navy",[
 L("Có một phát minh cứu hàng trăm nghìn mạng người. Và hãng làm ra nó lại cho cả thế giới dùng miễn phí. Bạn đoán xem đó là gì?",B("PHÁT MINH","cho đi miễn phí"),0.4),
 L("Không phải túi khí, cũng chẳng phải phanh chống bó cứng. Nó chỉ là một dải vải, mà hầu như ai cũng thắt mỗi ngày.",B("MỘT DẢI VẢI","mà cứu cả triệu người")),
 L("Đó là dây an toàn ba điểm. Và câu chuyện của nó bắt đầu từ một vấn đề rất cụ thể.",("carshow","DÂY AN TOÀN 3 ĐIỂM"),0.5,"Đó là dây an toàn ba điểm. Và câu chuyện của nó bắt đầu từ một vấn đề rất cụ thể."),
]),
S("before","TRƯỚC KHI CÓ NÓ","cream",[
 L("Mình là Bíp. Hôm nay mình kể bạn nghe chuyện chiếc dây an toàn.",B("CHUYỆN CỦA","chiếc dây an toàn")),
 L("Thời đầu, nếu xe có dây an toàn, thì thường chỉ là loại hai điểm. Có loại chỉ vắt ngang bụng, có loại chỉ vắt chéo qua người.",("belt",1)),
 L("Theo trang của hãng Volvo Cars, loại dây hai điểm có khóa nằm ngang xương sườn.",("belt",2),0.3,"Theo trang của hãng Vôn vô Cars, loại dây hai điểm có khóa nằm ngang xương sườn."),
 L("Và khóa đó có thể làm tổn thương các cơ quan mềm, thay vì bảo vệ chúng.",V("VẤN ĐỀ",OLD,2,"x")),
 L("Từ năm một chín năm bảy, Volvo đã lắp sẵn các điểm neo cho dây hai điểm. Nhưng theo hãng, loại dây đó chưa có đủ tiềm năng để đạt mục tiêu an toàn.",("year","1957","Volvo lắp điểm neo dây 2 điểm"),0.3,"Từ năm một chín năm bảy, Vôn vô đã lắp sẵn các điểm neo cho dây hai điểm. Nhưng theo hãng, loại dây đó chưa có đủ tiềm năng để đạt mục tiêu an toàn."),
 L("Hãng xe Thụy Điển nhận ra: vá víu thôi thì chưa đủ.",B("VÁ VÍU","CHƯA ĐỦ"),0.5,"Hãng xe Thụy Điển nhận ra: vá víu thôi thì chưa đủ."),
]),
S("man","NGƯỜI ĐƯỢC GIAO VIỆC","navy",[
 L("Năm một chín năm tám, chủ tịch Volvo là ông Gunnar Engellau tuyển một kỹ sư an toàn.",("year","1958","Volvo tuyển kỹ sư an toàn"),0.3,"Năm một chín năm tám, chủ tịch Vôn vô là ông Gu na Eng ghê lao tuyển một kỹ sư an toàn."),
 L("Tên anh ấy là Nils Bohlin.",B("NILS BOHLIN","kỹ sư an toàn"),0.3,"Tên anh ấy là Nin Bô lin."),
 L("Trước đó, Bohlin làm ở hãng máy bay Saab từ năm một chín bốn hai, và phụ trách ghế phóng cho phi công từ năm một chín năm lăm.",("year","1942","Làm ở Saab, ghế phóng từ 1955"),0.3,"Trước đó, Bô lin làm ở hãng máy bay Xáp từ năm một chín bốn hai, và phụ trách ghế phóng cho phi công từ năm một chín năm lăm."),
 L("Nói cách khác, ông đã quen với một câu hỏi: làm sao giữ người ngồi yên an toàn khi có va chạm mạnh?",B("CÂU HỎI","giữ người an toàn")),
 L("Theo Volvo Cars, một người thân của ông chủ tịch cũng mất trong một vụ tai nạn, một phần vì hạn chế của dây hai điểm.",("warn","VÌ SAO ÔNG CHỦ TỊCH QUYẾT TÂM"),0.5,"Theo Vôn vô Cars, một người thân của ông chủ tịch cũng mất trong một vụ tai nạn, một phần vì hạn chế của dây hai điểm."),
]),
S("idea","Ý TƯỞNG CỦA BOHLIN","green",[
 L("Vậy Bohlin nghĩ ra điều gì?",B("Ý TƯỞNG","của Bohlin"),0.3,"Vậy Bô lin nghĩ ra điều gì?"),
 L("Ông kết hợp hai dây thành một. Một dây ngang hông, một dây chéo qua vai và ngực.",V("Ý TƯỞNG",IDEA,2)),
 L("Cả hai neo thấp ở cạnh ghế, và gặp nhau ở một khóa duy nhất.",V("Ý TƯỞNG",IDEA,3)),
 L("Theo Volvo, hình dạng dây như một chữ V, với đỉnh chữ V hướng xuống sàn xe.",("belt",3),0.3,"Theo Vôn vô, hình dạng dây như một chữ V, với đỉnh chữ V hướng xuống sàn xe."),
 L("Lực khi va chạm nhờ vậy được chia ra hông và ngực, hai chỗ cơ thể chịu được tốt hơn bụng.",B("CHIA LỰC","hông và ngực")),
 L("Điều hay là nó vẫn rất đơn giản. Một tay thắt vào là xong.",B("ĐƠN GIẢN","MỘT TAY LÀ XONG"),0.5),
]),
S("compare","SO SÁNH NHANH","cream",[
 L("Để dễ hình dung, mình so sánh ba kiểu dây.",B("3 KIỂU DÂY","so sánh nhanh")),
 L("Kiểu thứ nhất: chỉ dây ngang bụng. Lực dồn vào bụng, người dễ gập về phía trước.",("belt",1)),
 L("Kiểu thứ hai: dây chéo với khóa nằm ngang sườn. Theo Vôn vô Cars, khóa này có thể gây hại cho cơ quan mềm.",("belt",2)),
 L("Kiểu thứ ba: dây ba điểm của Bô lin. Dây ngang ở hông, dây chéo qua vai, khóa đặt thấp.",("belt",3)),
 L("Khác biệt nằm ở chỗ dây đặt ở đâu, chứ không phải ở chỗ dây dày hơn hay chắc hơn.",B("KHÁC Ở CHỖ","DÂY ĐẶT Ở ĐÂU"),0.5),
]),
S("test","THỬ TRƯỚC KHI RA MẮT","navy",[
 L("Nhưng một ý tưởng hay chưa phải là xong.",B("CHƯA XONG","mới là bắt đầu")),
 L("Volvo cho chạy thử xe trượt và thử va chạm với những loại dây có sẵn trên thị trường.",("warn","XE TRƯỢT + THỬ VA CHẠM"),0.3,"Vôn vô cho chạy thử xe trượt và thử va chạm với những loại dây có sẵn trên thị trường."),
 L("Kết quả theo hãng cho biết: dây ba điểm bảo vệ tốt nhất.",B("DÂY 3 ĐIỂM","bảo vệ tốt nhất")),
 L("Cũng trong năm một chín năm tám, ông nộp đơn xin cấp bằng sáng chế cho thiết kế này.",("year","1958","Nộp đơn xin bằng sáng chế")),
 L("Bài học nhỏ ở đây: thử thật, đo thật, rồi mới tin.",B("THỬ THẬT","ĐO THẬT"),0.5),
]),
S("launch","RA MẮT NĂM 1959","sky",[
 L("Năm một chín năm chín, dây an toàn ba điểm xuất hiện trên xe.",("year","1959","Dây 3 điểm ra mắt")),
 L("Đó là hai mẫu Volvo Amazon và Volvo PV năm bốn bốn, bán ở các thị trường Bắc Âu.",("carshow","VOLVO AMAZON + PV 544",None,True),0.3,"Đó là hai mẫu Vôn vô A ma dôn và Vôn vô P V năm bốn bốn, bán ở các thị trường Bắc Âu."),
 L("Theo Volvo Cars, đây là hãng xe đầu tiên đưa dây an toàn vào làm trang bị tiêu chuẩn.",B("HÃNG ĐẦU TIÊN","trang bị tiêu chuẩn"),0.3,"Theo Vôn vô Cars, đây là hãng xe đầu tiên đưa dây an toàn vào làm trang bị tiêu chuẩn."),
 L("Nghĩa là không phải trả thêm tiền, cũng không phải tự đi lắp.",B("KHÔNG TRẢ THÊM","không tự lắp"),0.5),
]),
S("gift","QUYẾT ĐỊNH BẤT NGỜ","red",[
 L("Và đây là phần mình thấy thú vị nhất. Điều gì xảy ra với bằng sáng chế?",B("BẰNG SÁNG CHẾ","thì sao?")),
 L("Một hãng thường giữ bằng sáng chế để đối thủ phải trả tiền, hoặc không được dùng.",("warn","THƯỜNG THÌ: GIỮ RIÊNG")),
 L("Nhưng theo Volvo Cars, hãng lập tức cho mọi hãng xe khác được dùng bằng sáng chế của Bohlin.",B("AI CŨNG ĐƯỢC DÙNG","ngay lập tức"),0.3,"Nhưng theo Vôn vô Cars, hãng lập tức cho mọi hãng xe khác được dùng bằng sáng chế của Bô lin."),
 L("Trang lịch sử của Volvo Group viết rằng nó gần như được tặng cho cả ngành, không đòi trả tiền hay yêu sách gì.",("warn","TẶNG CẢ NGÀNH, KHÔNG THU PHÍ"),0.3,"Trang lịch sử của Vôn vô Group viết rằng nó gần như được tặng cho cả ngành, không đòi trả tiền hay yêu sách gì."),
 L("Lý do dễ hiểu: một chiếc dây an toàn chỉ cứu được người khi nó nằm trên thật nhiều xe.",B("CÀNG NHIỀU XE","CÀNG NHIỀU NGƯỜI SỐNG")),
 L("Đôi khi, chia sẻ lại là cách tạo ra tác động lớn nhất.",B("CHIA SẺ","TẠO TÁC ĐỘNG"),0.5),
]),
S("spread","LAN RA THẾ GIỚI","green",[
 L("Sau khi ra mắt, dây ba điểm đi dần ra khỏi Bắc Âu.",B("LAN RA","khắp nơi")),
 L("Năm một chín sáu ba, Volvo đưa dây ba điểm vào thị trường Mỹ.",("year","1963","Vào thị trường Mỹ"),0.3,"Năm một chín sáu ba, Vôn vô đưa dây ba điểm vào thị trường Mỹ."),
 L("Đến năm một chín sáu bảy, hãng cũng thuyết phục người mua dùng dây ba điểm cho cả hàng ghế sau.",("year","1967","Dây cho hàng ghế sau"),0.3,"Đến năm một chín sáu bảy, hãng cũng thuyết phục người mua dùng dây ba điểm cho cả hàng ghế sau."),
 L("Nghĩa là dây an toàn không chỉ dành cho người lái, mà cho mọi người ngồi trên xe.",B("MỌI NGƯỜI","trên xe"),0.5),
]),
S("lives","CON SỐ","navy",[
 L("Vậy dây ba điểm đã cứu được bao nhiêu người?",B("CỨU ĐƯỢC","BAO NHIÊU NGƯỜI?")),
 L("Hai nguồn của Volvo nói hơi khác nhau, nên mình đọc cả hai.",("two","VOLVO CARS (2009)","VOLVO GROUP","HÀNG TRĂM NGHÌN","≥ 1 TRIỆU"),0.3,"Hai nguồn của Vôn vô nói hơi khác nhau, nên mình đọc cả hai."),
 L("Thông cáo năm hai nghìn không trăm linh chín của Volvo Cars viết: đã cứu hàng trăm nghìn mạng sống.",("stat","HÀNG TRĂM NGHÌN","mạng sống (thông cáo 2009)"),0.3,"Thông cáo năm hai nghìn không trăm linh chín của Vôn vô Cars viết: đã cứu hàng trăm nghìn mạng sống."),
 L("Còn trang lịch sử của Volvo Group nói phát minh được ghi nhận đã cứu ít nhất một triệu mạng sống trên thế giới.",("stat","≥ 1 TRIỆU","mạng sống (theo Volvo Group)"),0.3,"Còn trang lịch sử của Vôn vô Group nói phát minh được ghi nhận đã cứu ít nhất một triệu mạng sống trên thế giới."),
 L("Dù con số nào, đây cũng là một trong những phát minh có ích nhất của ngành xe.",B("CỨU RẤT","NHIỀU NGƯỜI"),0.3),
 L("Và nhắc lại: những con số này là do chính hãng công bố.",("warn","SỐ LIỆU DO VOLVO CÔNG BỐ"),0.5,"Và nhắc lại: những con số này là do chính hãng Vôn vô công bố."),
]),
S("award","ĐƯỢC CÔNG NHẬN","cream",[
 L("Năm một chín tám lăm, Cơ quan đăng ký bằng sáng chế của Đức xếp nó vào tám bằng sáng chế có ý nghĩa nhất cho nhân loại trong một trăm năm.",("year","1985","Top 8 bằng sáng chế trong 100 năm")),
 L("Theo Volvo Cars, đó là giai đoạn từ năm một tám tám lăm đến một chín tám lăm.",B("100 NĂM","1885 – 1985"),0.3,"Theo Vôn vô Cars, đó là giai đoạn từ năm một tám tám lăm đến một chín tám lăm."),
 L("Một chi tiết nhỏ, mà được xếp cạnh những phát minh lớn của loài người.",B("NHỎ MÀ","TO"),0.5),
]),
S("why","THẮT SAO CHO ĐÚNG","cream",[
 L("Vậy khi ngồi vào xe, mình nên nhớ điều gì từ câu chuyện này?",B("NHỚ GÌ","KHI NGỒI VÀO XE?")),
 L("Thiết kế gốc là dây ngang đặt thấp ở hông, và dây chéo qua vai, ngực.",("belt",3),0.3),
 L("Nên đừng để dây ngang trượt lên bụng, và đừng luồn dây chéo ra sau lưng.",("warn","DÂY NGANG THẤP Ở HÔNG"),0.3),
 L("Câu chuyện này còn nhắc một điều: thiết bị an toàn chỉ có tác dụng khi được dùng. Một phát minh tuyệt vời mà nằm yên trên ghế thì cũng không cứu được ai.",B("PHẢI DÙNG","THÌ MỚI CỨU")),
 L("Và nó không chỉ dành cho người lái. Người ngồi ghế phụ, người ngồi hàng sau, ai cũng cần.",B("AI CŨNG CẦN","kể cả hàng ghế sau")),
 L("Khóa vào cho khít, rồi mới lăn bánh. Chỉ mất vài giây.",B("VÀI GIÂY","ĐỂ AN TOÀN"),0.5),
]),
S("lesson","3 BÀI HỌC","navy",[
 L("Gỡ chuyện xe cộ ra, câu chuyện này có ba bài học.",B("3 BÀI HỌC","cho mọi người")),
 L("Một: thấy vấn đề thật, đừng chỉ vá tạm.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: thử nghiệm trước khi tung ra. Con số trả lời tốt hơn cảm giác.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: chia sẻ một ý tưởng tốt có thể cứu được nhiều người hơn là giữ nó cho riêng mình.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Ai thiết kế dây an toàn ba điểm?",Q("Ai thiết kế dây 3 điểm?"),1.6),
 L("Kỹ sư Nils Bohlin của hãng Volvo.",Q("Ai thiết kế dây 3 điểm?","NILS BOHLIN"),0.5,"Kỹ sư Nin Bô lin của hãng Vôn vô."),
 L("Dây ba điểm ra mắt trên xe năm nào?",Q("Dây 3 điểm ra mắt năm nào?"),1.6),
 L("Năm một chín năm chín.",Q("Dây 3 điểm ra mắt năm nào?","1959"),0.5),
 L("Volvo làm gì với bằng sáng chế?",Q("Volvo làm gì với bằng sáng chế?"),1.6,"Vôn vô làm gì với bằng sáng chế?"),
 L("Cho các hãng xe khác dùng.",Q("Volvo làm gì với bằng sáng chế?","CHO CẢ NGÀNH DÙNG"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, câu chuyện dây an toàn ba điểm gói trong năm ý.",B("5 Ý","cần nhớ")),
 L("Một: đơn xin bằng sáng chế năm một chín năm tám, ra mắt trên xe năm một chín năm chín.",V("NHỚ NHÉ",SUM,2)),
 L("Hai: Volvo cho mọi hãng xe dùng bằng sáng chế.",V("NHỚ NHÉ",SUM,3)),
 L("Ba: năm một chín sáu ba vào Mỹ, năm một chín sáu bảy lên hàng ghế sau.",V("NHỚ NHÉ",SUM,4)),
 L("Bốn: theo Volvo, đã cứu ít nhất một triệu mạng sống.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Lần tới lên xe, hãy thắt dây an toàn nhé. Bạn có hay thắt dây khi ngồi ghế sau không? Kể trong phần bình luận.",("ask","Bạn có thắt dây ghế sau?")),
 L("Gửi cho người hay đi xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
