ROOT=185.0; BPM=112
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
SPOTS=("Vạch sơn đường","Nắp cống kim loại","Bùn đất","Lá cây ướt")
HAB=("Thốc ga lúc đường ướt","Phanh gấp bằng một tay","Bám đuôi xe lớn","Cố qua vũng nước","Chạy sát lề cống")
SUM=("Mưa mới xuống: giảm tốc","Giữ khoảng cách xa hơn","Phanh sớm, cả hai phanh, nhẹ tay","Tránh vạch sơn, nắp cống","Không bám đuôi xe tải","Đèn chiếu gần, lốp còn gai")
SCENES=[
S("hook","","navy",[
 L("Trời vừa mới đổ mưa, vì sao nhiều người ngã xe ngay những phút đầu tiên?",("rain","TRỜI VỪA MƯA..."),0.4),
 L("Đường nhựa nhìn vẫn y như cũ. Nhưng lúc này nó đang trơn hơn bạn nghĩ rất nhiều.",("wet",0)),
 L("Video này gom lại những điều đơn giản nhất để bạn đi xe máy ngày mưa an toàn hơn.",B("ĐI MƯA","AN TOÀN HƠN"),0.5),
]),
S("why","VÌ SAO MƯA ĐẦU TRƠN NHẤT","navy",[
 L("Mình là Bíp. Trước hết, hãy hiểu đường trơn từ đâu ra.",B("ĐƯỜNG TRƠN","từ đâu ra?")),
 L("Những ngày nắng, mặt đường tích đầy bụi, dầu mỡ rơi từ xe và đủ thứ chất bẩn.",("wet",0)),
 L("Gặp những giọt mưa đầu tiên, tất cả hòa vào nước và tạo thành một lớp màng mỏng trơn trượt.",("wet",1)),
 L("Một bài báo của VnExpress nói rằng khoảng năm phút đầu kể từ lúc bắt đầu mưa là giai đoạn nguy hiểm nhất.",("clock",)),
 L("Mưa kéo dài thì nước cuốn bớt chất bẩn đi, đường đỡ trơn hơn một chút. Nhưng vẫn trơn hơn đường khô.",("wet",2)),
 L("Cho nên quy tắc đầu tiên: mưa vừa xuống, hãy giảm tốc ngay, đừng chờ ướt hết mới giảm.",B("MƯA XUỐNG","GIẢM TỐC NGAY"),0.5),
]),
S("prepare","TRƯỚC KHI RA KHỎI NHÀ","cream",[
 L("Phần lớn chuyện an toàn ngày mưa được quyết định từ trước khi bạn nổ máy.",B("TỪ TRƯỚC","khi nổ máy")),
 L("Xem dự báo thời tiết. Nếu có mưa, mang sẵn bộ áo mưa gọn, đừng chờ đến lúc ướt mới mua.",("warn","MANG SẴN ÁO MƯA")),
 L("Mặc áo mưa xong, kiểm tra vạt áo không rủ xuống gần bánh xe hay dây xích.",("warn","VẠT ÁO KHÔNG VƯỚNG BÁNH")),
 L("Cài quai mũ bảo hiểm chắc chắn. Mưa to rất dễ làm người ta lơ là mấy chuyện nhỏ này.",("warn","CÀI QUAI MŨ CHẶT")),
 L("Điện thoại thì cất kỹ, đừng vừa chạy vừa cầm xem bản đồ dưới mưa.",("warn","KHÔNG CẦM ĐIỆN THOẠI"),0.5),
]),
S("speed","TỐC ĐỘ VÀ KHOẢNG CÁCH","sky",[
 L("Đường trơn thì xe cần nhiều chỗ hơn để dừng lại. Vì vậy phải đi chậm hơn bình thường.",("rain","CHẬM LẠI MỘT NHỊP")),
 L("Một đoạn trong bài của Bảo Sơn khuyên: đường khô giữ khoảng cách ba giây, đi dưới mưa nên tăng lên ít nhất năm giây.",("gap",3)),
 L("Cách đo rất dễ. Chọn một cột điện bên đường. Khi xe trước đi qua, bạn đếm.",("gap",4)),
 L("Một, hai, ba, bốn, năm. Bạn mới tới cột thì khoảng cách là ổn.",("gap",5)),
 L("Đây là lời khuyên tham khảo từ báo chí, nhưng nguyên tắc thì ai cũng đồng ý: mưa thì phải xa hơn.",B("MƯA = XA HƠN","thêm khoảng cách"),0.5),
 L("Cũng đừng vì sợ ướt mà chạy vội. Báo Lào Cai viết rất đúng: đến chậm vài phút vẫn tốt hơn cố giữ tốc độ như lúc đường khô.",B("ĐẾN CHẬM","vẫn hơn đi vội"),0.5),
]),
S("brake","CÁCH PHANH TRÊN ĐƯỜNG ƯỚT","red",[
 L("Phần quan trọng nhất: cách bóp phanh.",B("PHANH","đúng cách")),
 L("Thứ nhất: phanh sớm hơn bình thường. Thấy tình huống từ xa thì nhả ga trước.",("brake",0)),
 L("Thứ hai: dùng cả hai phanh cùng lúc, bóp từ từ, tăng dần lực.",("brake",1)),
 L("Thứ ba: đừng bóp giật cục. Bóp gắt phanh trước làm bánh khóa, đầu xe có thể trượt đi.",("brake",2)),
 L("Phanh sau đạp gấp thì bánh sau trượt, đuôi xe văng ngang. Cả hai đều dễ ngã.",("brake",3)),
 L("Nếu trượt, giữ tay lái thẳng, nhả bớt phanh rồi bóp lại nhẹ nhàng hơn.",B("GIỮ THẲNG TAY LÁI","nhả phanh rồi bóp lại")),
 L("Xe số thì có thể nhả ga và về số thấp để động cơ giúp hãm bớt.",("warn","NHẢ GA TRƯỚC KHI PHANH"),0.5),
]),
S("curve","VÀO CUA NGÀY MƯA","green",[
 L("Cua là chỗ nhiều người ngã nhất khi trời mưa.",("curve",0)),
 L("Bí quyết: giảm tốc xong trước khi vào cua, đừng vừa nghiêng vừa phanh.",("curve",1)),
 L("Vào cua với tốc độ đều, không thốc ga ở giữa cua.",("curve",2)),
 L("Bánh xe chỉ có một phần bám đường. Phần đó dùng để nghiêng thì không còn dư để phanh gấp.",B("NGHIÊNG HOẶC PHANH","đừng làm cả hai"),0.5),
]),
S("spots","NHỮNG CHỖ TRƠN HƠN CẢ","cream",[
 L("Không phải chỗ nào trên mặt đường cũng trơn như nhau.",B("CHỖ TRƠN","hơn cả đường nhựa")),
 L("Theo báo Lào Cai: vạch sơn, nắp cống kim loại, bùn đất và lá cây ướt đều bám kém hơn mặt nhựa.",V("CHỖ DỄ TRƠN",SPOTS,4,"x")),
 L("Nếu bắt buộc phải đi qua, hãy giảm tốc trước khi tới đó.",("slip",0)),
 L("Giữ xe thẳng khi qua, và đừng vừa đi vừa bóp phanh mạnh.",("slip",1)),
 L("Nhìn xa vài chục mét, bạn sẽ có thời gian chọn đường, thay vì bị bất ngờ.",B("NHÌN XA","chọn đường sớm"),0.5),
]),
S("truck","ĐỪNG BÁM ĐUÔI XE TẢI","navy",[
 L("Nhiều người thích bám theo đuôi xe tải, xe khách cho đỡ gió, đỡ mưa.",("truck",0)),
 L("Thật ra đó là một thói quen xấu. Bánh xe lớn hất tung nước thành màn sương mù phía sau.",("truck",1)),
 L("Người đi sau có thể mất tầm nhìn trong chốc lát, mà xe tải phanh thì bạn chẳng có đường lùi.",("warn","MẤT TẦM NHÌN TRONG TÍCH TẮC")),
 L("Hãy giữ khoảng cách xa, và vượt khi thật sự an toàn thì mới vượt.",B("GIỮ XA","đừng bám đuôi"),0.5),
]),
S("puddle","VŨNG NƯỚC","sky",[
 L("Gặp vũng nước, đừng lao qua cho nhanh.",("puddle",0)),
 L("Dưới nước đục có thể là ổ gà, ổ voi, hoặc miệng cống mất nắp. Bạn không nhìn thấy gì cả.",("puddle",1)),
 L("Xe máy nhẹ, nên một cú xóc mạnh cũng đủ làm xe lệch hướng hoặc ngã.",("warn","XE NHẸ DỄ LỆCH LÁI")),
 L("Nước sâu còn có thể làm máy chết đột ngột giữa đường.",("puddle",2)),
 L("Nếu không biết sâu bao nhiêu, hãy chọn đường khác hoặc dừng lại chờ.",B("KHÔNG BIẾT SÂU","thì đừng liều"),0.5),
]),
S("see","NHÌN RÕ VÀ ĐƯỢC NHÌN THẤY","navy",[
 L("Trời mưa, tầm nhìn giảm. Cả bạn nhìn người khác và người khác nhìn bạn.",("rain","TẦM NHÌN GIẢM")),
 L("Hãy bật đèn, kể cả ban ngày. Đèn hậu và đèn xi nhan giúp xe sau biết bạn đang ở đâu.",("light",0)),
 L("Dùng đèn chiếu gần. Đèn pha chiếu xa trong mưa lớn bị hạt nước phản xạ, ánh sáng chói ngược vào mắt.",("light",1)),
 L("Mặc áo mưa màu sáng sẽ dễ nhìn thấy hơn màu tối. Kiểm tra áo mưa không vướng vào bánh xe.",("warn","ÁO MƯA SÁNG MÀU")),
 L("Nếu mưa quá lớn, tầm nhìn chỉ còn vài mét thì tấp vào chỗ an toàn, đừng đỗ giữa lòng đường.",B("MƯA QUÁ LỚN","tấp vào nơi an toàn"),0.5),
]),
S("tyre","LỐP: THỨ DUY NHẤT CHẠM ĐƯỜNG","green",[
 L("Cả chiếc xe chỉ có hai vệt nhỏ cỡ lòng bàn tay chạm xuống mặt đường. Đó là lốp.",("tread",0)),
 L("Bài báo có nhắc: lốp mòn quá mức thì rất dễ mất bám, nhất là khi mặt đường có nước.",("tread",1)),
 L("Gai lốp có nhiệm vụ rẽ nước ra hai bên, để cao su còn chạm được mặt đường.",("tread",2)),
 L("Trước mùa mưa, hãy nhìn lại lốp. Nếu gai đã mòn gần hết, đừng tiếc tiền thay.",B("KIỂM TRA LỐP","trước mùa mưa")),
 L("Áp suất thì theo tem hoặc sách hướng dẫn của xe, không phải theo cảm giác.",("warn","ĐO ÁP SUẤT THEO HÃNG"),0.5),
]),
S("prep","TRƯỚC KHI RA ĐƯỜNG","cream",[
 L("Ba thứ nên kiểm tra mỗi mùa mưa.",B("3 THỨ","kiểm tra")),
 L("Một là phanh. Má phanh còn dày, bóp phanh không bị lỏng.",("prep",0)),
 L("Hai là đèn. Đèn pha, đèn hậu, đèn xi nhan đều sáng.",("prep",1)),
 L("Ba là lốp. Gai còn rõ, đủ hơi.",("prep",2)),
 L("Mất mười phút kiểm tra, đáng hơn nhiều so với một lần ngã giữa mưa.",B("10 PHÚT","đáng giá"),0.5),
]),
S("flood","NƯỚC DÂNG CAO","red",[
 L("Mưa to kéo dài, nhiều tuyến đường biến thành sông nhỏ.",("puddle",0)),
 L("Theo báo Lào Cai, nước chảy xiết có thể làm xe lệch hướng ngay cả khi mực nước nhìn không sâu.",("warn","NƯỚC CHẢY XIẾT")),
 L("Nước còn che mất hố sâu, miệng cống, đoạn đường bị sụt. Bạn đi vào mới biết thì đã muộn.",("puddle",1)),
 L("Không nhìn thấy mặt đường, không biết nước sâu bao nhiêu, thì quay đầu hoặc chọn đường khác.",B("KHÔNG THẤY ĐƯỜNG","thì quay đầu")),
 L("Dắt xe qua đoạn nghi ngờ, thay vì ngồi trên xe vừa đi vừa cầu may.",("warn","DẮT XE QUA ĐOẠN NGHI NGỜ")),
 L("Về đến nhà, nhớ lau khô xe, kiểm tra phanh và đèn trước khi đi lần sau.",B("VỀ NHÀ","kiểm tra lại xe"),0.5),
]),
S("storm","KHI MƯA KÈM DÔNG GIÓ","navy",[
 L("Có những cơn mưa đến cùng sấm chớp và gió giật.",("rain","MƯA DÔNG")),
 L("Khi đó tầm nhìn có thể giảm mạnh chỉ trong vài phút, và xe nhẹ dễ bị gió đẩy lệch.",("warn","GIÓ GIẬT ĐẨY LỆCH XE")),
 L("Cách đúng là tìm một chỗ trú kiên cố, như mái hiên cửa hàng, bãi đỗ trong nhà hoặc trạm xăng.",B("TÌM CHỖ TRÚ","kiên cố")),
 L("Đỗ xe vào lề, tránh dừng giữa lòng đường hay ngay sát cua khuất tầm nhìn.",("warn","ĐỪNG ĐỖ GIỮA ĐƯỜNG")),
 L("Mất thêm nửa giờ chờ mưa tạnh vẫn rẻ hơn rất nhiều so với một chuyến đi cấp cứu.",B("CHỜ NỬA GIỜ","vẫn rẻ hơn"),0.5),
]),
S("habit","NĂM THÓI QUEN XẤU","red",[
 L("Điểm lại năm thói quen khiến người ta ngã nhiều nhất dưới mưa.",B("5 THÓI QUEN","cần bỏ")),
 L("Thốc ga lúc đường ướt, bánh sau dễ quay trơn.",V("THÓI QUEN XẤU",HAB,1,"x")),
 L("Phanh gấp chỉ bằng một tay, nhất là phanh trước.",V("THÓI QUEN XẤU",HAB,2,"x")),
 L("Bám đuôi xe lớn cho đỡ ướt.",V("THÓI QUEN XẤU",HAB,3,"x")),
 L("Cố lao qua vũng nước vì ngại chậm.",V("THÓI QUEN XẤU",HAB,4,"x")),
 L("Và chạy sát lề, nơi có nắp cống, lá cây, rác và nhiều thứ trơn nhất.",V("THÓI QUEN XẤU",HAB,5,"x")),
 L("Bỏ được từng thói quen, bạn đã an toàn hơn thấy rõ.",B("BỎ TỪNG CÁI","an toàn hơn"),0.5),
]),
S("myth","ĐÚNG HAY SAI?","sky",[
 L("Thử vài câu nhanh nhé.",B("ĐÚNG HAY SAI","3 câu")),
 L("Mưa nhỏ thì không cần giảm tốc. Đúng hay sai?",Q("Mưa nhỏ thì không cần giảm tốc?"),1.6),
 L("Sai. Mưa nhỏ lúc mới xuống lại là lúc đường trơn nhất.",Q("Mưa nhỏ thì không cần giảm tốc?","SAI"),0.5),
 L("Bóp thật mạnh phanh trước cho dừng nhanh. Đúng hay sai?",Q("Bóp mạnh phanh trước cho nhanh?"),1.6),
 L("Sai. Nên bóp cả hai phanh, từ từ, tăng dần.",Q("Bóp mạnh phanh trước cho nhanh?","SAI"),0.5),
 L("Bám đuôi xe tải để đỡ ướt. Đúng hay sai?",Q("Bám đuôi xe tải để đỡ ướt?"),1.6),
 L("Sai. Bạn sẽ bị nước hất và mất tầm nhìn.",Q("Bám đuôi xe tải để đỡ ướt?","SAI"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, sáu điều cần nhớ khi đi xe máy ngày mưa.",B("6 ĐIỀU","cần nhớ")),
 L("Mưa mới xuống thì giảm tốc. Giữ khoảng cách xa hơn.",V("NHỚ NHÉ",SUM,2)),
 L("Phanh sớm, dùng cả hai phanh, bóp nhẹ tay. Tránh vạch sơn và nắp cống.",V("NHỚ NHÉ",SUM,4)),
 L("Không bám đuôi xe tải. Bật đèn chiếu gần, và kiểm tra lốp.",V("NHỚ NHÉ",SUM,6),0.5),
 L("Bạn đã từng suýt trượt ngã vì trời mưa chưa? Kể cho mọi người nghe ở phần bình luận nhé.",("ask","Bạn từng suýt trượt chưa?")),
 L("Gửi cho người thân hay đi xe máy. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
