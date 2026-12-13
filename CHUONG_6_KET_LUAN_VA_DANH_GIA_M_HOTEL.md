# Chương 6. KẾT LUẬN VÀ ĐÁNH GIÁ

Chương cuối này nhìn lại toàn bộ quá trình phân tích, thiết kế, cấu hình, lập trình tùy biến và kiểm thử hệ thống Hoạch định Nguồn lực Doanh nghiệp cho chuỗi Khách Sạn M trên nền tảng Odoo 19 phiên bản cộng đồng, từ đó rút ra những nhận xét tổng quan và đánh giá trung thực về những kết quả nhóm đã làm được cũng như những điểm còn hạn chế. Đồng thời, chương cũng tổng hợp các yếu tố then chốt tạo nên thành công của một dự án ERP, đúc kết các bài học kinh nghiệm thực tiễn và đề xuất định hướng phát triển, mở rộng hệ thống trong tương lai.

## 6.1. Ưu điểm của đồ án

### a. Tính toàn vẹn và thử nghiệm dữ liệu trên quy mô đa chi nhánh sát thực tế

Đồ án không chỉ dừng lại ở mức xây dựng mô hình thử nghiệm đơn giản với vài bản ghi rời rạc, mà đã thiết lập được một bộ cơ sở dữ liệu vận hành hoàn chỉnh cho chuỗi gồm 02 cơ sở lưu trú độc lập về kho hàng và sổ sách kế toán trên cùng một hệ thống: Khách Sạn M (Cơ sở 1 - Gia Lai) với 13 phòng và M-Hotel Vũng Tàu Resort (Cơ sở 2 - Vũng Tàu) với 18 phòng, tổng cộng 31 phòng thuộc 6 hạng phòng chuẩn (Phòng đơn, Phòng đôi, Phòng ba giường, Phòng tập thể, Phòng gia đình và Căn hộ áp mái).

Toàn bộ dữ liệu gốc và dữ liệu giao dịch đều được rà soát, chuẩn hóa chặt chẽ với 69 đối tác (khách lưu trú và nhà cung cấp), 27 sản phẩm và dịch vụ đang hoạt động phù hợp với mô hình khách sạn không có bộ phận bếp (gồm 12 mặt hàng minibar đóng gói sẵn, 7 vật tư tiêu hao buồng phòng, 5 dịch vụ thuê ngoài hoặc đồ uống tại quầy và 3 khoản phụ thu đền bù), 23 trang thiết bị phòng gắn mã định danh và số sê-ri theo từng phòng, 150 đơn đặt phòng (trong đó 146 đơn hợp lệ được tổng hợp lên báo cáo công suất) cùng 5 hóa đơn công nợ nhà cung cấp. Hệ thống đã được kiểm chứng qua 20 kịch bản kiểm thử đơn vị tự động đạt tỷ lệ thông qua 100%, 20 tài khoản nhân sự đăng nhập hợp lệ theo phân quyền và 16 kịch bản kiểm thử chấp nhận người dùng trên 14 quy trình nghiệp vụ.

### b. Xây dựng thành công chuỗi vận hành tự động khép kín liên phân hệ

Đồ án đã giải quyết hiệu quả tính liên kết dữ liệu xuyên suốt giữa các bộ phận – giá trị cốt lõi của một hệ thống ERP – giúp thông tin nghiệp vụ không bị rời rạc mà vận hành liền mạch theo ba luồng công việc chính:

- Luồng tiền sảnh, lưu trú và tài chính: Nhân viên lễ tân tra cứu phòng trống bằng công cụ tìm phòng nhanh có bộ lọc chống trùng lịch theo ngày và giờ, khởi tạo đơn đặt phòng kèm áp dụng tự động biểu giá mùa vụ theo chi nhánh, thực hiện nhận phòng, ghi nhận dịch vụ phát sinh và minibar trong lúc lưu trú, thực hiện trả phòng, tự động khởi tạo hóa đơn khách hàng có khấu trừ tiền đặt cọc và đối chiếu thu tiền mặt hoặc chuyển khoản ngân hàng.
- Luồng hậu cần buồng phòng, kho vật tư và kỹ thuật bảo trì: Ngay khi lễ tân hoàn tất thao tác trả phòng, hệ thống tự động tạo nhiệm vụ dọn buồng phòng ở mức ưu tiên khẩn cấp và chuyển trạng thái phòng sang cần dọn dẹp. Khi nhân viên buồng phòng xác nhận hoàn thành dọn phòng, hệ thống tự động đối chiếu bảng định mức theo hạng phòng và chi nhánh để ghi nhận vật tư tiêu hao và lưu vết trên nhật ký trao đổi của phiếu. Trường hợp phát hiện hư hỏng, nhân viên lập biên bản sự cố để khóa phòng sang trạng thái bảo trì và chuyển thẳng yêu cầu sửa chữa sang bộ phận kỹ thuật, song song với lịch bảo dưỡng định kỳ trang thiết bị.
- Luồng cung ứng, kho vận, công nợ phải trả và báo cáo quản trị: Từ yêu cầu báo giá đến đơn mua hàng, phiếu nhập kho tại từng cơ sở, kiểm kê điều chỉnh tồn kho và đối soát hóa đơn công nợ nhà cung cấp, toàn bộ số liệu lưu trú và doanh thu của hai chi nhánh được tự động hợp nhất lên báo cáo quản trị dưới dạng bảng xoay và biểu đồ trực quan.

### c. Chuẩn hóa phân quyền bảo mật bốn lớp và hạ tầng đóng gói sẵn sàng cao

Hệ thống xây dựng cơ chế kiểm soát truy cập theo vai trò gồm bốn lớp bảo vệ cho sáu nhóm bộ phận (Ban Giám Đốc, Bộ phận Lễ tân, Bộ phận Buồng phòng, Bộ phận Kỹ thuật và Bảo trì, Bộ phận Kho và Mua hàng, Bộ phận Tài chính – Kế toán), cô lập chính xác đến từng ứng dụng, danh mục chức năng, quyền thêm sửa xóa, khóa quyền chỉnh sửa giá phòng gốc và phân tách dữ liệu theo chi nhánh. Bên cạnh đó, hệ thống tích hợp cơ chế nhật ký kiểm toán ba tầng cùng kiến trúc đóng gói tách biệt máy chủ ứng dụng, cơ sở dữ liệu chính, cơ sở dữ liệu dự phòng nóng đồng bộ thời gian thực, cổng bảo mật HTTPS và lịch sao lưu tự động hằng ngày kèm mã kiểm tra toàn vẹn dữ liệu.

### d. Triển khai đầy đủ các phân hệ và 14 quy trình nghiệp vụ cốt lõi cho chuỗi khách sạn

Đồ án đã phân tích, thiết kế sơ đồ quy trình và triển khai thực tế trọn vẹn 14 quy trình nghiệp vụ tương ứng với hoạt động vận hành của chuỗi Khách Sạn M trên các phân hệ chuyên biệt kết hợp với các phân hệ chuẩn của Odoo 19:

- Quy trình đặt phòng
- Quy trình nhận phòng
- Quy trình ghi nhận dịch vụ phát sinh và minibar trong lúc lưu trú
- Quy trình trả phòng
- Quy trình lập hóa đơn và thu tiền khách hàng
- Quy trình điều phối dọn buồng phòng
- Quy trình xử lý sự cố buồng phòng
- Quy trình bảo dưỡng định kỳ thiết bị
- Quy trình quản lý định mức vật tư tiêu hao buồng phòng
- Quy trình mua hàng tiếp tế vật tư
- Quy trình nhập kho vật tư
- Quy trình kiểm kê kho vật tư
- Quy trình quản lý công nợ nhà cung cấp
- Quy trình lập báo cáo quản trị

## 6.2. Nhược điểm và hạn chế

### a. Hạn chế về tự động hóa thanh toán điện tử và đối soát ngân hàng trực tiếp

Mặc dù quy trình lập hóa đơn và thu tiền khách hàng đã hỗ trợ ghi nhận thanh toán bằng tiền mặt hoặc chuyển khoản ngân hàng và tự động khấu trừ tiền đặt cọc, hệ thống hiện chưa tích hợp cổng thanh toán trực tuyến (như VNPay, MoMo hoặc mã VietQR động) trên cổng đặt phòng trực tuyến của website, cũng như chưa kết nối giao diện lập trình ứng dụng trực tiếp với ngân hàng để tự động đối chiếu sao kê. Nguyên nhân là do giới hạn của môi trường đồ án không có tài khoản doanh nghiệp và môi trường thử nghiệm ngân hàng thực tế, dẫn đến lễ tân và kế toán vẫn phải xác nhận giao dịch chuyển khoản thủ công.

### b. Chưa tích hợp đồng bộ kênh bán phòng trực tuyến và thiết bị phần cứng tại quầy

Website đặt phòng đã cho phép khách hàng tra cứu hạng phòng và gửi yêu cầu đặt phòng đồng bộ về phân hệ lễ tân. Tuy nhiên, hệ thống chưa xây dựng lớp kết nối đồng bộ hai chiều với các kênh đại lý du lịch trực tuyến phổ biến (như Booking.com, Agoda, Traveloka) để tự động đóng mở quỹ phòng theo thời gian thực. Đồng thời, khâu nhận phòng tại quầy chưa kết nối với đầu đọc căn cước công dân gắn chip hoặc hệ thống cấp thẻ từ khóa cửa phòng thông minh.

### c. Chưa tối ưu quy trình phê duyệt đa cấp và trừ kho kế toán tự động từ định mức buồng phòng

Hệ thống hiện tại cho phép nhân viên lễ tân xác nhận đơn đặt phòng, áp dụng biểu giá hoặc hủy đơn theo luồng nghiệp vụ phẳng, và bộ phận kho xác nhận đơn mua hàng theo quyền bộ phận mà chưa thiết lập quy trình phê duyệt đa cấp đối với các đơn hàng mua sắm giá trị lớn hoặc các trường hợp miễn giảm giá phòng vượt ngưỡng cho phép. Ngoài ra, khi hoàn tất dọn buồng phòng, hệ thống mới tự động ghi nhận nhật ký vật tư tiêu hao theo định mức phục vụ kiểm soát buồng phòng và đối soát, chưa tự động sinh đồng thời phiếu xuất kho kế toán để trừ trực tiếp tồn kho thực tế và ghi nhận giá vốn sau mỗi lượt dọn.

### d. Hạn chế về hệ thống báo cáo phân tích chuyên sâu và chỉ số ngành khách sạn

Do triển khai trên nền tảng Odoo 19 phiên bản cộng đồng, hệ thống không có sẵn các công cụ phân tích quản trị nâng cao và thiết kế bảng điều khiển kéo thả như phiên bản doanh nghiệp trả phí. Mặc dù nhóm đã tự phát triển phân hệ báo cáo quản trị hỗ trợ bảng xoay và biểu đồ theo chi nhánh và hạng phòng, hệ thống vẫn chưa tính toán và trực quan hóa đầy đủ các chỉ số đặc thù ngành khách sạn theo thời gian thực như giá phòng bình quân theo ngày, doanh thu trên mỗi phòng khả dụng, báo cáo tuổi nợ phải thu phải trả hay mô hình dự báo công suất và dòng tiền theo mùa.

## 6.3. Yếu tố thành công khi triển khai ERP

Qua quá trình làm việc nhóm, tìm hiểu các bài nghiên cứu khoa học uy tín trong và ngoài nước kết hợp với trải nghiệm triển khai thực tế hệ thống ERP trên nền tảng Odoo 19, nhóm nhận thấy rằng: triển khai ERP chưa bao giờ là một dự án thuần túy về công nghệ thông tin. Đây thực chất là một cuộc chuyển đổi toàn diện về quy trình vận hành và thói quen phối hợp trong tổ chức, nơi công nghệ đóng vai trò công cụ cụ thể hóa tư duy quản trị.

Từ trải nghiệm thực tế trong quá trình cấu hình các phân hệ, đối chiếu dữ liệu vận hành và tham khảo các kết quả nghiên cứu thực nghiệm, có thể khẳng định sáu yếu tố dưới đây đóng vai trò then chốt, quyết định mức độ thành công của toàn bộ hệ thống ERP:

**Bảng 6.1: Kết quả phân tích dữ liệu của nhóm tác giả đăng trên báo Kinh tế & Phát triển**

| TT | Yếu tố | Số biến quan sát | Mức độ quan trọng | Giá trị trung bình mẫu |
| :---: | :--- | :---: | :---: | :---: |
| 1 | Sự cam kết và hỗ trợ của lãnh đạo cấp cao | 4 | 0,234 | 4,0912 |
| 2 | Ban quản lý dự án | 5 | 0,158 | 4,1602 |
| 3 | Tái cấu trúc quy trình kinh doanh | 4 | 0,219 | 4,1699 |
| 4 | Sự phù hợp giữa phần mềm và phần cứng | 4 | 0,137 | 4,0856 |
| 5 | Nhà tư vấn triển khai | 5 | 0,150 | 4,0707 |
| 6 | Người sử dụng | 4 | 0,169 | 3,7307 |

### 6.3.1. Sự cam kết và hỗ trợ tuyệt đối từ lãnh đạo cấp cao

Từ số liệu thực nghiệm và quá trình triển khai cho thấy đây là yếu tố có mức độ quan trọng cao nhất. Khi áp dụng hệ thống ERP tại chuỗi Khách Sạn M, việc số hóa quy trình và minh bạch dữ liệu như khóa quyền chỉnh sửa giá phòng gốc của lễ tân, yêu cầu buồng phòng cập nhật trạng thái dọn dẹp tức thời hay ghi nhận nhật ký kiểm toán mọi lượt truy cập thông tin cá nhân khách hàng sẽ tác động trực tiếp đến thói quen cũ của các phòng ban. Nếu không có một Ban Giám Đốc quyết liệt đóng vai trò bệ đỡ chiến lược để thống nhất kỷ luật vận hành giữa hai cơ sở Gia Lai và Vũng Tàu, dự án rất dễ rơi vào trạng thái trì trệ hoặc bị né tránh sử dụng khi phát sinh xung đột nội bộ.

### 6.3.2. Năng lực điều phối của ban quản lý dự án

Đặc thù của dự án ERP là khối lượng công việc lớn và các phân hệ có sự phụ thuộc chéo chặt chẽ giữa tiền sảnh, buồng phòng, kỹ thuật, kho vận và kế toán. Việc phân chia dự án thành từng giai đoạn nhỏ theo mô hình quản trị linh hoạt, sử dụng ma trận phân công trách nhiệm rõ ràng cho từng thành viên, kiểm soát chặt phạm vi và tiến độ kiểm thử liên hoàn giúp ban quản lý dự án tránh được tình trạng chồng chéo nghiệp vụ, trễ hạn bàn giao hoặc phát sinh lỗi dây chuyền khi tích hợp các phân hệ.

### 6.3.3. Tái cấu trúc quy trình kinh doanh

Yếu tố có giá trị trung bình mẫu cao nhất phản ánh một sai lầm phổ biến cần tránh khi triển khai ERP là tư duy giữ nguyên quy trình thủ công rời rạc để đưa vào phần mềm. Hệ thống ERP được thiết kế dựa trên các chuẩn mực quản trị tối ưu đã được kiểm chứng. Do đó, khi xây dựng hệ thống cho Khách Sạn M, nhóm đã chủ động tái cấu trúc lại các luồng nghiệp vụ rườm rà ban đầu thành 14 quy trình chuẩn hóa theo hướng tập trung vào tương tác trên hệ thống, loại bỏ các bước trung gian thừa và thiết lập cơ chế chuyển giao tự động giữa các bộ phận để tương thích với chuẩn mực của Odoo.

### 6.3.4. Sự phù hợp về phần cứng và phần mềm

Phần mềm quản trị dù được thiết kế tối ưu đến đâu cũng không thể vận hành ổn định nếu thiếu hạ tầng phần cứng và môi trường triển khai tương thích. Khi dữ liệu đặt phòng, hóa đơn, nhật ký dọn phòng và kho vật tư tập trung vào một cơ sở dữ liệu duy nhất cho nhiều chi nhánh truy cập đồng thời, hệ thống máy chủ, bộ nhớ và đường truyền mạng phải đủ năng lực chịu tải. Việc lựa chọn kiến trúc đóng gói đồng bộ kết hợp cơ chế sao lưu và máy chủ dự phòng nóng giúp hệ thống vận hành ổn định, hạn chế nguy cơ nghẽn cổ chai hoặc mất mát dữ liệu khi sự cố xảy ra.

### 6.3.5. Sự hỗ trợ đến từ nhà tư vấn

Bên cạnh năng lực nội tại của doanh nghiệp, đội ngũ tư vấn chuyên môn đóng vai trò cầu nối giữa bài toán nghiệp vụ khách sạn và kiến trúc kỹ thuật của phần mềm ERP. Doanh nghiệp có thể nắm vững quy trình đón khách, buồng phòng nhưng chưa có kinh nghiệm chuẩn hóa dữ liệu hay mô hình hóa BPMN. Trong quá trình thực hiện đồ án, các góp ý chuyên môn từ giảng viên hướng dẫn về cách tách quy trình đơn lẻ theo đúng phân quyền phòng ban và hướng tiếp cận hệ thống đã giúp nhóm nhận diện đúng điểm nghẽn và chỉnh sửa kịp thời cấu trúc tài liệu lẫn phần mềm.

### 6.3.6. Yếu tố con người và quản trị sự thay đổi đối với người sử dụng cuối

Số liệu thực nghiệm tại Bảng 6.1 cho thấy người sử dụng có giá trị trung bình mẫu thấp nhất, phản ánh rõ tâm lý ngại thay đổi và sự chênh lệch về kỹ năng công nghệ giữa các bộ phận tác nghiệp trực tiếp như buồng phòng, kỹ thuật, thủ kho so với khối văn phòng. Dù hệ thống ERP có chặt chẽ đến đâu, nếu nhân viên không được đào tạo bài bản hoặc cảm thấy giao diện quá phức tạp dẫn đến thao tác sai lệch, toàn bộ chuỗi dữ liệu đầu ra sẽ mất độ chính xác. Vì vậy, công tác đào tạo và thiết kế giao diện thân thiện cho người dùng cuối phải được xem trọng ngang hàng với phát triển tính năng.

## 6.4. Bài học rút ra

### 6.4.1. Kinh nghiệm về quản lý sự thay đổi và thiết kế trải nghiệm người dùng

Bài học quan trọng nhất nhóm đúc kết được là triển khai ERP tại Khách Sạn M không chỉ là việc cài đặt phần mềm mà là thay đổi thói quen phối hợp giữa sáu phòng ban. Nếu mở toàn bộ giao diện quản trị mặc định cho mọi nhân viên, bộ phận buồng phòng hay kỹ thuật rất dễ thao tác nhầm do có quá nhiều chức năng không liên quan. Việc áp dụng cô lập giao diện theo từng vai trò bộ phận, Việt hóa đồng bộ toàn bộ màn hình vận hành và xây dựng sơ đồ phòng trực quan theo sáu trạng thái màu sắc giúp nhân viên tiếp cận nhanh chóng và tuân thủ kỷ luật cập nhật dữ liệu theo thời gian thực.

### 6.4.2. Tầm quan trọng của việc hiểu rõ luồng tích hợp dữ liệu và tài chính

Nhóm thấu hiểu sâu sắc rằng phân hệ tài chính và kế toán không hoạt động tách rời mà là điểm cuối tiếp nhận toàn bộ dòng chảy dữ liệu của khách sạn. Mọi sai sót ở khâu dữ liệu đầu vào như đơn giá phòng niêm yết, biểu giá mùa lễ, tiền đặt cọc, phụ thu minibar hay phân loại đúng đối tượng khách hàng và nhà cung cấp đều dẫn đến sai lệch dây chuyền trên hóa đơn khách hàng, hóa đơn phải trả và báo cáo doanh thu đa chi nhánh. Việc nắm vững luồng liên kết từ đặt phòng đến lưu trú, trả phòng và xuất hóa đơn giúp loại bỏ tình trạng thất thoát doanh thu minibar hoặc đối soát thủ công sai sót vào cuối ca trực.

### 6.4.3. Kinh nghiệm về làm sạch dữ liệu và kiểm thử thực tế

Qua quá trình kiểm thử chất lượng, nhóm rút ra bài học thực tế về tầm quan trọng của việc làm sạch dữ liệu gốc và duy trì kiểm thử tự động. Trong giai đoạn đầu, bộ dữ liệu mẫu từng tồn tại các mặt hàng dịch vụ nghỉ dưỡng xa xỉ và món tự nấu không phù hợp với khách sạn không có bếp, tên kho chi nhánh cũ chưa thống nhất, cũng như lỗi lệch múi giờ khi chặn trùng lịch giữa thuê theo đêm và thuê theo giờ. Nhờ tiến hành rà soát lại toàn bộ dữ liệu gốc, khắc phục triệt để các lỗi phát sinh và duy trì 20 kịch bản kiểm thử đơn vị tự động song song với 16 kịch bản kiểm thử nghiệp vụ, hệ thống đã đạt được độ ổn định và nhất quán cao trước khi bàn giao.

### 6.4.4. Bài học về am hiểu nghiệp vụ đặc thù ngành khách sạn đa chi nhánh

Am hiểu sâu sắc đặc thù kinh doanh lưu trú là yếu tố quyết định giúp nhóm tùy biến Odoo phù hợp với thực tế của Khách Sạn M thay vì áp dụng rập khuôn quy trình bán hàng thông thường. Khác với doanh nghiệp thương mại bán hàng hóa vật lý, sản phẩm của khách sạn là quỹ phòng có tính thời điểm với hai hình thức thuê đan xen theo đêm và theo giờ, đòi hỏi cơ chế kiểm tra chống trùng lịch chính xác theo khung giờ thực tế, gắn kết chặt chẽ với vòng đời sáu trạng thái buồng phòng và cơ chế tách bạch kho hàng, sổ sách kế toán giữa Cơ sở 1 (Gia Lai) với 13 phòng và Cơ sở 2 (Vũng Tàu) với 18 phòng.

### 6.4.5. Kinh nghiệm về quản trị dự án, đồng bộ tài liệu và phối hợp nhóm

Vận hành một dự án ERP gồm nhiều phân hệ tùy biến và tài liệu đặc tả đồ sộ đòi hỏi sự phối hợp kỷ luật giữa các vai trò quản lý dự án, phân tích nghiệp vụ, lập trình viên và kiểm thử chất lượng theo ma trận phân công công việc. Bài học lớn nhất của nhóm là phải giữ tính nhất quán tuyệt đối giữa tài liệu thiết kế quy trình, mã nguồn phần mềm và dữ liệu minh họa thực tế. Việc chủ động tái cấu trúc bộ quy trình khi phát hiện chồng chéo, quản lý phiên bản mã nguồn chặt chẽ và thực hiện sao lưu cơ sở dữ liệu trước mỗi đợt chỉnh sửa lớn giúp cả nhóm làm việc đồng bộ và tránh rủi ro mất dữ liệu.

### 6.4.6. Bài học từ tư duy hướng hệ thống và tự động hóa quy trình

Quá trình chuyển đổi cách mô hình hóa quy trình sang hướng tập trung vào hệ thống giúp nhóm nhận thức rõ giá trị của tự động hóa trong ERP. Khi các điểm chuyển giao giữa các bộ phận được phần mềm tự động kích hoạt—như trả phòng tự sinh phiếu dọn phòng, hoàn thành dọn phòng tự ghi nhận tiêu hao vật tư theo định mức, báo cáo sự cố tự khóa phòng sang bảo trì và chuyển yêu cầu sang kỹ thuật—độ trễ thông tin liên phòng ban được rút ngắn tối đa, giảm sai sót nhập liệu thủ công và nâng cao tốc độ xoay vòng phòng đón khách.

## 6.5. Định hướng phát triển tương lai

### 6.5.1. Phân tích các mô hình triển khai ERP

Khi đưa hệ thống quản trị chuỗi Khách Sạn M từ môi trường thử nghiệm đồ án sang vận hành thực tế tại Gia Lai và Vũng Tàu, doanh nghiệp có thể lựa chọn một trong ba mô hình triển khai hạ tầng phổ biến sau:

#### a. Mô hình điện toán đám mây (Cloud ERP)

Toàn bộ hệ thống ứng dụng Odoo 19, cơ sở dữ liệu và cổng bảo mật được triển khai trên hạ tầng máy chủ đám mây. Nhân viên lễ tân, buồng phòng, kỹ thuật tại cả hai cơ sở Gia Lai và Vũng Tàu, Ban Giám Đốc khi đi công tác cũng như khách hàng truy cập cổng đặt phòng trực tuyến đều kết nối qua Internet thông qua giao thức mã hóa an toàn.

Ưu điểm:

- Đáp ứng trọn vẹn mô hình đa chi nhánh thời gian thực: dữ liệu đặt phòng, trạng thái phòng và doanh thu của hai cơ sở được hợp nhất tức thời trên một cơ sở dữ liệu duy nhất, giúp website đặt phòng hoạt động liên tục và ngăn chặn trùng lịch tuyệt đối.
- Chi phí đầu tư phần cứng ban đầu thấp, không cần bố trí phòng máy chủ hay đội ngũ kỹ thuật viên trực phần cứng tại từng khách sạn, đồng thời dễ dàng nâng cấp cấu hình vào mùa cao điểm du lịch.

Nhược điểm:

- Phụ thuộc vào sự ổn định của đường truyền Internet tại hai cơ sở; nếu xảy ra sự cố mất kết nối mạng mà không có đường truyền dự phòng, hoạt động nhận phòng và thanh toán tại quầy lễ tân sẽ bị ảnh hưởng.

#### b. Mô hình máy chủ cục bộ (On-premise)

Toàn bộ mã nguồn và cơ sở dữ liệu được cài đặt trên máy chủ vật lý đặt ngay tại trụ sở chính của khách sạn hoặc đặt riêng lẻ tại từng chi nhánh.

Ưu điểm:

- Doanh nghiệp làm chủ hoàn toàn hạ tầng lưu trữ dữ liệu nội bộ; các thiết bị trong mạng nội bộ tại cơ sở đặt máy chủ vẫn có thể thao tác bình thường ngay cả khi mất kết nối Internet ra bên ngoài.

Nhược điểm:

- Nếu chỉ đặt một máy chủ tại Gia Lai thì chi nhánh Vũng Tàu vẫn phải kết nối từ xa qua Internet; ngược lại nếu đặt hai máy chủ độc lập ở hai nơi thì không thể hợp nhất báo cáo và kiểm soát đặt phòng đa chi nhánh theo thời gian thực.
- Chi phí đầu tư thiết bị ban đầu cao (máy chủ, bộ lưu điện, hệ thống làm mát, thiết bị an ninh mạng) và tốn nguồn lực bảo trì phần cứng định kỳ.

#### c. Mô hình kết hợp (Hybrid)

Kết hợp giữa máy chủ trung tâm đặt trên đám mây để quản lý dữ liệu hợp nhất toàn chuỗi, kế toán, website đặt phòng và các trạm máy chủ đệm cục bộ đặt tại từng cơ sở để xử lý nghiệp vụ khi mất mạng rồi đồng bộ dữ liệu trở lại khi có kết nối.

Ưu điểm:

- Duy trì được hoạt động tác nghiệp tại quầy khi đường truyền Internet gặp sự cố cục bộ, đồng thời vẫn tổng hợp được dữ liệu về văn phòng trung tâm sau khi đồng bộ lại.

Nhược điểm:

- Kiến trúc triển khai phức tạp nhất trong ba mô hình, đòi hỏi đội ngũ kỹ thuật chuyên sâu để thiết lập và giám sát cơ chế đồng bộ.
- Tiềm ẩn nguy cơ xung đột dữ liệu đặt phòng nếu khách hàng đặt phòng trực tuyến trên máy chủ đám mây trùng với thời điểm lễ tân nhận khách ngoại tuyến tại cơ sở khi chưa kịp đồng bộ.

### 6.5.2. Đề xuất và giải thích lý do lựa chọn mô hình triển khai

Đề xuất: Nhóm đề xuất lựa chọn mô hình điện toán đám mây (Cloud ERP) để triển khai chính thức hệ thống quản trị cho chuỗi Khách Sạn M.

Lý do lựa chọn:

- Điều kiện hạ tầng viễn thông thuận lợi: Cả Khách Sạn M tại Gia Lai và M-Hotel Vũng Tàu Resort đều tọa lạc tại khu vực đô thị trên đất liền có hạ tầng cáp quang băng thông rộng và sóng di động 4G/5G rất ổn định, dễ dàng thiết lập đường truyền dự phòng với chi phí hợp lý.
- Đảm bảo tính nhất quán đa chi nhánh và chống trùng lịch: Hoạt động chuỗi khách sạn đòi hỏi cập nhật trạng thái phòng và quỹ phòng trống theo thời gian thực giữa quầy lễ tân hai cơ sở, Ban Giám Đốc và cổng đặt phòng trực tuyến trên website. Mô hình đám mây đáp ứng hoàn hảo yêu cầu đồng bộ tức thời này mà không phát sinh xung đột dữ liệu như mô hình kết hợp.
- Tận dụng kiến trúc sẵn có và tối ưu chi phí vận hành: Hệ thống hiện tại đã được đóng gói hoàn chỉnh theo kiến trúc tách biệt máy chủ ứng dụng, cơ sở dữ liệu chính và cơ sở dữ liệu dự phòng nóng cùng kịch bản sao lưu tự động, có thể đưa thẳng lên máy chủ đám mây tại Việt Nam với chi phí đầu tư hợp lý cho quy mô khách sạn vừa và nhỏ.

### 6.5.3. Tư vấn hạ tầng

Để đảm bảo hệ thống điện toán đám mây vận hành ổn định liên tục và khắc phục triệt để rủi ro phụ thuộc vào kết nối Internet, kiến trúc hạ tầng đề xuất cho hai cơ sở tập trung vào các thành phần sau:

#### a. Hạ tầng mạng tại từng cơ sở khách sạn

Đường truyền Internet chính: Trang bị đường truyền cáp quang doanh nghiệp tốc độ cao có địa chỉ IP ổn định tại cả hai cơ sở Gia Lai và Vũng Tàu để đảm bảo mọi thao tác nghiệp vụ diễn ra mượt mà theo thời gian thực.

Đường truyền dự phòng: Lắp đặt bộ định tuyến thông minh hỗ trợ tính năng tự động chuyển mạch dự phòng hai đường truyền kết hợp bộ thu phát sóng 4G/5G sử dụng SIM dữ liệu doanh nghiệp. Khi đường truyền cáp quang chính gặp sự cố đứt cáp hoặc bảo trì, hệ thống mạng tự động chuyển sang đường truyền 4G/5G trong vài giây, bảo đảm quầy lễ tân không bị gián đoạn thủ tục nhận phòng, trả phòng và xuất hóa đơn.

Hệ thống mạng nội bộ: Triển khai mạng nội bộ kết hợp hệ thống phát Wi-Fi chuẩn doanh nghiệp phủ sóng đồng đều toàn bộ 3 tầng tại Gia Lai và 5 tầng tại Vũng Tàu, giúp nhân viên buồng phòng và bộ phận kỹ thuật cập nhật trạng thái dọn dẹp, báo cáo sự cố ngay trên điện thoại hoặc máy tính bảng tại từng phòng.

#### b. Hạ tầng máy chủ và an toàn vận hành

Lựa chọn cụm máy chủ đám mây đặt tại trung tâm dữ liệu trong nước nhằm giảm thiểu độ trễ truy cập, tách biệt máy chủ cơ sở dữ liệu chính và máy chủ dự phòng nóng đồng bộ dữ liệu liên tục. Áp dụng mã hóa đường truyền HTTPS với chứng chỉ bảo mật hợp lệ, kích hoạt bắt buộc xác thực hai yếu tố cho tài khoản Ban Giám Đốc và Kế toán, đồng thời duy trì sao lưu tự động hằng ngày lưu trữ bản sao sang kho lưu trữ đám mây độc lập theo quy tắc an toàn ba bản sao và trang bị bộ lưu điện cho thiết bị mạng tại quầy lễ tân.

## 6.6. Mở rộng tính năng

### 6.6.1. Tự động hóa quy trình nâng cao và tích hợp thiết bị thông minh

#### 6.6.1.1. Khái niệm và cơ chế hoạt động trên Odoo 19

Trong hệ thống Odoo 19, tính năng hành động tự động và tác vụ định kỳ cho phép thiết lập các quy tắc xử lý liên phân hệ mà không cần thao tác thủ công của nhân viên. Cơ chế này vận hành dựa trên việc theo dõi sự thay đổi trạng thái của một đối tượng nghiệp vụ hoặc khi hệ thống đạt đến một mốc thời gian định sẵn; ngay khi điều kiện ràng buộc được thỏa mãn, hệ thống lập tức thực thi chuỗi hành động như cập nhật dữ liệu, khởi tạo chứng từ liên quan ở phân hệ khác, gửi thông báo hoặc giao tiếp hai chiều với dịch vụ bên ngoài thông qua giao diện lập trình ứng dụng.

#### 6.6.1.2. Kịch bản ứng dụng mở rộng tại chuỗi Khách Sạn M

- Kịch bản tự động hóa đặt phòng trực tuyến kết hợp thanh toán VietQR động: Khi khách hàng hoàn tất biểu mẫu đặt phòng trên cổng website, hệ thống tạo đơn đặt phòng ở trạng thái dự thảo và tự động gọi cổng thanh toán để sinh mã VietQR động tương ứng với khoản tiền đặt cọc. Ngay khi khách hàng quét mã chuyển khoản thành công, tín hiệu phản hồi từ ngân hàng kích hoạt chuỗi hành động tự động trên Odoo: ghi nhận thanh toán tiền cọc vào đơn, chuyển trạng thái đơn sang đã xác nhận để giữ phòng chống trùng lịch, đồng thời tự động gửi email hoặc tin nhắn xác nhận kèm mã nhận phòng cho khách hàng.
- Kịch bản tự động nhắc lịch bảo dưỡng định kỳ và tích hợp khóa từ thông minh: Hệ thống thiết lập tác vụ chạy định kỳ hằng ngày để rà soát hồ sơ trang thiết bị tại hai cơ sở; khi thiết bị đến hạn chu kỳ bảo dưỡng, hệ thống tự động sinh phiếu bảo dưỡng phòng ngừa gửi tới bộ phận kỹ thuật. Song song đó, khi lễ tân thực hiện nhận phòng trên phần mềm, hệ thống tự động gửi lệnh sang bộ mã hóa khóa từ để cấp quyền mở cửa đúng với thời gian lưu trú của khách và tự động vô hiệu hóa thẻ khóa ngay khi khách hoàn tất thủ tục trả phòng.

#### 6.6.1.3. Giá trị thực tiễn của giải pháp

Giải pháp giúp rút ngắn thời gian xác nhận đặt cọc trực tuyến và làm thủ tục nhận phòng tại quầy từ vài phút xuống chỉ còn vài giây, triệt tiêu hoàn toàn sai sót kiểm tra chuyển khoản thủ công, ngăn ngừa rủi ro khách ở quá giờ chưa gia hạn hoặc bỏ sót lịch bảo dưỡng thiết bị phòng định kỳ.

### 6.6.2. Ứng dụng báo cáo thông minh (Business Intelligence)

#### 6.6.2.1. Hạn chế của báo cáo mặc định và sự cần thiết tích hợp báo cáo thông minh

Mặc dù phân hệ báo cáo quản trị hiện tại đã hỗ trợ tốt việc tổng hợp doanh thu và lượt thuê phòng qua bảng xoay và biểu đồ trên Odoo 19 cộng đồng, cấu trúc báo cáo mặc định vẫn chủ yếu dừng lại ở mức thống kê tác nghiệp từng phân hệ riêng lẻ. Để Ban Giám Đốc chuỗi Khách Sạn M có cái nhìn toàn diện giữa doanh thu lưu trú, chi phí vật tư tiêu hao buồng phòng, chi phí sửa chữa tài sản và các yếu tố thị trường bên ngoài, việc thiết lập luồng trích xuất, chuyển đổi và nạp dữ liệu từ cơ sở dữ liệu dự phòng sang các nền tảng phân tích chuyên sâu như Microsoft Power BI hoặc Apache Superset là bước nâng cấp rất cần thiết.

#### 6.6.2.2. Đề xuất thiết kế bảng điều khiển quản trị hiệu quả khai thác và lợi nhuận đa chi nhánh

Hệ thống báo cáo thông minh đề xuất tổng hợp dữ liệu từ bốn nhóm nguồn thông tin chính:

- Dữ liệu công suất và doanh thu đặt phòng: Tự động tính toán các chỉ số quản trị cốt lõi của ngành khách sạn gồm tỷ lệ lấp đầy phòng, giá phòng bình quân theo ngày và doanh thu trên mỗi phòng khả dụng, phân tách chi tiết hiệu quả giữa hình thức thuê theo đêm và thuê theo giờ tại Cơ sở Gia Lai và Cơ sở Vũng Tàu.
- Dữ liệu chi phí vật tư tiêu hao và bảo trì thiết bị: Tổng hợp chi phí vật tư buồng phòng tiêu hao theo từng hạng phòng, từng lượt dọn dẹp và chi phí sửa chữa trang thiết bị theo từng phòng, từ đó tính ra chi phí vận hành trung bình trên mỗi phòng bán được.
- Dữ liệu tài chính và công nợ: Tổng hợp biên lợi nhuận gộp theo từng cơ sở, theo dõi dòng tiền thực thu theo phương thức thanh toán và trực quan hóa báo cáo tuổi nợ phải thu, phải trả.
- Dữ liệu ngoại vi về mùa vụ, lễ hội và thời tiết: Kết hợp dữ liệu thời tiết khu vực biển Vũng Tàu, khu vực Tây Nguyên và lịch kỳ nghỉ lễ để phân tích mức độ tác động của điều kiện tự nhiên và mùa du lịch tới tỷ lệ hủy phòng cũng như nhu cầu thuê phòng theo giờ và theo đêm.

#### 6.6.2.3. Giá trị hỗ trợ ra quyết định đối với quản lý cấp cao

Bảng điều khiển quản trị thông minh giúp Ban Giám Đốc chuyển đổi từ phương thức theo dõi báo cáo tổng hợp thụ động sang quản trị doanh thu chủ động: dễ dàng nhận biết hạng phòng nào mang lại biên lợi nhuận cao nhất tại từng cơ sở để kịp thời điều chỉnh biểu giá theo mùa, phát hiện sớm các phòng có chi phí bảo trì tăng cao bất thường để lên kế hoạch thay mới thiết bị và kiểm soát chặt chẽ định mức tiêu hao vật tư giữa các ca trực.

### 6.6.3. Ứng dụng dữ liệu lớn và trí tuệ nhân tạo để tối ưu tiếp thị và chăm sóc khách hàng

#### 6.6.3.1. Cơ chế thu thập dữ liệu đa kênh

Để gia tăng công suất phòng vào mùa thấp điểm và giảm dần sự phụ thuộc vào hoa hồng của các kênh trung gian, hệ thống ERP có thể mở rộng tích hợp kiến trúc thu thập dữ liệu đa kênh từ ba nguồn cốt lõi:

- Cổng đặt phòng trực tuyến trên website và các kênh đại lý du lịch trực tuyến: Ghi nhận hành vi tìm kiếm hạng phòng, khung thời gian quan tâm, tỷ lệ chuyển đổi đặt phòng và tỷ lệ hủy đơn thông qua kết nối đồng bộ dữ liệu hai chiều.
- Dữ liệu đánh giá và phản hồi trực tuyến: Thu thập nhận xét văn bản và điểm đánh giá của khách hàng trên Google Maps, TripAdvisor và các trang đặt phòng, ứng dụng kỹ thuật phân tích sắc thái cảm xúc để tự động nhận diện mức độ hài lòng về vệ sinh buồng phòng, thái độ phục vụ của lễ tân và chất lượng trang thiết bị.
- Lịch sử lưu trú và tiêu dùng nội bộ trên hệ thống ERP: Lưu trữ tập trung tần suất quay lại, thói quen thuê phòng theo đêm hoặc theo giờ, mức chi tiêu dịch vụ phát sinh, minibar và chi nhánh ưu tiên lựa chọn vào hồ sơ duy nhất của từng khách hàng.

#### 6.6.3.2. Tự động hóa chiến dịch tiếp thị theo phân cụm khách hàng và định giá động

Từ tập dữ liệu tổng hợp, hệ thống ứng dụng mô hình phân tích hành vi khách hàng kết hợp thuật toán phân cụm để tự động phân nhóm khách hàng theo mức độ gắn bó, giá trị chi tiêu và mục đích lưu trú. Khi một khách hàng được xếp vào phân khúc cụ thể, phân hệ tiếp thị tự động sẽ kích hoạt kịch bản chăm sóc hoặc bán thêm phù hợp. Song song đó, dữ liệu tỷ lệ lấp đầy phòng thực tế được đưa vào mô hình gợi ý định giá động giúp tối ưu hóa giá bán phòng theo từng ngày trong tuần và mùa cao điểm.

#### 6.6.3.3. Kịch bản ứng dụng minh họa và giá trị thực tiễn tại chuỗi Khách Sạn M

- Phân cụm khách công tác và khách lưu trú ngắn hạn tại Cơ sở 1 (Gia Lai): Kết quả phân tích dữ liệu cho thấy nhóm khách này thường quay lại vào các ngày giữa tuần, ưu tiên phòng đơn hoặc thuê theo giờ và thường xuyên sử dụng dịch vụ giặt ủi, đồ uống tại quầy. Hệ thống tự động phân loại họ vào nhóm khách hàng thân thiết khu vực Gia Lai và gửi mã ưu đãi đặt phòng trực tiếp qua website kèm quyền lợi nhận phòng nhanh nhằm khuyến khích đặt trực tiếp và giữ chân khách hàng.
- Phân cụm khách gia đình và nhóm du lịch nghỉ dưỡng tại Cơ sở 2 (Vũng Tàu): Ngược lại, dữ liệu cho thấy khách hàng tại Vũng Tàu thường đi theo nhóm gia đình vào cuối tuần hoặc dịp lễ, ưu tiên hạng phòng gia đình hoặc căn hộ áp mái và có nhu cầu sử dụng dịch vụ đưa đón, đồ uống minibar cao. Trước ngày nhận phòng 48 giờ, hệ thống tự động gửi thư điện tử cá nhân hóa đề xuất nâng cấp hạng phòng hoặc đặt trước gói tiện ích gia đình, giúp tối đa hóa giá trị trung bình trên mỗi đơn đặt phòng và nâng cao tỷ lệ khách quay lại cho toàn chuỗi Khách Sạn M.
