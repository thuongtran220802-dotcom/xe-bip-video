ROOT=196.0; BPM=112
TOPIC="tui-khi"
REP={"NHTSA":"en ếch ti ét ây","IIHS":"ai ai ếch ét","Takata":"Ta ka ta","SlashGear":"Sờ lát Gia"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
TIPS=("Luôn thắt dây an toàn, túi khí chỉ hỗ trợ","Ngực cách tâm vô lăng ít nhất 25 cm","Trẻ nhỏ ngồi ghế sau, đúng ghế trẻ em","Không gác tay chân lên chỗ túi khí")
LES=("Hệ thống tốt phải phản ứng nhanh hơn tai nạn","Hai lớp bảo vệ cùng nhau mạnh hơn từng lớp","Một thiết bị an toàn chỉ tốt khi dùng đúng cách")
SUM=("Cả vụ va chạm chỉ khoảng 0,2 giây","Túi khí bung trong khoảng 10 đến 30 mili giây","Dây an toàn + túi khí: giảm 61% nguy cơ tử vong","Ngồi cách vô lăng ít nhất 25 cm","Trẻ nhỏ ngồi ghế sau, đúng ghế trẻ em")
SCENES=[
S("hook","","navy",[
 L("Khi xe va chạm, túi khí bung ra nhanh hơn cả một cái chớp mắt. Nhưng làm sao nó biết phải bung, và bung vào lúc nào?",B("TÚI KHÍ","BUNG NHANH CỠ NÀO?"),0.4),
 L("Câu trả lời nằm trong khoảng vài chục phần nghìn giây.",B("VÀI CHỤC","PHẦN NGHÌN GIÂY"),0.4),
 L("Và có một sự thật nhiều người không biết: túi khí chỉ phát huy hết tác dụng khi bạn thắt dây an toàn.",("warn","CẦN CẢ DÂY AN TOÀN"),0.4),
 L("Mình là Bíp. Hôm nay mình kể về túi khí, từ cách nó hoạt động tới cách ngồi cho đúng.",B("TÚI KHÍ","HOẠT ĐỘNG THẾ NÀO?"),0.5),
]),
S("sense","NÓ BIẾT BUNG LÚC NÀO?","cream",[
 L("Trước hết, túi khí nằm ở đâu? Túi khí phía trước nằm gấp gọn trong vô lăng, và trong bảng táp lô phía hành khách.",("airbag",0),0.3),
 L("Bình thường nó hoàn toàn im lặng. Nó chỉ làm việc khi cảm biến báo có va chạm đủ mạnh.",B("CẢM BIẾN","BÁO VA CHẠM"),0.3),
 L("Cảm biến đo mức giảm tốc đột ngột của xe. Nếu vụ va chạm đủ nghiêm trọng, bộ điều khiển sẽ gửi tín hiệu.",B("ĐO GIẢM TỐC","ĐỘT NGỘT"),0.3),
 L("Một dòng điện kích hoạt bộ phận tạo khí, và khí nitơ tràn nhanh vào chiếc túi bằng vải nylon.",B("KHÍ NITƠ","TRÀN VÀO TÚI"),0.3),
 L("Túi căng lên ngay trước mặt bạn, làm đệm đỡ cho đầu và ngực.",("airbag",1),0.5),
]),
S("ms","NHANH CỠ NÀO?","navy",[
 L("Vậy nhanh cỡ nào? Theo trang SlashGear, cả một vụ va chạm kéo dài khoảng hai trăm mili giây, tức khoảng không phẩy hai giây.",("ms",),0.3),
 L("Trong khoảng đó, hệ thống chỉ cần chừng mười đến ba mươi mili giây để nhận biết và bung túi.",("stat","10–30","MILI GIÂY ĐỂ NHẬN BIẾT VÀ BUNG"),0.3),
 L("Một mili giây là một phần nghìn của giây. Bạn chưa kịp chớp mắt thì túi đã bung xong.",B("1 MILI GIÂY","= 1/1000 GIÂY"),0.3),
 L("Túi khí bên hông còn nhanh hơn: theo viện IIHS, chúng thường bung trong mười đến hai mươi mili giây đầu của một vụ va chạm bên.",("stat","10–20","MILI GIÂY: TÚI KHÍ BÊN HÔNG"),0.3),
 L("Vì sao phải nhanh vậy? Vì người ngồi trong xe tiến về phía trước rất nhanh khi xe dừng đột ngột. Túi phải sẵn sàng trước khi đầu chạm vô lăng.",B("PHẢI SẴN SÀNG","TRƯỚC KHI ĐẦU CHẠM"),0.5),
]),
S("when","KHI NÀO NÓ BUNG","sky",[
 L("Nhiều người nghĩ cứ va nhẹ là túi khí bung. Thực ra không phải vậy.",B("VA NHẸ","KHÔNG PHẢI BUNG"),0.3),
 L("Theo IIHS, túi khí phía trước thường bung ở tốc độ va chạm khoảng mười sáu đến mười chín ki lô mét một giờ với người không thắt dây.",("stat","16–19","KM/H: NGƯỜI KHÔNG THẮT DÂY"),0.3),
 L("Còn với người có thắt dây, ngưỡng cao hơn, khoảng hai mươi sáu ki lô mét một giờ.",("stat","~26","KM/H: NGƯỜI ĐÃ THẮT DÂY"),0.3),
 L("Vì sao có ngưỡng? Vì khi đã thắt dây, dây an toàn đã giữ được người trong các va chạm nhẹ, nên không cần bung túi.",B("DÂY ĐÃ ĐỠ","NÊN KHÔNG CẦN TÚI"),0.3),
 L("Túi khí bên hông có ngưỡng riêng: từ khoảng mười ba ki lô mét một giờ khi đâm vào cột hoặc cây, và khoảng hai chín khi bị xe khác tông ngang.",B("TÚI KHÍ BÊN","NGƯỠNG RIÊNG"),0.3),
 L("Đó là con số theo IIHS, mỗi mẫu xe có thể khác một chút.",("warn","MỖI XE CÓ THỂ KHÁC"),0.5),
]),
S("belt","TÚI KHÍ VÀ DÂY AN TOÀN","green",[
 L("Bây giờ tới phần quan trọng nhất của video: túi khí và dây an toàn đi cùng nhau.",B("TÚI KHÍ","+ DÂY AN TOÀN")),
 L("Túi khí là bộ phận hỗ trợ. Nó không thay thế dây an toàn.",("warn","TÚI KHÍ KHÔNG THAY DÂY"),0.3),
 L("Theo số liệu NHTSA mà IIHS dẫn lại, trong va chạm trực diện, chỉ có túi khí thì giảm nguy cơ tử vong khoảng ba mươi bốn phần trăm.",("pct",),0.3),
 L("Chỉ có dây an toàn thì giảm khoảng năm mươi phần trăm.",None,0.3),
 L("Và dùng cả hai thì giảm khoảng sáu mươi mốt phần trăm.",("stat","61%","GIẢM NGUY CƠ TỬ VONG","DÂY AN TOÀN + TÚI KHÍ"),0.3),
 L("Nói đơn giản: dây an toàn giữ bạn đúng chỗ, để túi khí làm đúng việc của nó.",("airbag",3),0.5),
]),
S("lives","CON SỐ ĐÁNG NHỚ","navy",[
 L("Túi khí phía trước được yêu cầu trên xe mới ở Mỹ từ đời xe năm một chín chín chín.",("year","1999","Bắt buộc ở Mỹ (xe con, xe tải nhẹ)"),0.3),
 L("Theo NHTSA, túi khí phía trước đã cứu sống khoảng bảy mươi nghìn người tính tới năm hai nghìn không trăm mười chín.",("stat","70059","NGƯỜI ĐƯỢC CỨU (ĐẾN 2019)","Theo NHTSA, qua IIHS"),0.3),
 L("Riêng năm hai nghìn không trăm mười chín, con số được ước tính là bốn nghìn ba trăm ba mươi người.",("stat","4330","NGƯỜI ĐƯỢC CỨU TRONG 2019"),0.3),
 L("Đó là những con số lớn. Nhưng nó chỉ có ý nghĩa khi mọi người dùng đúng cách.",("warn","DÙNG ĐÚNG MỚI CÓ TÁC DỤNG"),0.5),
]),
S("how","NGỒI CHO ĐÚNG","red",[
 L("Vì túi khí bung rất mạnh và rất nhanh, cách ngồi quyết định bạn được bảo vệ hay bị thương.",B("CÁCH NGỒI","QUYẾT ĐỊNH TẤT CẢ")),
 L("Theo IIHS, người lái nên ngồi sao cho ngực cách tâm vô lăng ít nhất mười inch, tức khoảng hai mươi lăm xăng ti mét.",("airbag",2),0.3),
 L("Người thấp có thể ngả lưng ghế nhẹ ra sau, và cũng không nên gác tay chân lên chỗ túi khí.",B("KHÔNG GÁC","TAY CHÂN LÊN"),0.3),
 L("IIHS cũng khuyên tránh dùng bọc ghế hoặc phụ kiện táp lô không chính hãng che chỗ túi khí.",("warn","TRÁNH PHỤ KIỆN CHE TÚI KHÍ"),0.3),
 L("Với bà bầu, cũng giữ bụng cách vô lăng ít nhất mười inch.",B("BÀ BẦU","BỤNG CÁCH 25 CM"),0.5),
]),
S("kids","VỚI TRẺ NHỎ","red",[
 L("Phần này đặc biệt quan trọng với gia đình có con nhỏ.",B("TRẺ NHỎ","CẦN CHÚ Ý")),
 L("IIHS khuyên trẻ nhỏ ngồi ở ghế sau. Nếu bắt buộc ngồi ghế trước, hãy lùi ghế ra xa nhất có thể và thắt dây đúng cách.",("two","GHẾ TRƯỚC","GHẾ SAU","LÙI XA, THẮT DÂY","ƯU TIÊN"),0.3),
 L("Em bé trong ghế quay lưng về phía sau tuyệt đối không được đặt ở ghế trước, nơi có túi khí hoạt động.",("warn","GHẾ BÉ QUAY LƯNG: KHÔNG ĐỂ GHẾ TRƯỚC"),0.3),
 L("Theo NHTSA, qua IIHS, hơn hai trăm chín mươi ca tử vong do túi khí bung trong va chạm chậm từ năm một chín chín không đến hai nghìn không trăm lẻ tám. Phần lớn là trẻ em chưa thắt dây, hoặc ở ghế quay lưng.",B("PHẦN LỚN","LÀ TRẺ KHÔNG THẮT DÂY"),0.5),
]),
S("recall","KIỂM TRA TRIỆU HỒI","navy",[
 L("Còn một điều đáng biết. Túi khí cũng có thể có lỗi.",B("TÚI KHÍ","CŨNG CÓ THỂ LỖI")),
 L("Theo IIHS, tính tới năm hai nghìn không trăm hai mươi hai, khoảng sáu mươi bảy triệu xe ở Mỹ bị triệu hồi vì bộ bơm hơi túi khí của hãng Takata.",("stat","67 TRIỆU","XE BỊ TRIỆU HỒI (MỸ, ĐẾN 2022)"),0.3),
 L("IIHS ghi nhận hai mươi ba ca tử vong được xác nhận ở Mỹ.",("stat","23","CA TỬ VONG ĐƯỢC XÁC NHẬN (MỸ)"),0.3),
 L("Bài học cho người đi xe: nếu hãng gửi thông báo triệu hồi, hãy đưa xe tới hãng để sửa, đừng bỏ qua.",("warn","CÓ THƯ TRIỆU HỒI: ĐI SỬA NGAY"),0.5),
]),
S("tips","4 ĐIỀU NHỚ","green",[
 L("Vậy, bốn điều nên nhớ mỗi khi lên xe.",B("4 ĐIỀU","NÊN NHỚ")),
 L("Một: luôn thắt dây an toàn, vì túi khí chỉ là phần hỗ trợ.",V("NHỚ NHÉ",TIPS,1,"ok")),
 L("Hai: ngồi cách tâm vô lăng ít nhất hai mươi lăm xăng ti mét.",V("NHỚ NHÉ",TIPS,2,"ok")),
 L("Ba: trẻ nhỏ ngồi ghế sau, và dùng đúng ghế trẻ em.",V("NHỚ NHÉ",TIPS,3,"ok")),
 L("Bốn: không gác tay chân lên chỗ túi khí.",V("NHỚ NHÉ",TIPS,4,"ok"),0.4),
 L("Mỗi xe một khác, nên đọc sách hướng dẫn của xe mình.",("warn","ĐỌC SÁCH HƯỚNG DẪN XE"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Gỡ chuyện xe cộ ra, túi khí để lại ba bài học.",B("3 BÀI HỌC","TỪ TÚI KHÍ")),
 L("Một: hệ thống an toàn tốt phải phản ứng nhanh hơn chính tai nạn.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: hai lớp bảo vệ đi cùng nhau mạnh hơn từng lớp riêng.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: một thiết bị an toàn chỉ tốt khi ta dùng đúng cách.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Cả một vụ va chạm kéo dài khoảng bao lâu?",Q("Cả vụ va chạm kéo dài bao lâu?"),1.8),
 L("Khoảng hai trăm mili giây, tức không phẩy hai giây.",Q("Cả vụ va chạm kéo dài bao lâu?","~200 MILI GIÂY"),0.5),
 L("Dây an toàn cộng túi khí giảm khoảng bao nhiêu phần trăm nguy cơ tử vong?",Q("Dây + túi khí giảm bao nhiêu % nguy cơ?"),1.8),
 L("Khoảng sáu mươi mốt phần trăm.",Q("Dây + túi khí giảm bao nhiêu % nguy cơ?","KHOẢNG 61%"),0.5),
 L("Người lái nên ngồi cách tâm vô lăng ít nhất bao xa?",Q("Ngực cách tâm vô lăng ít nhất bao xa?"),1.8),
 L("Ít nhất khoảng hai mươi lăm xăng ti mét.",Q("Ngực cách tâm vô lăng ít nhất bao xa?","25 CM (10 INCH)"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: cả vụ va chạm chỉ khoảng không phẩy hai giây.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: túi khí bung trong khoảng mười đến ba mươi mili giây.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: dây an toàn cộng túi khí giảm khoảng sáu mươi mốt phần trăm nguy cơ tử vong.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: ngồi cách vô lăng ít nhất hai mươi lăm xăng ti mét.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: trẻ nhỏ ngồi ghế sau, đúng ghế trẻ em.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Xe bạn có mấy túi khí? Kể trong phần bình luận nhé.",("ask","Xe bạn có mấy túi khí?")),
 L("Gửi cho người thân hay đi xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
