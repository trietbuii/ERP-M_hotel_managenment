# CHƯƠNG 4. AN NINH VÀ AN TOÀN THÔNG TIN TRÊN HỆ THỐNG ERP

Trong quá trình triển khai và vận hành hệ thống Hoạch định Nguồn lực Doanh nghiệp (ERP) **M-Hotel** cho chuỗi khách sạn gồm **Khách Sạn M (Cơ sở 1 - Gia Lai)** và **M-Hotel Vũng Tàu (Cơ sở 2 - Vũng Tàu)** trên nền tảng **Odoo 19 Community**, việc bảo đảm **tính bảo mật**, **tính toàn vẹn** và **tính sẵn sàng** của dữ liệu là yêu cầu bắt buộc. Do hệ thống xử lý đồng thời nhiều nhóm dữ liệu nhạy cảm như thông tin lưu trú cá nhân (số CCCD/Hộ chiếu, lịch sử lưu trú), bảng giá phòng niêm yết, chứng từ hóa đơn thu chi, tồn kho vật tư và nhật ký vận hành liên chi nhánh, nhóm thực hiện triển khai đồng bộ kiến trúc an ninh và an toàn thông tin dựa trên **4 trụ cột**: (1) Chính sách phân quyền truy cập đa tầng; (2) Chính sách quản trị mật khẩu và khóa phiên tự động; (3) Cơ chế vết kiểm toán đa lớp bất biến; và (4) Cơ chế sao lưu tự động, khôi phục sự cố và dự phòng nóng.

## 4.1. Chính sách phân quyền truy cập

Hệ thống M-Hotel ERP áp dụng mô hình **Kiểm soát truy cập dựa trên vai trò (RBAC)** kết hợp nguyên tắc **quyền hạn tối thiểu**. Mỗi nhân sự chỉ được cấp đúng quyền nghiệp vụ và phạm vi chi nhánh cần thiết cho vị trí công tác, cô lập hoàn toàn các phân hệ, chức năng và dữ liệu nhạy cảm của bộ phận khác.

Cơ chế kiểm soát truy cập trên hệ thống M-Hotel được thiết kế và cấu hình chặt chẽ qua **4 lớp bảo vệ**:

1. **Lớp 1 — Quyền truy cập phân hệ và chức năng (Access Rights)**:
   - Toàn bộ người dùng được phân loại theo nhóm đặc quyền riêng **Khách Sạn (M-Hotel)** gồm **6 vai trò bộ phận độc lập** ánh xạ trực tiếp từ cơ cấu tổ chức: **Ban Giám Đốc**, **Bộ phận Lễ tân**, **Bộ phận Buồng phòng**, **Bộ phận Kỹ thuật & Bảo trì**, **Bộ phận Kho & Mua hàng** và **Bộ phận Tài chính - Kế toán**.
   - Từng vai trò được giới hạn chi tiết theo 4 mức thao tác **Xem – Sửa – Tạo – Xóa** trên từng loại chứng từ nghiệp vụ (chỉ đọc, tạo và cập nhật chứng từ thuộc bộ phận mình, hoặc toàn quyền quản trị). Đặc biệt, **quyền xóa bỏ chứng từ tác nghiệp** (đơn đặt phòng, nhiệm vụ buồng phòng, biên bản sự cố, danh mục phòng và biểu giá) chỉ được cấp cho **Ban Giám Đốc**, ngăn chặn hành vi xóa dấu vết giao dịch từ cấp nhân viên. Bộ phận Tài chính - Kế toán được xem toàn bộ danh sách đơn đặt phòng dưới dạng **chỉ đọc** để đối soát doanh thu nhưng không được sửa hoặc tạo đơn thay quầy lễ tân.

2. **Lớp 2 — Cô lập thanh ứng dụng (App Switcher), Menu và Ngăn ngừa phình quyền**:
   - **Cô lập giao diện theo từng bộ phận:** Ngay khi đăng nhập, thanh chuyển đổi ứng dụng, danh mục menu và các nút bấm thao tác trên màn hình tự động ẩn/hiện đúng theo vai trò. Chỉ **Ban Giám Đốc / Quản trị viên** mới nhìn thấy ứng dụng *Cài đặt*, *Cấu Hình* và phân hệ *Phân Quyền & Nhân Sự*. Riêng phân hệ *Liên hệ* (nơi lưu thông tin CCCD/Hộ chiếu khách hàng) chỉ mở cho các bộ phận liên quan đến khách hàng/nhà cung cấp (*Lễ tân, Kho, Kế toán, Giám đốc*) và **ẩn hoàn toàn** khỏi Buồng phòng, Kỹ thuật nhằm bảo vệ dữ liệu cá nhân của khách lưu trú.
   - **Quản trị phân quyền trực quan & Chống tích lũy quyền thừa:** Hệ thống trang bị riêng phân hệ **Phân Quyền & Nhân Sự** (gồm *Ma Trận Phân Quyền Bộ Phận* và *Tài Khoản & Gán Quyền Nhân Sự*) cho phép Ban Giám Đốc theo dõi tập trung 10 nhóm quyền chức năng và điều chuyển nhân sự giữa các phòng ban. Khi một nhân viên được chuyển sang bộ phận mới, hệ thống **tự động thu hồi toàn bộ các nhóm quyền nghiệp vụ cũ** (như quyền Kế toán, Kho, Mua hàng, Bảo trì) trước khi gán quyền bộ phận mới, đồng thời chặn mọi tài khoản thông thường can thiệp vào quyền của Quản trị viên hệ thống.

3. **Lớp 3 — Quy tắc lọc dữ liệu đa chi nhánh (Record Rules)**:
   - Chuỗi khách sạn vận hành đồng thời **2 cơ sở** gồm **Khách Sạn M (Cơ sở 1 - Gia Lai, 13 phòng đang hoạt động)** và **M-Hotel Vũng Tàu (Cơ sở 2 - Vũng Tàu, 18 phòng đang hoạt động)**. Toàn bộ dữ liệu từ danh mục phòng, biểu giá, đơn đặt phòng, nhiệm vụ dọn phòng, sự cố, định mức vật tư đến báo cáo công suất/doanh thu đều được áp dụng quy tắc phân tách tự động theo chi nhánh.
   - Nhân sự tác nghiệp tại Cơ sở Gia Lai khi chỉ được cấp phạm vi **1 Chi nhánh cố định** sẽ hoàn toàn không nhìn thấy phòng, thông tin khách ở, kho hàng hay chứng từ của Cơ sở Vũng Tàu và ngược lại. Chỉ **Ban Giám Đốc** và **Bộ phận Tài chính - Kế toán** được cấp phạm vi **Liên chi nhánh (Đa cơ sở)** để chuyển đổi và đối soát số liệu hợp nhất toàn chuỗi.

4. **Lớp 4 — Khóa bảo vệ thông số gốc và Ủy quyền liên phòng ban có kiểm soát**:
   - **Khóa sửa giá phòng và cấu hình phòng gốc:** Mặc dù nhân viên Lễ tân, Buồng phòng và Kỹ thuật được phép cập nhật *trạng thái vận hành của phòng* (*Sẵn sàng, Đã đặt trước, Đang có khách, Cần dọn dẹp, Bảo trì, Khóa phòng*), hệ thống thiết lập lớp kiểm soát chặn cứng mọi thao tác sửa *Số phòng, Tầng, Hạng phòng, Cơ sở* và *Đơn giá niêm yết (theo đêm/giờ)* nếu người thực hiện không thuộc **Ban Giám Đốc**. Mọi hành vi cố tình sửa trái phép đều bị chặn và tự động ghi vết vào Nhật ký Kiểm toán.
   - **Ủy quyền có kiểm soát khi chuyển giao sự cố:** Khi Lễ tân hoặc Buồng phòng phát hiện hư hỏng và nhấn *Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)* từ biên bản sự cố, hệ thống tự động sinh phiếu bảo trì chuyển thẳng sang bộ phận Kỹ thuật mà không cần cấp thừa quyền quản trị thiết bị cho nhân viên buồng phòng hay lễ tân.

Dưới đây là ma trận cấu hình phân quyền cho 6 vai trò nhân sự cốt lõi đối với các phân hệ nghiệp vụ trên hệ thống M-Hotel ERP:

**Bảng 4.1: Ma trận cấu hình phân quyền theo từng vai trò bộ phận trên hệ thống M-Hotel ERP**

| Vai trò / Bộ phận *(Tài khoản mẫu)* | Sơ đồ & Cấu hình phòng | Đặt phòng & Khách hàng | Buồng phòng & Sự cố | Kỹ thuật & Bảo trì | Kho & Mua hàng | Tài chính, Báo cáo & Quản trị | Phạm vi Chi nhánh |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ban Giám Đốc**<br>*(`bangiamdoc` / `admin`)* | Toàn quyền (Xem, sửa cấu hình & giá niêm yết) | Toàn quyền | Toàn quyền | Toàn quyền | Toàn quyền | Toàn quyền Kế toán, Báo cáo, Nhật ký kiểm toán & Phân quyền | Liên chi nhánh (Gia Lai & Vũng Tàu) |
| **Bộ phận Lễ tân**<br>*(`bophanletan` / `letan`)* | Xem & đổi trạng thái phòng; **khóa sửa giá gốc** | Tạo/Sửa đặt phòng (không xóa); Quản lý hồ sơ khách (CCCD) | Chỉ gửi Báo cáo sự cố; **ẩn** Bảng dọn phòng | Không truy cập | Không truy cập | Lập & thu tiền Hóa đơn khách; **ẩn** Báo cáo quản trị & Cấu hình | 1 chi nhánh trực ca |
| **Bộ phận Buồng phòng**<br>*(`bophanbuongphong` / `buongphong`)* | Chỉ xem Sơ đồ phòng & cập nhật trạng thái dọn/sẵn sàng | Không truy cập *(Ẩn CCCD & Đặt phòng)* | Tạo/Cập nhật nhiệm vụ dọn phòng & sự cố (không xóa) | Chỉ bấm nút chuyển sự cố sang Kỹ thuật | Tự động ghi nhận tiêu hao theo định mức; **ẩn** menu Kho | Không truy cập | 1 chi nhánh làm việc |
| **Bộ phận Kỹ thuật & Bảo trì**<br>*(`bophankythuat` / `kythuat`)* | Chỉ xem Sơ đồ phòng & chuyển trạng thái bảo trì | Không truy cập | Tạo/Cập nhật Biên bản sự cố (không xóa) | Toàn quyền Thiết bị phòng & Phiếu bảo dưỡng | Không truy cập | Không truy cập | 1 chi nhánh phụ trách |
| **Bộ phận Kho & Mua hàng**<br>*(`bophankho` / `kho`)* | Không truy cập | Không đặt phòng; chỉ xem danh bạ Nhà cung cấp | Không truy cập | Không truy cập | Toàn quyền Định mức, Nhật ký xuất, Mua hàng & Kho vận | **Ẩn** Hóa đơn tài chính, Báo cáo doanh thu & Cấu hình | 1 kho chi nhánh |
| **Bộ phận Tài chính - Kế toán**<br>*(`bophantaichinhketoan` / `ketoan`)* | Không thao tác trạng thái phòng | **Chỉ đọc** Đơn đặt phòng để đối soát chứng từ | Không truy cập | Không truy cập | Không thao tác Kho | Quản lý Hóa đơn khách hàng, Công nợ NCC & Báo cáo công suất/doanh thu | Liên chi nhánh (Đối soát toàn chuỗi) |

*[Chèn Hình 4.1: Giao diện Ma Trận Phân Quyền Theo Bộ Phận trong phân hệ Phân Quyền & Nhân Sự khi đăng nhập bằng tài khoản Ban Giám Đốc]*

*[Chèn Hình 4.2: Giao diện phân hệ đã được cô lập thực tế của Bộ phận Lễ tân hoặc Bộ phận Buồng phòng chỉ hiển thị đúng các chức năng được cấp phép]*

## 4.2. Chính sách quản trị mật khẩu

Nhằm gia tăng lớp bảo vệ ở khâu xác thực người dùng và kiểm soát phiên làm việc, hệ thống M-Hotel ERP triển khai thực tế các cơ chế bảo mật sau:

1. **Mã hóa lưu trữ mật khẩu một chiều:** Toàn bộ mật khẩu tài khoản đăng nhập được hệ thống băm bảo mật một chiều theo thuật toán chuẩn **PBKDF2-SHA512** (kèm 60.000 vòng lặp và chuỗi muối ngẫu nhiên), tuyệt đối không lưu trữ mật khẩu dưới dạng văn bản thuần trong cơ sở dữ liệu.
2. **Kiểm soát độ dài, độ phức tạp và chống trùng lặp mật khẩu:** Hệ thống đã kích hoạt mô-đun kiểm soát chính sách mật khẩu của Odoo 19 kết hợp quy tắc kiểm tra nội bộ áp dụng khi tạo mới hoặc đổi mật khẩu nhân sự:
   - **Độ dài tối thiểu:** Mật khẩu phải đạt tối thiểu từ **8 ký tự** trở lên.
   - **Độ phức tạp cấu trúc:** Bắt buộc chứa đồng thời tối thiểu một chữ cái viết hoa (`A–Z`), một chữ cái viết thường (`a–z`), một chữ số (`0–9`) và một ký tự đặc biệt (`@`, `#`, `$`, `*`...).
   - **Chống tái sử dụng mật khẩu cũ:** Hệ thống lưu trữ mã băm lịch sử **3 mật khẩu gần nhất** của từng tài khoản và tự động chặn nếu người dùng đặt lại mật khẩu trùng lặp.
   - **Theo dõi chu kỳ đổi mật khẩu 90 ngày:** Hồ sơ nhân sự tự động ghi nhận mốc ngày đổi mật khẩu gần nhất, tính hạn đổi mật khẩu kế tiếp sau **90 ngày** và cảnh báo trạng thái quá hạn ngay trên màn hình quản trị. *(Lưu ý: các tài khoản demo có sẵn vẫn được giữ mật khẩu ngắn gọn để thuận tiện kiểm thử chéo và trình diễn nghiệp vụ; mọi thao tác cấp mới hoặc đổi mật khẩu đều bắt buộc tuân thủ quy tắc mật khẩu mạnh nêu trên).*
3. **Cấp phát & Đặt lại mật khẩu tập trung trên giao diện RBAC:** Trên màn hình *Phân Quyền Tài Khoản Nhân Sự*, Ban Giám Đốc nhập mật khẩu mới vào ô che ký tự và nhấn *Cập Nhật Mật Khẩu Ngay*; nếu tạo tài khoản mà bỏ trống mật khẩu, hệ thống tự sinh mật khẩu khởi tạo đạt chuẩn phức tạp và tự động xóa trắng giá trị tạm ngay sau khi lưu.
4. **Tự động khóa phiên khi không thao tác & Xác thực đa yếu tố:**
   - Hệ thống đã bật kiểm soát thời gian phiên làm việc: tự động khóa màn hình yêu cầu xác thực lại nếu không thao tác sau **30 phút** (đối với Ban Giám Đốc, Lễ tân, Kế toán) hoặc **60 phút** (đối với Buồng phòng, Kỹ thuật, Kho), đồng thời yêu cầu đăng nhập lại sau mỗi **8 giờ (480 phút)** theo ca làm việc.
   - Tính năng **Xác thực hai bước (2FA)** qua ứng dụng tạo mã xác thực và **Khóa truy cập không mật khẩu** đã được cài đặt sẵn trên nền tảng để kích hoạt bắt buộc cho Ban Giám Đốc và Kế toán khi đưa lên mạng Internet.
5. **Khóa màn hình quản trị cơ sở dữ liệu công khai:** Đã tắt danh sách cơ sở dữ liệu ở cấp cấu hình hệ thống và chặn hoàn toàn đường dẫn quản trị cơ sở dữ liệu công khai tại lớp cổng bảo mật HTTPS (trả về mã từ chối truy cập `403`).

*[Chèn Hình 4.3: Giao diện biểu mẫu Thiết lập Vai trò Bộ phận, Chính sách Mật khẩu 90 ngày & Đặt lại Mật khẩu nhân sự trên hệ thống M-Hotel]*

## 4.3. Cơ chế vết kiểm toán

Mọi biến động liên quan đến đăng nhập, thay đổi phân quyền, trạng thái phòng, giá trị đơn đặt phòng, chứng từ thu chi, lịch sử sửa chữa, tiêu hao vật tư và truy cập dữ liệu nhạy cảm đều được lưu vết minh bạch qua **3 tầng kiến trúc**:

1. **Tầng 1 — Cơ chế Nhật ký hoạt động trên từng biểu mẫu (Chatter Log):**
   Tại phần cuối của tất cả các biểu mẫu chứng từ cốt lõi (*Hồ sơ phòng, Phiếu đặt phòng, Nhiệm vụ buồng phòng, Biên bản sự cố phòng*), hệ thống tích hợp sẵn khung nhật ký **Chatter**. Khi có bất kỳ thao tác tạo mới, chỉnh sửa hoặc thay đổi trạng thái nào trên các trường thông tin quan trọng, Chatter tự động ghi nhận không thể tẩy xóa 3 thông tin: **Danh tính tài khoản thực hiện**, **Mốc thời gian chính xác** và **Giá trị gốc ban đầu → Giá trị mới**:
   - *Trên Hồ sơ phòng:* biến động số phòng, hạng phòng, trạng thái phòng và tên khách đang lưu trú.
   - *Trên Phiếu đặt phòng:* biến động khách hàng, phòng xếp chỗ, hình thức thuê, thời gian nhận/trả phòng, tổng tiền phòng, tiền đặt cọc và trạng thái xử lý (*Dự thảo → Đã xác nhận → Đang lưu trú → Đã trả phòng → Đã xuất hóa đơn / Đã hủy*).
   - *Trên Nhiệm vụ buồng phòng & Vật tư tiêu hao:* biến động nhân viên phụ trách, mức độ ưu tiên, trạng thái dọn phòng; đặc biệt khi hoàn thành dọn dẹp, hệ thống tự động ghi lại một dòng nhật ký liệt kê chi tiết danh sách vật tư và số lượng định mức đã xuất dùng ngay trên khung nhật ký của phiếu đó.
   - *Trên Biên bản sự cố:* người báo cáo, mức độ nghiêm trọng, trạng thái khóa phòng bảo trì và quá trình khắc phục.

2. **Tầng 2 — Dấu vết chứng từ Tài chính & Kho vận bất biến:**
   - Trong phân hệ **Tài chính - Kế toán**, toàn bộ hóa đơn khách hàng và hóa đơn công nợ nhà cung cấp sau khi vào sổ đều được cấp mã chứng từ tuần tự liên tục, khóa không cho chỉnh sửa trực tiếp nội dung đã hạch toán và lưu giữ đầy đủ lịch sử thu tiền từng phần hoặc giấy báo có trả hàng.
   - Trong phân hệ **Kho vận**, mọi nghiệp vụ nhập kho từ đơn mua hàng, điều chỉnh kiểm kê tồn kho và xuất hủy hàng hỏng giữa các kho (*Gia Lai/Kho Tổng, Tủ Minibar, Kệ Buồng Phòng*) đều sinh phiếu dịch chuyển kho kèm dấu thời gian và người xác nhận.

3. **Tầng 3 — Phân hệ Nhật ký Kiểm toán an ninh bất biến (Audit Log):**
   - Nhóm đã xây dựng riêng màn hình **Nhật Ký Kiểm Toán (Audit Log)** nằm trong phân hệ *Phân Quyền & Nhân Sự*, chỉ **Ban Giám Đốc** mới có quyền truy cập để tra cứu và bị **khóa cứng quyền thêm, sửa, xóa đối với mọi tài khoản** nhằm bảo toàn bằng chứng kiểm toán.
   - Hệ thống tự động ghi nhận địa chỉ IP, tài khoản, bộ phận, thời điểm, đối tượng tác động và giá trị cũ → mới đối với các sự kiện trọng yếu gồm:
     - **Xác thực người dùng:** Ghi lại cả lượt **đăng nhập thành công** lẫn các lượt **đăng nhập thất bại** (sai mật khẩu).
     - **Quản trị nhân sự & bảo mật:** Thay đổi vai trò bộ phận RBAC, thay đổi phạm vi liên chi nhánh và thao tác cấp/đặt lại mật khẩu.
     - **Truy cập dữ liệu nhạy cảm & Xuất tệp:** Tự động ghi nhận khi nhân sự mở xem hồ sơ khách hàng có lưu **CCCD/Hộ chiếu** (có cơ chế chống lặp log trong cùng 5 phút) hoặc xuất dữ liệu danh sách khách hàng, danh sách đặt phòng.
     - **Biến động nghiệp vụ & Cảnh báo vi phạm:** Ghi nhận xác nhận/nhận phòng/trả phòng/hủy/xóa đơn đặt phòng, đổi trạng thái phòng và **chặn hành vi sửa giá gốc phòng trái phép**.

*[Chèn Hình 4.4: Giao diện Nhật Ký Kiểm Toán (Audit Log) ghi vết đăng nhập, thay đổi phân quyền, mật khẩu và truy cập CCCD khách hàng]*

## 4.4. Cơ chế Dự phòng và Đảm bảo tính liên tục

Nhằm bảo đảm hoạt động đón khách, lưu trú và thanh toán tại cả hai cơ sở của Khách Sạn M không bị gián đoạn trước các rủi ro hỏng hóc phần cứng, lỗi hệ điều hành hay mất dữ liệu, hệ thống đã được xây dựng và kiểm thử đồng bộ các cơ chế sao lưu và dự phòng nóng.

### 4.4.1. Chiến lược sao lưu dữ liệu

Hệ thống M-Hotel ERP vận hành trên kiến trúc tách biệt hoàn toàn giữa **lớp ứng dụng (Odoo 19)** và **lớp cơ sở dữ liệu (PostgreSQL 15)**, với toàn bộ dữ liệu được lưu trữ bền vững trên hai phân vùng độc lập: phân vùng **Cơ sở dữ liệu** (lưu giao dịch, tài khoản, sổ sách kế toán) và phân vùng **Tệp đính kèm** (lưu hóa đơn PDF, hình ảnh chứng từ, tài nguyên giao diện).

Hệ thống đã triển khai hoàn chỉnh quy trình sao lưu tự động và khôi phục thảm họa theo các nguyên tắc sau:

- **Tần suất sao lưu tự động:** Đã cài đặt lịch chạy tự động định kỳ trên máy chủ vào lúc **02:00 sáng hàng ngày** (khung giờ có lưu lượng truy cập tại quầy lễ tân thấp nhất trong ngày).
- **Định dạng gói sao lưu & Xác thực toàn vẹn:** Mỗi lần sao lưu đóng gói đồng thời toàn bộ **bản kết xuất cơ sở dữ liệu SQL**, **thư mục tệp đính kèm** và **tệp thông tin đối soát** vào một tệp nén `.zip` thống nhất, kèm tệp mã băm **SHA-256** để kiểm tra không lỗi tệp trước khi phục hồi.
- **Lưu trữ ngoại vi (quy tắc 3-2-1):** Bản sao lưu sau khi khởi tạo được tự động nhân bản sang **phân vùng dự phòng ngoại vi riêng** (và hỗ trợ cấu hình đồng bộ tự động lên lưu trữ đám mây như Amazon S3 hoặc Google Cloud Storage khi vận hành trên máy chủ doanh nghiệp), bảo đảm dữ liệu vẫn an toàn khi thiết bị lưu trữ chính gặp sự cố.
- **Chính sách lưu giữ & Diễn tập phục hồi:** Kịch bản sao lưu tự động xoay vòng giữ lại **30 ngày / 30 bản gần nhất** (xóa bỏ bản quá hạn để tối ưu dung lượng). Đồng thời, nhóm đã xây dựng công cụ khôi phục hỗ trợ **chế độ diễn tập phục hồi kiểm chứng**, cho phép bung toàn bộ tệp `.zip` sang một cơ sở dữ liệu kiểm chứng độc lập để xác nhận số liệu nguyên vẹn (31 phòng đang hoạt động, 150 đơn đặt phòng, 20 tài khoản) mà **không gây gián đoạn** hệ thống đang chạy, cũng như phục hồi khẩn cấp về cơ sở dữ liệu chính khi có sự cố.

### 4.4.2. Hệ thống dự phòng nóng và Đảm bảo tính liên tục

Trên môi trường triển khai hiện tại, hệ thống vận hành đồng bộ theo cụm **4 thành phần kiến trúc chuẩn bảo mật – sẵn sàng cao**:

- **Máy chủ cơ sở dữ liệu chính (Active):** Tiếp nhận toàn bộ truy vấn đọc/ghi dữ liệu tác nghiệp hàng ngày và bật cơ chế ghi nhật ký giao dịch phục vụ sao chép liên tục.
- **Máy chủ cơ sở dữ liệu dự phòng nóng (Standby):** Kết nối trực tiếp tới máy chủ chính qua cơ chế **đồng bộ dữ liệu thời gian thực (Streaming Replication)** của PostgreSQL 15; mọi giao dịch vừa phát sinh ở máy chủ chính (đơn đặt phòng, hóa đơn hay bản ghi Nhật ký Kiểm toán) đều được sao chép ngay lập tức sang máy chủ dự phòng để sẵn sàng tiếp quản.
- **Máy chủ điều phối bảo mật HTTPS (Reverse Proxy):** Đứng phía trước cổng dịch vụ ứng dụng, thực hiện mã hóa toàn bộ đường truyền đăng nhập và nghiệp vụ qua giao thức **HTTPS (TLS 1.2 / TLS 1.3)**, đồng thời chặn truy cập màn hình quản trị cơ sở dữ liệu công khai và cung cấp điểm kiểm tra tình trạng hoạt động liên tục.
- **Tự động khởi phục & Mở rộng thực tế:** Toàn bộ các dịch vụ ứng dụng, cơ sở dữ liệu chính, cơ sở dữ liệu dự phòng và cổng bảo mật HTTPS đều cấu hình chính sách tự động kiểm tra sức khỏe và tự khởi động lại ngay khi gặp lỗi tiến trình bất ngờ. Khi triển khai chính thức tại hai cơ sở **Gia Lai** và **Vũng Tàu**, chỉ cần tách nút chính và nút dự phòng ra hai máy chủ vật lý hoặc hạ tầng đám mây khác nhau để hoàn thiện chuyển vùng tự động trong **dưới 5 phút**, bảo đảm vận hành không gián đoạn tại quầy lễ tân.
