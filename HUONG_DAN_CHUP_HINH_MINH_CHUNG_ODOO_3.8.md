# HƯỚNG DẪN THAO TÁC & CHỤP MÀN HÌNH MINH CHỨNG TRÊN ODOO 19
**MỤC 3.8: QUY TRÌNH QUẢN TRỊ TÀI SẢN VÀ BẢO DƯỠNG ĐỊNH KỲ TRANG THIẾT BỊ BUỒNG PHÒNG**
*(Đã chuẩn hóa 100% theo định hướng BẢO DƯỠNG ĐỊNH KỲ / PREVENTIVE MAINTENANCE, hoàn toàn tách biệt khỏi Quy trình 3.3 Xử lý sự cố đột xuất)*

---

## 📌 PHÂN BIỆT RÕ RÀNG VỚI QUY TRÌNH 3.3 (ĐỂ KHÔNG BỊ TRÙNG LẶP)

| Tiêu chí so sánh | Quy trình 3.3: Vận hành buồng phòng & Xử lý sự cố | Quy trình 3.8: Quản trị tài sản & Bảo dưỡng định kỳ |
| :--- | :--- | :--- |
| **Bản chất nghiệp vụ** | **Sửa chữa sự cố đột xuất (Corrective Maintenance)**: Bị động, phát sinh khi thiết bị đã hỏng hóc thực tế làm gián đoạn phục vụ khách. | **Bảo dưỡng phòng ngừa (Preventive Maintenance)**: Chủ động, theo kế hoạch định kỳ (Tháng/Quý/Năm) nhằm duy trì độ bền và ngăn ngừa hư hỏng. |
| **Điểm khởi tạo quy trình** | Buồng phòng hoặc Khách hàng phát hiện hỏng $\rightarrow$ Lập **Biên bản sự cố buồng phòng** (`hotel.incident`). | Trưởng bộ phận Kỹ thuật mở **Danh mục tài sản** (`maintenance.equipment`) $\rightarrow$ Khởi tạo **Phiếu bảo dưỡng định kỳ** (`maintenance.request`). |
| **Loại bảo trì trên Odoo** | Chọn loại: **Khắc phục sự cố (Corrective)**. | Chọn radio button: **Phòng ngừa (Preventive)**. |
| **Tác động đến trạng thái phòng** | Bắt buộc tích chọn **Khóa phòng** $\rightarrow$ Phòng chuyển sang **Bảo trì / Sửa chữa** (màu cam). | Phối hợp buồng phòng kiểm tra **phòng trống** sau check-out $\rightarrow$ **Không khóa phòng đột xuất**, không làm phiền khách. |
| **Nội dung công việc kỹ thuật** | Sửa chữa bộ phận hư, thay thế linh kiện bị hỏng hóc đột xuất. | Vệ sinh màng lọc bụi, xịt rửa cánh tản nhiệt, thông máng xả nước ngưng, đo áp suất gas R32, đo dòng điện, chạy thử tải 22°C. |

---

## 🌐 MÔI TRƯỜNG THỰC HIỆN TRÊN HỆ THỐNG ODOO 19

- **URL hệ thống**: `http://localhost:8069` *(hoặc `http://127.0.0.1:8069`)*
- **Cơ sở dữ liệu (Database)**: `mhotel_dev`
- **Tài khoản đăng nhập**: `admin`
- **Mật khẩu**: `admin`
- **Cơ sở / Chi nhánh**: `Khách Sạn M (Cơ sở 1 - Gia Lai)`
- **Dữ liệu chuẩn bị thực hiện**: Phòng `P.104` có thiết bị *Điều hòa Daikin Inverter 1.5HP* (Mã Serial: `DAIKIN-15-104-GL`).

---

## 📸 NHẬN XÉT CHI TIẾT 3 ẢNH BẠN VỪA GỬI (LỆNH CHUYỂN HÀNG NỘI BỘ / TỒN KHO)

> **Bối cảnh**: 3 ảnh bạn vừa gửi thể hiện thao tác mở phân hệ Tồn kho và tạo một **Lệnh chuyển hàng nội bộ** để xuất linh kiện `[LK-TUQUAT-25] Tụ quạt dàn lạnh điều hòa...`.
> 
> Trong quy trình mới (Bảo dưỡng định kỳ), thao tác này **không nằm ở quy trình chính** (vì bảo dưỡng định kỳ chủ yếu là vệ sinh và đo đạc thông số). Tuy nhiên, đây lại là **MINH CHỨNG HOÀN HẢO CHO TRƯỜNG HỢP NGOẠI LỆ (b): PHÁT HIỆN LINH KIỆN HAO MÒN TRONG ĐỢT BẢO DƯỠNG -> CHỦ ĐỘNG XUẤT KHO THAY THẾ PHÒNG NGỪA (HÌNH 3.88)**!

### 1. Về Ảnh 1 & Ảnh 2 (Menu & Danh sách Lệnh chuyển hàng nội bộ bị trống):
- **Tại sao trên giao diện Lệnh chuyển hàng nội bộ lại trống (Ảnh 2)?**
  - Nhìn lên thanh tìm kiếm ở Ảnh 2, bạn thấy có bộ lọc màu tím: **`[ Sẵn sàng ]`**.
  - Odoo mặc định chỉ hiển thị các phiếu đang ở trạng thái sẵn sàng xử lý. Nếu trước đó chưa có lệnh nào được tạo, danh sách sẽ hiển thị màn hình trống với hình máy quét mã vạch: *"Không tìm thấy lệnh chuyển hàng nào"*.
  - **Cách xử lý**: Bạn bấm nút **Mới** (màu tím góc trên bên trái) để mở form tạo mới như bạn đã làm ở Ảnh 3!

### 2. Về Ảnh 3 (Điền form "Mới Lệnh chuyển hàng nội bộ"):
- **Những trường bạn đã điền RẤT ĐÚNG**:
  - `Liên hệ`: `Administrator` (Đúng).
  - `Loại hoạt động`: `Kho Trung Tâm Quy Nhơn Central: Lệnh chuyển hàng nội bộ` (Đúng).
  - `Chứng từ gốc`: `[P.104] Bảo trì điều hòa Daikin.` (Đúng - liên kết trực tiếp với đợt bảo dưỡng P.104).
  - `Sản phẩm`: `[LK-TUQUAT-25] Tụ quạt dàn lạnh điều hòa...` (Đúng).
  - `Nhu cầu`: `1,00` (Đúng).
- **Điểm duy nhất CẦN CHỈNH SỬA**:
  - Hiện tại: `Vị trí nguồn`: `QN/Stock` và `Vị trí đích`: `QN/Stock`.
  - **Lỗi logic**: Nếu nguồn và đích đều là `QN/Stock` thì hàng chuyển từ kho vào chính nó, Odoo sẽ hiểu là không có sự dịch chuyển vị trí kho.
  - **Cách sửa**: 
    - Tại ô `Vị trí đích`: Click vào chọn vị trí tiêu hao hoặc vị trí phòng, ví dụ: `QN/Output` (Khu vực xuất hàng/lắp ráp) hoặc `Virtual Locations/Scrapped` (hoặc nếu có vị trí buồng phòng thì chọn buồng phòng). Nếu trong danh sách chọn vị trí nội bộ, chọn một vị trí con khác với `QN/Stock`.
- **Thao tác tiếp theo để chụp ảnh hoàn chỉnh**:
  - Bấm nút **Lưu** (biểu tượng đám mây có mũi tên hoặc Ctrl+S).
  - Bấm nút **Đánh dấu việc cần làm** $\rightarrow$ bấm **Xác nhận** $\rightarrow$ bấm **Áp dụng** để chuyển trạng thái sang **Hoàn tất**.
  - Tấm ảnh này dùng làm minh chứng cho **Hình 3.88: Thay thế linh kiện phòng ngừa trước khi phát sinh sự cố thực tế trên Odoo**!

---

# PHẦN 1: HƯỚNG DẪN CHỤP 10 BƯỚC QUY TRÌNH CHÍNH (HÌNH 3.75 – 3.84)
*(Chuỗi hình ảnh đánh số liên tục từ 3.75 đến 3.84, khớp 100% với Báo cáo Word)*

---

### Bước 1: Tra cứu danh mục trang thiết bị buồng phòng theo từng số phòng
> **(Hình 3.75: Bước 1 danh mục trang thiết bị buồng phòng theo từng phòng trên Odoo)**

- **Đường dẫn Menu**:
  `Khách Sạn (M-Hotel)` $\rightarrow$ menu ngang `Kỹ Thuật & Thiết Bị` $\rightarrow$ chọn `Thiết Bị Theo Từng Phòng`.
- **Giao diện chụp**:
  - Màn hình danh sách (List view) hoặc nhóm theo phòng (Group by Phòng).
  - Thấy rõ phòng `P.104` có 2 dòng thiết bị:
    1. `Điều hòa Daikin Inverter 1.5HP` (Phòng: P.104, Đội bảo trì nội bộ).
    2. `Smart TV Samsung 43" 4K` (Phòng: P.104).
- **Góc chụp**: Toàn bộ cửa sổ trình duyệt Odoo.

---

### Bước 2: Xem chi tiết hồ sơ tài sản Điều hòa Daikin 1.5HP phòng P.104
> **(Hình 3.76: Bước 2 chi tiết hồ sơ thiết bị Điều hòa Daikin phòng P.104 trên Odoo)**

- **Thao tác**:
  - Từ danh sách Bước 1, click vào dòng `Điều hòa Daikin Inverter 1.5HP`.
- **Giao diện chụp**:
  - Tên thiết bị: `Điều hòa Daikin Inverter 1.5HP`.
  - Số sê-ri / Mã tài sản: `DAIKIN-15-104-GL`.
  - Phân loại thiết bị: `Điện tử & Điện lạnh`.
  - Phòng: `P.104`.
  - Đội bảo trì: `Đội Bảo Trì Nội Bộ`.
  - Người chịu trách nhiệm: `Administrator`.
  - Các Smart Button ở góc phải trên: `Bảo trì` (Maintenance Request).

---

### Bước 3: Khởi tạo Phiếu bảo dưỡng định kỳ trên phân hệ Bảo trì (chọn loại Phòng ngừa)
> **(Hình 3.77: Bước 3 khởi tạo phiếu bảo dưỡng phòng ngừa định kỳ trên Odoo)**

- **Đường dẫn Menu**:
  `Khách Sạn (M-Hotel)` $\rightarrow$ `Kỹ Thuật & Thiết Bị` $\rightarrow$ `Phiếu Sửa Chữa Kỹ Thuật` (hoặc vào menu ứng dụng chính `Bảo trì` $\rightarrow$ `Yêu cầu bảo trì`).
- **Thao tác**:
  - Bấm nút **Mới** (màu tím).
  - Điền các thông tin:
    - `Yêu cầu`: `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026`
    - `Thiết bị`: chọn `Điều hòa Daikin Inverter 1.5HP`
    - `Phòng`: tự động điền `P.104`
    - `Loại bảo trì`: **TÍCH CHỌN RADIO BUTTON "Phòng ngừa" (Preventive)** *(RẤT QUAN TRỌNG: để thể hiện rõ đây là bảo dưỡng định kỳ, không phải Khắc phục sự cố)*.
    - `Mức độ ưu tiên`: 2 sao hoặc 3 sao.
- **Giao diện chụp**: Form tạo phiếu với trường "Phòng ngừa" được tích chọn rõ ràng.

---

### Bước 4: Lên lịch bảo dưỡng (Schedule Date) và phân công kỹ thuật viên phụ trách
> **(Hình 3.78: Bước 4 lên lịch bảo dưỡng và phân công kỹ thuật viên trên Odoo)**

- **Thao tác trên form phiếu bảo dưỡng vừa tạo**:
  - `Đội bảo trì`: `Đội Bảo Trì Nội Bộ`.
  - `Người phụ trách`: chọn `Administrator` (hoặc tên kỹ thuật viên).
  - `Ngày đã lên lịch`: chọn ngày thực hiện bảo dưỡng trong tuần.
  - `Thời lượng dự kiến`: điền `1.00` giờ.
  - Bấm biểu tượng **Lưu** (hoặc Ctrl+S).
- **Giao diện chụp**: Phiếu bảo dưỡng ở trạng thái `Đề nghị mới`, có đầy đủ ngày hẹn và người phụ trách.

---

### Bước 5: Kỹ thuật viên chuyển trạng thái phiếu sang “Đang thực hiện” trên Kanban
> **(Hình 3.79: Bước 5 chuyển trạng thái phiếu bảo dưỡng sang Đang thực hiện trên Odoo)**

- **Thao tác**:
  - Chuyển sang chế độ xem **Kanban** của phân hệ Bảo trì (biểu tượng các cột thẻ ở góc phải trên).
  - Tìm thẻ `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026`.
  - Kéo thẻ này từ cột **`Đề nghị mới`** thả sang cột **`Đang thực hiện`** (In Progress).
- **Giao diện chụp**: Bảng Kanban với thẻ bảo dưỡng P.104 nằm gọn trong cột `Đang thực hiện`.

---

### Bước 6: Kỹ thuật viên tiến hành bảo dưỡng định kỳ màng lọc, dàn lạnh và áp suất gas
> **(Hình 3.80: Bước 6 kỹ thuật viên thực hiện các thao tác bảo dưỡng thiết bị trên Odoo)**

- **Thao tác**:
  - Click mở lại chi tiết phiếu bảo dưỡng `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026`.
  - Tại phần mô tả hoặc ghi chú:
    - Nhập tóm tắt các hạng mục SOP đã thực hiện:
      `+ Đã tháo và xịt rửa sạch màng lọc bụi dàn lạnh.`
      `+ Vệ sinh cánh tản nhiệt và thông tắc máng xả nước ngưng.`
      `+ Đo áp suất gas R32: Áp suất hút đạt 135 PSI (chuẩn kỹ thuật).`
      `+ Kiểm tra siết chặt đầu cos điện và đo dòng tải đạt 4.8A.`
- **Giao diện chụp**: Form chi tiết phiếu hiển thị nội dung kiểm tra kỹ thuật đạt chuẩn SOP.

---

### Bước 7: Vận hành chạy thử nghiệm tải thiết bị và cập nhật thời lượng bảo dưỡng
> **(Hình 3.81: Bước 7 cập nhật thời lượng và mô tả kết quả bảo dưỡng trên Odoo)**

- **Thao tác**:
  - Trong phiếu bảo dưỡng, chuyển sang tab **Ghi chú** (Notes) hoặc trường Thời lượng:
  - `Thời lượng thực tế`: nhập `1.0` giờ.
  - Ghi nhận kết quả test tải: `Đã chạy thử tải làm mát 20 phút. Nhiệt độ cửa gió thổi ra đạt 21.5°C, máy vận hành êm ái không rung giật.`
- **Giao diện chụp**: Màn hình phiếu bảo dưỡng ghi nhận 1.0 giờ thực hiện và kết quả chạy tải.

---

### Bước 8: Chuyển phiếu bảo dưỡng sang cột “Đã sửa chữa” (Repaired) trên Kanban
> **(Hình 3.82: Bước 8 chuyển phiếu bảo dưỡng sang cột Đã sửa chữa trên Odoo)**

- **Thao tác**:
  - Quay lại bảng Kanban (hoặc bấm nút trạng thái trên đầu form): Kéo thẻ phiếu sang cột **`Đã sửa chữa`** (Repaired).
- **Giao diện chụp**: Bảng Kanban với thẻ P.104 nằm ở cột `Đã sửa chữa` (hoặc thanh trạng thái hiển thị Repaired / Done).

---

### Bước 9: Trưởng bộ phận Kỹ thuật kiểm tra và nghiệm thu đợt bảo dưỡng định kỳ
> **(Hình 3.83: Bước 9 nghiệm thu hoàn tất công tác bảo dưỡng định kỳ trên Odoo)**

- **Thao tác**:
  - Mở chi tiết phiếu bảo dưỡng đã hoàn thành.
  - Tại khung Chatter bên phải: Trưởng bộ phận Kỹ thuật gõ ghi chú:
    `"Đã nghiệm thu hiện trường cùng Giám sát Buồng phòng. Thiết bị P.104 làm mát sâu, sạch sẽ, hoàn tất đợt bảo dưỡng định kỳ."`
  - Bấm nút **Gửi tin** (Send).
- **Giao diện chụp**: Giao diện phiếu hoàn tất với dòng trao đổi nghiệm thu ghi nhận rõ ràng trên Chatter.

---

### Bước 10: Kiểm tra Smart Button trên hồ sơ phòng P.104 cập nhật tích lũy bảo trì
> **(Hình 3.84: Bước 10 Smart Button cập nhật lịch sử bảo trì trên hồ sơ phòng P.104 trên Odoo)**

- **Đường dẫn Menu**:
  `Khách Sạn (M-Hotel)` $\rightarrow$ `Buồng Phòng & Sự Cố` $\rightarrow$ `Danh Mục Phòng` $\rightarrow$ chọn phòng `P.104`.
- **Giao diện chụp**:
  - Form chi tiết phòng `P.104`:
  - Smart Button `Thiết bị`: hiển thị `2 Thiết bị`.
  - Smart Button `Bảo trì`: hiển thị số lượt bảo trì đã tăng lên (ghi nhận đợt bảo dưỡng vừa hoàn thành).
  - Trạng thái phòng vẫn là `Sẵn sàng` (hoặc `Đang sử dụng`), sẵn sàng đón tiếp khách hàng.

---

# PHẦN 2: HƯỚNG DẪN CHỤP 3 TRƯỜNG HỢP NGOẠI LỆ (HÌNH 3.85 – 3.90)

---

### Ngoại lệ a: Dời lịch bảo dưỡng do phòng đang có khách lưu trú dài ngày (Stay-over)
> **(Hình 3.85: Phát hiện lịch bảo dưỡng định kỳ trùng ngày khách đang lưu trú trên Odoo)**
> **(Hình 3.86: Điều chỉnh dời lịch bảo dưỡng sang khung giờ phòng trống sau check-out trên Odoo)**

- **Bước 1 (Hình 3.85)**:
  - Vào `Khách Sạn (M-Hotel)` $\rightarrow$ `Sơ Đồ Phòng Trực Quan` (Room Matrix / Dashboard).
  - Chụp màn hình thấy phòng `P.104` đang có khách ở (màu xanh dương / Đang có khách), không thể can thiệp bảo dưỡng ngay để tránh làm phiền khách.
- **Bước 2 (Hình 3.86)**:
  - Mở phiếu bảo dưỡng của P.104, tại trường `Ngày đã lên lịch` (Schedule Date): điều chỉnh lùi lại 2 ngày (vào ngày khách check-out).
  - Chụp màn hình ngày hẹn mới đã được dời lịch thành công.

---

### Ngoại lệ b: Phát hiện linh kiện hao mòn trong đợt bảo dưỡng (Chủ động thay thế phòng ngừa)
> **(Hình 3.87: Ghi nhận cảnh báo linh kiện hao mòn trong quá trình bảo dưỡng định kỳ trên Odoo)**
> **(Hình 3.88: Thay thế linh kiện phòng ngừa trước khi phát sinh sự cố thực tế trên Odoo)**

- **Bước 1 (Hình 3.87)**:
  - Tại phiếu bảo dưỡng định kỳ phòng P.104, trong phần mô tả nhập ghi chú:
    `"Phát hiện tụ quạt dàn lạnh bị giảm trị số điện dung (còn 1.8uF/2.5uF), tiềm ẩn nguy cơ chập cháy quạt. Đề xuất xuất kho thay mới phòng ngừa."`
  - Chụp màn hình ghi chú cảnh báo kỹ thuật này.
- **Bước 2 (Hình 3.88)**:
  - **SỬ DỤNG CHÍNH ẢNH 3 BẠN ĐÃ LÀM**:
  - Vào `Tồn kho` $\rightarrow$ `Lệnh chuyển hàng nội bộ` $\rightarrow$ Tạo mới phiếu:
    - Chứng từ gốc: `[P.104] Bảo trì điều hòa Daikin.`
    - Sản phẩm: `[LK-TUQUAT-25] Tụ quạt dàn lạnh điều hòa...`, Nhu cầu: `1.00`.
    - Vị trí nguồn: `QN/Stock`.
    - Vị trí đích: chọn vị trí tiêu hao/phòng khách sạn (hoặc `QN/Output`).
    - Bấm Lưu và Xác nhận hoàn tất lệnh xuất linh kiện.
  - Chụp màn hình Lệnh chuyển hàng nội bộ hoàn tất này.

---

### Ngoại lệ c: Thiết bị hết niên hạn / suy giảm hiệu suất nặng — “Loại bỏ” & Thay thế mới
> **(Hình 3.89: Kéo phiếu bảo trì sang cột Loại bỏ trên Kanban Odoo)**
> **(Hình 3.90: Cập nhật thiết bị thay thế mới vào danh mục trang thiết bị phòng P.104 trên Odoo)**

- **Bước 1 (Hình 3.89)**:
  - Mở bảng Kanban của phân hệ Bảo trì.
  - Tìm một phiếu bảo dưỡng thiết bị quá cũ (hoặc hỏng lốc máy nén), kéo thả sang cột **`Loại bỏ`** (Scrap).
  - Chụp màn hình thẻ bảo trì nằm ở cột `Loại bỏ`.
- **Bước 2 (Hình 3.90)**:
  - Vào danh mục thiết bị, mở hồ sơ thiết bị cũ: bỏ gắn số phòng `P.104`.
  - Tạo mới (hoặc mở) một thiết bị mới: `Điều hòa Daikin Inverter 1.5HP Đời Mới 2026` (Serial mới), gắn vào phòng `P.104`.
  - Mở tab `Trang Thiết Bị` của phòng P.104 chụp lại danh sách đã được gắn thiết bị mới thay thế.

---

## 🎯 BẢNG TỔNG HỢP DANH MỤC HÌNH ẢNH MỤC 3.8 (ĐẢM BẢO LIÊN TỤC KHÔNG NHẢY SỐ)

| Số hiệu hình | Tên hình ảnh trong Báo cáo Word | Trạng thái / Phân hệ thực hiện |
| :---: | :--- | :--- |
| **Hình 3.70** | Sơ đồ BPMN quy trình quản trị tài sản và bảo dưỡng định kỳ trang thiết bị buồng phòng chuỗi Khách Sạn M | Sơ đồ quy trình (File `.drawio`) |
| **Hình 3.71** | Dữ liệu danh mục thiết bị trong phòng buồng phòng trên Odoo 19 | Bảng 3.23 / Phân hệ Thiết bị |
| **Hình 3.72** | Dữ liệu phiếu bảo dưỡng định kỳ trang thiết bị buồng phòng trên Odoo 19 | Bảng 3.24 / Phân hệ Bảo trì |
| **Hình 3.73** | Giao diện thiết lập kế hoạch và chu kỳ bảo dưỡng trên Odoo 19 | Bảng 3.25 / Tiêu chuẩn SOP |
| **Hình 3.74** | Dữ liệu hồ sơ phòng tích hợp thiết bị và bảo trì trên Odoo 19 | Bảng 3.26 / Phân hệ Khách sạn |
| **Hình 3.75** | Bước 1 danh mục trang thiết bị buồng phòng theo từng phòng trên Odoo | `Khách Sạn` $\rightarrow$ `Thiết Bị Theo Từng Phòng` |
| **Hình 3.76** | Bước 2 chi tiết hồ sơ thiết bị Điều hòa Daikin phòng P.104 trên Odoo | Form chi tiết thiết bị Daikin |
| **Hình 3.77** | Bước 3 khởi tạo phiếu bảo dưỡng phòng ngừa định kỳ trên Odoo | Form tạo mới phiếu (Chọn loại **Phòng ngừa**) |
| **Hình 3.78** | Bước 4 lên lịch bảo dưỡng và phân công kỹ thuật viên trên Odoo | Thiết lập `Schedule Date` & Phân công kỹ thuật viên |
| **Hình 3.79** | Bước 5 chuyển trạng thái phiếu bảo dưỡng sang Đang thực hiện trên Odoo | Kéo thẻ sang cột `Đang thực hiện` trên Kanban |
| **Hình 3.80** | Bước 6 kỹ thuật viên thực hiện các thao tác bảo dưỡng thiết bị trên Odoo | Ghi chú SOP: Vệ sinh lưới lọc, tản nhiệt, đo gas |
| **Hình 3.81** | Bước 7 cập nhật thời lượng và mô tả kết quả bảo dưỡng trên Odoo | Tab Ghi chú: Nhập 1.0 giờ & kết quả test tải 22°C |
| **Hình 3.82** | Bước 8 chuyển phiếu bảo dưỡng sang cột Đã sửa chữa trên Odoo | Kéo thẻ sang cột `Đã sửa chữa` trên Kanban |
| **Hình 3.83** | Bước 9 nghiệm thu hoàn tất công tác bảo dưỡng định kỳ trên Odoo | Nghiệm thu bàn giao thiết bị trên Chatter |
| **Hình 3.84** | Bước 10 Smart Button cập nhật lịch sử bảo trì trên hồ sơ phòng P.104 trên Odoo | Form phòng P.104 cập nhật lượt bảo trì |
| **Hình 3.85** | Phát hiện lịch bảo dưỡng định kỳ trùng ngày khách đang lưu trú trên Odoo | Sơ đồ phòng trực quan (Ngoại lệ a - Bước 1) |
| **Hình 3.86** | Điều chỉnh dời lịch bảo dưỡng sang khung giờ phòng trống sau check-out trên Odoo | Dời `Schedule Date` (Ngoại lệ a - Bước 2) |
| **Hình 3.87** | Ghi nhận cảnh báo linh kiện hao mòn trong quá trình bảo dưỡng định kỳ trên Odoo | Cảnh báo tụ quạt yếu (Ngoại lệ b - Bước 1) |
| **Hình 3.88** | Thay thế linh kiện phòng ngừa trước khi phát sinh sự cố thực tế trên Odoo | **Lệnh chuyển hàng nội bộ tụ quạt (Ảnh 3 của bạn!)** |
| **Hình 3.89** | Kéo phiếu bảo trì sang cột Loại bỏ trên Kanban Odoo | Cột `Loại bỏ` trên Kanban (Ngoại lệ c - Bước 1) |
| **Hình 3.90** | Cập nhật thiết bị thay thế mới vào danh mục trang thiết bị phòng P.104 trên Odoo | Gắn mã điều hòa mới vào P.104 (Ngoại lệ c - Bước 2) |

