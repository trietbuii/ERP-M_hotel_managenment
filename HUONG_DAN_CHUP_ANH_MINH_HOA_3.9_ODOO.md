# CẨM NANG HƯỚNG DẪN CHỤP ẢNH MÀN HÌNH MINH CHỨNG 3.9 TRÊN WEB ODOO 19
**QUY TRÌNH BẢO DƯỠNG ĐỊNH KỲ THIẾT BỊ BUỒNG PHÒNG (PREVENTIVE MAINTENANCE)**

---

## 🧭 CẤU TRÚC THANH MENU TRÊN WEB ODOO 19

Từ thanh điều hướng ngang trên cùng của hệ thống:
1. **`Sơ Đồ & Phòng`**:
   - **`Sơ Đồ Phòng Trực Quan`** (URL: `http://localhost:8069/odoo/action-112`)
   - **`Danh Sách Phòng`** (URL: `http://localhost:8069/odoo/action-213`)
2. **`Kỹ Thuật & Thiết Bị`**:
   - **`Thiết Bị Theo Từng Phòng`** (URL: `http://localhost:8069/odoo/action-423`)
   - **`Phiếu Sửa Chữa Kỹ Thuật`** (URL: `http://localhost:8069/odoo/action-424` hoặc `action-161`)
3. **`Ứng dụng Bảo Trì (Maintenance)`**: Chứa các menu chuyên sâu về bảo dưỡng, lịch bảo trì định kỳ và quản lý thiết bị.

---

# PHẦN 0: HƯỚNG DẪN CHỤP ẢNH 4 HÌNH ĐẶC TẢ THƯ VIỆN DỮ LIỆU (3.9.2.2)

Trong mục **3.9.2.2 Đặc tả thư viện dữ liệu**, dưới mỗi bảng thuộc tính đều cần có 1 ảnh chụp màn hình dữ liệu thực tế trên Odoo:

### 📸 1. Hình 3.71: Dữ liệu hồ sơ trang thiết bị buồng phòng trên Odoo 19
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.31: Đặc tả thư viện dữ liệu thiết bị trong phòng*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Thiết Bị Theo Từng Phòng}$$
  *(URL: `http://localhost:8069/odoo/action-423`)*
* **Thao tác chụp:**
  - Chụp màn hình dạng **Danh sách (List view)** hoặc mở xem Form chi tiết một thiết bị (ví dụ: *Điều hòa Daikin Inverter 1.5HP* phòng `P.104`).
  - **Chi tiết cần thấy rõ:** Tên thiết bị, Số Serial Number (`DAIKIN-15-104-GL`), Phòng đặt thiết bị (`P.104`), Nhóm thiết bị (Điện tử & Điện lạnh), Đội ngũ bảo trì (Đội bảo dưỡng nội bộ), Kỹ thuật viên phụ trách (`Administrator`), Ngày đưa vào sử dụng và Chi phí/Nguyên giá.

---

### 📸 2. Hình 3.72: Dữ liệu phiếu bảo dưỡng định kỳ trang thiết bị trên Odoo 19
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.32: Đặc tả thư viện dữ liệu phiếu bảo dưỡng định kỳ trang thiết bị*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Phiếu Sửa Chữa Kỹ Thuật}$$
  *(URL: `http://localhost:8069/odoo/action-424`)*
* **Thao tác chụp:**
  - Mở xem form chi tiết một phiếu bảo dưỡng định kỳ (ví dụ phiếu `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026`).
  - **Chi tiết cần thấy rõ:** Tiêu đề yêu cầu, Thiết bị bảo dưỡng, Phòng phát sinh (`P.104`), **Loại bảo trì: Phòng ngừa (Preventive)** được tích chọn rõ ràng, Mức độ ưu tiên, Người phụ trách, Ngày đã lên lịch, Thời lượng bảo dưỡng (`1.00 giờ`) và Giai đoạn xử lý.

---

### 📸 3. Hình 3.73: Giao diện thiết lập kế hoạch và chu kỳ bảo dưỡng trên Odoo 19
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.33: Tiêu chuẩn hạng mục kiểm tra bảo dưỡng kỹ thuật thiết bị buồng phòng (SOP Checklist)*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Thiết Bị Theo Từng Phòng} \longrightarrow \text{click dòng } \textbf{Điều hòa Daikin Inverter 1.5HP}$$
  *(Hoặc click trực tiếp link URL: `http://localhost:8069/web#id=2&model=maintenance.equipment&view_type=form`)*
* **Thao tác từng bước trên giao diện:**
  1. Mở Form chi tiết thiết bị **`Điều hòa Daikin Inverter 1.5HP`** (phòng `P.104`, Serial: `DAIKIN-15-104-GL`).
  2. Ở nửa dưới form, bấm vào tab **`Bảo dưỡng`** (tab thứ 3 bên cạnh tab *Mô tả* và *Thông tin sản phẩm*).
  3. Tại trường **`Thời gian trung bình giữa các lần hỏng dự kiến`** (Expected MTBF): Điền số ngày chu kỳ bảo dưỡng định kỳ, ví dụ **`90`** ngày (định kỳ 1 Quý) hoặc **`30`** ngày (định kỳ 1 Tháng).
  4. Hệ thống sẽ tự động hiển thị ngày dự kiến đến hạn bảo dưỡng kế tiếp tại trường **`Lần hỏng kế tiếp dự kiến`**.
  5. Bấm biểu tượng **Lưu** (Ctrl+S hoặc icon đám mây trên thanh header).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Tên thiết bị trên cùng: **`Điều hòa Daikin Inverter 1.5HP`**.
  - Trường `Phòng`: **`P.104`**.
  - Trường `Số sê-ri`: **`DAIKIN-15-104-GL`**.
  - Tab **`Bảo dưỡng`** đang được kích hoạt và mở sáng.
  - Trường **`Thời gian trung bình giữa các lần hỏng dự kiến: 90 ngày`** (thể hiện thiết lập chu kỳ bảo dưỡng định kỳ 90 ngày/lần).
  - Trường **`Lần hỏng kế tiếp dự kiến`** đã có ngày cụ thể.
  - Smart Button **`Bảo trì`** ở góc trên bên phải.
* **Vị trí khoanh đỏ:** 
  - Khung ô **Phòng: P.104** và **Số sê-ri: DAIKIN-15-104-GL**.
  - Nhãn tab **"Bảo dưỡng"**.
  - Dòng **"Thời gian trung bình giữa các lần hỏng dự kiến: 90 ngày"** và ngày đến hạn kế tiếp.

---

### 📸 4. Hình 3.74: Dữ liệu hồ sơ phòng tích hợp thiết bị và bảo trì trên Odoo 19
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.34: Đặc tả thuộc tính quản trị tài sản trên hồ sơ phòng khách sạn*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Sơ Đồ \& Phòng} \longrightarrow \textbf{Danh Sách Phòng} \longrightarrow \text{click mở phòng } \textbf{P.104}$$
* **Thao tác chụp:**
  - Chụp toàn bộ Form chi tiết của phòng **`P.104`**.
  - **Chi tiết cần thấy rõ:**
    * Ở góc trên bên phải header có **Smart Button `Thiết bị`** (hiển thị số lượng thiết bị, icon tivi) và **Smart Button `Bảo trì`** (hiển thị số lượt bảo dưỡng, icon cờ lê).
    * Ở notebook bên dưới có tab **`Trang Thiết Bị Trong Phòng`**: Hiển thị bảng danh sách các thiết bị gắn liền với phòng P.104 (Điều hòa Daikin, Smart TV Samsung kèm số sê-ri).

---

# PHẦN 1: HƯỚNG DẪN CHỤP 10 BƯỚC QUY TRÌNH CHÍNH (3.9.3.1)

---

### 📸 BƯỚC 1: Tra cứu danh mục trang thiết bị buồng phòng theo từng số phòng
* **Tên hình:** `Hình 3.75: Bước 1 danh mục trang thiết bị buồng phòng theo từng phòng trên Odoo`
* **Đường dẫn Menu:** 
  `Kỹ Thuật & Thiết Bị` $\rightarrow$ chọn **`Thiết Bị Theo Từng Phòng`** (URL: `http://localhost:8069/odoo/action-423`).
* **Thao tác chụp:**
  - Chụp màn hình dạng **Danh sách (List view)**.
  - Thấy rõ danh sách thiết bị có phân loại theo phòng, trong đó phòng `P.104` có các tài sản: *Điều hòa Daikin Inverter 1.5HP* và *Smart TV Samsung 43" 4K*.
* **Vị trí khoanh đỏ:** Các dòng thiết bị thuộc phòng **`P.104`**.

---

### 📸 BƯỚC 2: Xem chi tiết hồ sơ tài sản Điều hòa Daikin 1.5HP phòng P.104
* **Tên hình:** `Hình 3.76: Bước 2 chi tiết hồ sơ thiết bị Điều hòa Daikin phòng P.104 trên Odoo`
* **Thao tác thực hiện:**
  - Từ danh sách Bước 1, click vào dòng thiết bị **`Điều hòa Daikin Inverter 1.5HP`**.
* **Chi tiết CẦN THẤY RÕ:**
  - Form hồ sơ thiết bị với Tên thiết bị: `Điều hòa Daikin Inverter 1.5HP`.
  - Số sê-ri / Serial: `DAIKIN-15-104-GL`.
  - Phòng: `P.104`.
  - Đội bảo trì: `Đội Bảo Trì Nội Bộ`.
  - Người chịu trách nhiệm: `Administrator`.
* **Vị trí khoanh đỏ:** Ô **Số sê-ri: DAIKIN-15-104-GL** và ô **Phòng: P.104**.

---

### 📸 BƯỚC 3: Khởi tạo Phiếu bảo dưỡng định kỳ trên phân hệ Bảo trì (chọn loại Phòng ngừa)
* **Tên hình:** `Hình 3.77: Bước 3 khởi tạo phiếu bảo dưỡng phòng ngừa định kỳ trên Odoo`
* **Đường dẫn Menu:** 
  `Kỹ Thuật & Thiết Bị` $\rightarrow$ chọn **`Phiếu Sửa Chữa Kỹ Thuật`** $\rightarrow$ bấm nút màu tím **`Mới`**.
* **Thao tác điền form:**
  1. `Yêu cầu`: Nhập `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026`.
  2. `Thiết bị`: Chọn `Điều hòa Daikin Inverter 1.5HP`.
  3. `Phòng`: Tự động điền `P.104`.
  4. `Loại bảo trì`: **TÍCH CHỌN RADIO BUTTON "Phòng ngừa" (Preventive)** *(Cực kỳ quan trọng để phân biệt với sửa chữa đột xuất)*.
  5. `Mức độ ưu tiên`: Chọn 2 sao hoặc 3 sao.
* **Chi tiết CẦN THẤY RÕ:** Form phiếu bảo dưỡng với radio button **"Phòng ngừa"** được tích chọn rõ ràng.
* **Vị trí khoanh đỏ:** Nút chọn **"Phòng ngừa" (Preventive)** và ô **Thiết bị**.

---

### 📸 BƯỚC 4: Lên lịch bảo dưỡng (Schedule Date) và phân công kỹ thuật viên phụ trách
* **Tên hình:** `Hình 3.78: Bước 4 lên lịch bảo dưỡng và phân công kỹ thuật viên trên Odoo`
* **Thao tác thực hiện (trên form phiếu vừa tạo):**
  1. `Đội bảo trì`: Chọn `Đội Bảo Trì Nội Bộ`.
  2. `Người phụ trách`: Chọn `Administrator` (hoặc tên kỹ thuật viên).
  3. `Ngày đã lên lịch`: Chọn ngày thực hiện bảo dưỡng.
  4. `Thời lượng dự kiến`: Điền `1.00` giờ.
  5. Bấm **Lưu** (Ctrl+S).
* **Chi tiết CẦN THẤY RÕ:** Phiếu ở trạng thái `Đề nghị mới`, có đầy đủ Ngày đã lên lịch, Đội bảo trì và Kỹ thuật viên phụ trách.
* **Vị trí khoanh đỏ:** Trường **Ngày đã lên lịch** và **Người phụ trách**.

---

### 📸 BƯỚC 5: Kỹ thuật viên chuyển trạng thái phiếu bảo dưỡng sang “Đang thực hiện”
* **Tên hình:** `Hình 3.79: Bước 5 chuyển trạng thái phiếu bảo dưỡng sang Đang thực hiện trên Odoo`
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Phiếu Sửa Chữa Kỹ Thuật}$$
  *(URL: `http://localhost:8069/odoo/action-424`)*
* **Thao tác chi tiết từng bước:**
  1. Nhìn lên góc trên bên phải màn hình (dưới tên người dùng Admin), đảm bảo bạn đang ở chế độ xem **Kanban** (biểu tượng 3 cột thẻ đứng).
  2. Bảng Kanban có 4 cột: `Đề nghị mới` | `Đang thực hiện` | `Đã sửa` | `Loại bỏ`.
  3. Tại cột ngoài cùng bên trái **`Đề nghị mới`**: Tìm thẻ công việc `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026`.
  4. Dùng chuột **nhấn giữ vào thẻ này $\longrightarrow$ kéo rê chuột sang cột `Đang thực hiện` $\longrightarrow$ thả chuột ra**.
     *(Mẹo nhanh: Bạn cũng có thể click mở thẻ ra form, rồi bấm thẳng vào mốc chữ "Đang thực hiện" trên thanh trạng thái statusbar ở góc trên bên phải).*
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Toàn cảnh bảng Kanban phân hệ Bảo trì với 4 cột giai đoạn rõ ràng.
  - Thẻ `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin...` đã nằm gọn gàng bên trong cột **`Đang thực hiện`**.
  - Trên thẻ hiển thị: Tên phiếu kèm mã phòng P.104, tên Kỹ thuật viên phụ trách (`Administrator`), và biểu tượng ngôi sao ưu tiên.
* **Vị trí khoanh đỏ:** Cột **"Đang thực hiện"** và thẻ công việc phòng **P.104**.

---

### 📸 BƯỚC 6: Kỹ thuật viên tiến hành bảo dưỡng theo chuẩn SOP
* **Tên hình:** `Hình 3.80: Bước 6 kỹ thuật viên thực hiện các thao tác bảo dưỡng thiết bị trên Odoo`
* **Thao tác chi tiết từng bước:**
  1. Từ bảng Kanban Bước 5, click trực tiếp vào thẻ `[P.104] Bảo dưỡng định kỳ Điều hòa Daikin...` để mở Form chi tiết phiếu.
  2. Nhìn xuống nửa dưới form, bấm chọn tab **`Ghi chú`** (nằm bên cạnh tab *Hướng dẫn*).
  3. Tại khung soạn thảo **Ghi chú nội bộ**, nhập toàn bộ 4 nội dung kỹ thuật chuẩn mực SOP:
     ```text
     + Đã tháo và xịt rửa sạch màng lọc bụi dàn lạnh bằng dung dịch chuyên dụng.
     + Vệ sinh cánh tản nhiệt và thông thổi máng xả nước ngưng (không rò rỉ sàn).
     + Đo áp suất gas R32: Đạt 135 PSI (áp suất chuẩn kỹ thuật).
     + Kiểm tra dòng điện tiêu thụ máy nén: Đạt 4.8A (trong ngưỡng an toàn).
     ```
  4. Bấm biểu tượng **Lưu** (Ctrl+S hoặc icon đám mây trên thanh Header).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form chi tiết phiếu bảo dưỡng với tiêu đề `[P.104] Bảo dưỡng định kỳ...`.
  - Thanh trạng thái góc trên bên phải đang ở mốc **`Đang thực hiện`** (màu xanh tím).
  - Tab **`Ghi chú`** đang được kích hoạt mở.
  - Toàn bộ nội dung 4 dòng thao tác kỹ thuật SOP hiển thị đầy đủ, thể hiện sự chuyên nghiệp và tính chuẩn hóa quy trình 4 sao.
* **Vị trí khoanh đỏ:** Khung văn bản tab **"Ghi chú"** với 4 dòng thao tác kỹ thuật SOP.

---

### 📸 BƯỚC 7: Vận hành chạy thử nghiệm tải thiết bị và cập nhật thời lượng bảo dưỡng
* **Tên hình:** `Hình 3.81: Bước 7 cập nhật thời lượng và mô tả kết quả bảo dưỡng trên Odoo`
* **Thao tác chi tiết từng bước:**
  1. Tiếp tục thao tác trên Form phiếu bảo dưỡng P.104 đang mở ở Bước 6.
  2. Tại tab **`Ghi chú`**, xuống dòng nhập thêm kết quả chạy thử tải và thời lượng thực tế:
     ```text
     + Vận hành chạy thử tải 20 phút: Nhiệt độ cửa gió đạt 22°C sâu và ổn định, động cơ chạy êm, độ ồn dưới 35dB, đạt chuẩn bàn giao.
     + Thời lượng bảo dưỡng thực tế: 1.0 giờ.
     ```
  3. *(Nếu trên form có trường `Thời lượng` / Duration ở phần thông tin ngày hẹn, nhập số `1.00` giờ).*
  4. Bấm biểu tượng **Lưu** (Ctrl+S).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form phiếu bảo dưỡng hiển thị rõ ràng nội dung ghi nhận chạy thử nghiệm tải 20 phút đạt 22°C.
  - Ghi nhận rõ ràng mốc thời lượng công tác thực tế: `1.0 giờ`.
  - Chứng minh kỹ thuật viên tuân thủ nghiêm ngặt quy chuẩn chạy thử nghiệm thu trước khi bàn giao buồng phòng.
* **Vị trí khoanh đỏ:** Đoạn văn bản kết quả chạy thử tải 20 phút và dòng thời lượng 1.0 giờ.

---

### 📸 BƯỚC 8: Chuyển phiếu bảo dưỡng sang trạng thái “Đã sửa chữa” (Repaired) trên Kanban
* **Tên hình:** `Hình 3.82: Bước 8 chuyển phiếu bảo dưỡng sang cột Đã sửa chữa trên Odoo`
* **Thao tác chi tiết từng bước:**
  - **Cách 1 (Kéo thả trên Kanban):** Bấm vào chữ **`Phiếu Sửa Chữa Kỹ Thuật`** trên thanh đường dẫn (breadcrumbs góc trên bên trái) để quay lại bảng Kanban $\longrightarrow$ Dùng chuột nhấn giữ thẻ P.104 ở cột *Đang thực hiện* $\longrightarrow$ Kéo thả sang cột thứ 3: **`Đã sửa`** (Repaired).
  - **Cách 2 (Click trực tiếp trên Form - Cực nhanh):** Ngay trên thanh trạng thái (statusbar) ở góc trên bên phải của Form phiếu bảo dưỡng, click chuột trực tiếp vào mốc **`Đã sửa`** (Repaired).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Nếu chụp Kanban: Thẻ phiếu bảo dưỡng P.104 nằm gọn gàng trong cột **`Đã sửa`**.
  - Nếu chụp Form: Mốc trạng thái **`Đã sửa`** ở góc trên bên phải form được tô màu đậm/sáng.
* **Vị trí khoanh đỏ:** Cột **"Đã sửa"** trên Kanban (hoặc mốc trạng thái **"Đã sửa"** trên thanh header).

---

### 📸 BƯỚC 9: Giám sát buồng phòng nghiệm thu hoàn tất và lưu vết kiểm tra trên Chatter
* **Tên hình:** `Hình 3.83: Bước 9 nghiệm thu hoàn tất công tác bảo dưỡng định kỳ trên Odoo`
* **Thao tác chi tiết từng bước:**
  1. Mở Form chi tiết phiếu bảo dưỡng P.104 (đang ở trạng thái *Đã sửa*).
  2. Nhìn sang khung trao đổi **Chatter** bên phải màn hình (hoặc cuộn xuống dưới cùng nếu màn hình nhỏ).
  3. Bấm vào nút **`Ghi chú`** (Log note - có biểu tượng cây bút chì).
  4. Nhập lời xác nhận nghiệm thu chuẩn mực của Bộ phận Buồng phòng:
     *`"Giám sát Buồng phòng đã kiểm tra thực tế: Hiện trường phòng P.104 gọn gàng, sạch sẽ, máy điều hòa Daikin hoạt động êm ái, làm lạnh tốt, đạt chuẩn đón khách."`*
  5. Bấm nút màu tím **`Ghi nhận`** (Log note).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Khung Chatter bên phải hiển thị dòng tin nhắn nghiệm thu:
    * Người đăng: `Administrator` (hoặc tên Giám sát buồng phòng).
    * Thời gian đăng: Vừa xong / Hôm nay.
    * Nội dung xác nhận phòng sạch sẽ, thiết bị hoạt động tốt.
  - Chứng minh cơ chế phối hợp liên phòng ban khép kín và có truy vết trách nhiệm trên Odoo.
* **Vị trí khoanh đỏ:** Dòng tin nhắn nghiệm thu của Giám sát buồng phòng trên thanh Chatter.

---

### 📸 BƯỚC 10: Smart Button trên hồ sơ phòng P.104 tự động cộng dồn lịch sử bảo trì
* **Tên hình:** `Hình 3.84: Bước 10 Smart Button cập nhật lịch sử bảo trì trên hồ sơ phòng P.104 trên Odoo`
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang trên cùng} \longrightarrow \textbf{Sơ Đồ \& Phòng} \longrightarrow \textbf{Danh Sách Phòng} \longrightarrow \text{click mở phòng } \textbf{P.104}$$
  *(URL trực tiếp: `http://localhost:8069/web#id=4&model=hotel.room&view_type=form`)*
* **Thao tác chi tiết từng bước:**
  1. Mở form chi tiết hồ sơ của phòng **`P.104`**.
  2. Quan sát khu vực nút thông minh (**Smart Buttons**) ở góc trên bên phải header:
     * Nút **`Bảo trì`** (icon hình chiếc cờ lê) đã tự động nhảy số lượt bảo trì tương ứng (ví dụ: `1 Bảo trì` hoặc `2 Bảo trì`).
  3. Ở nửa dưới form, click chọn tab **`Trang Thiết Bị Trong Phòng`**: Hiển thị bảng danh sách các thiết bị gắn liền với phòng P.104 (Điều hòa Daikin Inverter 1.5HP kèm số sê-ri `DAIKIN-15-104-GL`).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Tiêu đề phòng: **`P.104`**.
  - **Smart Button `Bảo trì`** ở góc phải trên hiển thị số lượt bảo trì tích lũy.
  - Tab **`Trang Thiết Bị Trong Phòng`** với bảng danh sách thiết bị.
  - Chứng minh tính liên thông dữ liệu hoàn hảo của ERP: Dữ liệu bảo dưỡng từ phân hệ Maintenance tự động đồng bộ sang hồ sơ quản lý tài sản buồng phòng.
* **Vị trí khoanh đỏ:** **Smart Button "Bảo trì"** (icon cờ lê) và tên phòng **P.104**.

---

# PHẦN 2: HƯỚNG DẪN CHỤP 3 TRƯỜNG HỢP NGOẠI LỆ (3.9.3.2)

---

### 📸 NGOẠI LỆ (a): Dời lịch bảo dưỡng do phòng đang có khách lưu trú dài ngày (Stay-over)

> **Bối cảnh nghiệp vụ:**  
> Đến hạn bảo dưỡng định kỳ theo lịch trình, nhưng phòng `P.104` (hoặc `P.202`) đang có khách lưu trú dài ngày và yêu cầu không làm phiền. Để đảm bảo trải nghiệm riêng tư tuyệt đối cho khách hàng 4 sao, Kỹ thuật viên phối hợp với Lễ tân điều chỉnh dời lịch bảo dưỡng sang khung giờ phòng trống ngay sau khi khách trả phòng.

#### 📸 Ảnh 1: Phát hiện lịch bảo dưỡng định kỳ trùng ngày khách đang lưu trú
* **Tên hình:** `Hình 3.85: Phát hiện lịch bảo dưỡng định kỳ trùng ngày khách đang lưu trú trên Odoo`
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Sơ Đồ \& Phòng} \longrightarrow \textbf{Sơ Đồ Phòng Trực Quan}$$  
  *(URL: `http://localhost:8069/odoo/action-112`)*
* **Thao tác thực hiện:**
  - Mở Sơ Đồ Phòng Trực Quan, quan sát ô phòng đang có lịch bảo dưỡng (ví dụ: phòng `P.202` có khách `Nguyễn Kim Ngân` hoặc phòng `P.104`).
  - Ô phòng hiển thị màu đỏ (Occupied) với biểu tượng người đỏ và tên khách lưu trú.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Sơ đồ phòng trực quan thể hiện rõ ô phòng đang có khách lưu trú (màu đỏ kèm tên khách).
  - Thể hiện sự xung đột thực tế giữa kế hoạch bảo dưỡng kỹ thuật và thời gian nghỉ ngơi của khách hàng.
* **Vị trí khoanh đỏ:** Ô phòng đang có khách lưu trú dài ngày (màu đỏ).

#### 📸 Ảnh 2: Điều chỉnh dời lịch bảo dưỡng sang khung giờ phòng trống sau check-out
* **Tên hình:** `Hình 3.86: Điều chỉnh dời lịch bảo dưỡng sang khung giờ phòng trống sau check-out trên Odoo`
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Phiếu Sửa Chữa Kỹ Thuật} \longrightarrow \text{mở phiếu bảo dưỡng phòng đó}$$
* **Thao tác thực hiện từng bước:**
  1. Trên form phiếu bảo dưỡng, tìm trường **`Ngày đã lên lịch`** (Schedule Date).
  2. Click vào ô ngày giờ $\longrightarrow$ Chọn lùi ngày hẹn sang mốc thời gian sau khi khách trả phòng (Check-out) (ví dụ: chọn ngày kế tiếp hoặc khung giờ từ 12:30 đến 13:30).
  3. Nhìn sang khung **Chatter** bên phải $\longrightarrow$ Bấm nút **`Ghi chú`** $\longrightarrow$ Nhập:  
     *`"Dời lịch bảo dưỡng Điều hòa sang sau giờ Check-out để đảm bảo trải nghiệm riêng tư tuyệt đối của khách lưu trú VIP."`* $\longrightarrow$ Bấm **Ghi nhận**.
  4. Bấm biểu tượng **Lưu** (Ctrl+S).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Trường **`Ngày đã lên lịch`** đã được cập nhật mốc ngày giờ mới.
  - Khung Chatter bên phải hiển thị rõ lý do dời lịch bảo dưỡng vì sự riêng tư của khách hàng.
* **Vị trí khoanh đỏ:** Trường **Ngày đã lên lịch** mới được cập nhật và dòng ghi chú dời lịch trên Chatter.

---

### 📸 NGOẠI LỆ (b): Phát hiện linh kiện xuống cấp trong đợt bảo dưỡng (Chủ động thay thế phòng ngừa)

> **Bối cảnh nghiệp vụ:**  
> Trong quá trình vệ sinh và đo đạc kỹ thuật định kỳ, kỹ thuật viên phát hiện linh kiện bị lão hóa, suy giảm trị số (ví dụ: tụ quạt dàn lạnh bị giảm điện dung, ống xả nước ngưng bị nứt). Dù thiết bị chưa hỏng ngay, kỹ thuật viên chủ động thay thế phụ tùng phòng ngừa để triệt tiêu hoàn toàn nguy cơ sự cố đột xuất.

#### 📸 Ảnh 1: Ghi nhận cảnh báo linh kiện hao mòn trong quá trình bảo dưỡng định kỳ
* **Tên hình:** `Hình 3.87: Ghi nhận cảnh báo linh kiện hao mòn trong quá trình bảo dưỡng định kỳ trên Odoo`
* **Đường dẫn Menu trên Web:** Mở form phiếu bảo dưỡng định kỳ `[P.104]...`.
* **Thao tác thực hiện từng bước:**
  1. Tại form phiếu bảo dưỡng, bấm chọn tab **`Ghi chú`**.
  2. Nhập nội dung cảnh báo chuyên môn kỹ thuật:  
     ```text
     [CẢNH BÁO KỸ THUẬT]: Trong quá trình đo đạc bảo dưỡng định kỳ:
     - Tụ quạt dàn lạnh (Fan Capacitor) bị suy giảm trị số điện dung xuống 1.2uF (chuẩn 2.5uF), quạt quay yếu, nguy cơ bó kẹt cháy motor.
     - Đường ống mềm thoát nước ngưng có dấu hiệu rạn nứt lão hóa chân chim.
     => ĐỀ XUẤT: Xuất kho phụ tùng chính hãng thay thế phòng ngừa ngay trong đợt bảo dưỡng này.
     ```
  3. Bấm **Lưu** (Ctrl+S).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:** Tab **Ghi chú** hiển thị chi tiết cảnh báo linh kiện hao mòn và đề xuất thay thế phòng ngừa.
* **Vị trí khoanh đỏ:** Đoạn văn bản cảnh báo linh kiện hao mòn tại tab Ghi chú.

#### 📸 Ảnh 2: Thay thế linh kiện phòng ngừa trước khi phát sinh sự cố thực tế
* **Tên hình:** `Hình 3.88: Thay thế linh kiện phòng ngừa trước khi phát sinh sự cố thực tế trên Odoo`
* **Thao tác thực hiện từng bước:**
  1. Tại tab **`Ghi chú`** (hoặc khung Chatter), nhập tiếp nội dung xác nhận hoàn tất thay thế linh kiện:  
     ```text
     [HOÀN TẤT THAY THẾ PHÒNG NGỪA]:
     - Đã xuất kho và thay mới Tụ quạt dàn lạnh Daikin 2.5uF 450VAC chính hãng.
     - Đã thay mới 1.5m ống mềm thoát nước ngưng bọc bảo ôn.
     - Chạy thử tải: Quạt gió thổi mạnh, dòng tải 4.6A ổn định, triệt tiêu 100% rủi ro hỏng hóc đột xuất.
     ```
  2. Bấm **Lưu** (Ctrl+S).  
  *(Hoặc chụp màn hình Lệnh chuyển hàng nội bộ xuất linh kiện phụ tùng bảo trì từ kho vật tư).*
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:** Dòng xác nhận đã thay thế thành công linh kiện mới trước khi sự cố thực tế xảy ra.
* **Vị trí khoanh đỏ:** Đoạn văn bản nghiệm thu thay thế linh kiện phòng ngừa thành công.

---

### 📸 NGOẠI LỆ (c): Thiết bị hết niên hạn / suy giảm hiệu suất nghiêm trọng — Chuyển “Loại bỏ” & Thay mới

> **Bối cảnh nghiệp vụ:**  
> Thiết bị vận hành qua nhiều năm, hiệu suất làm lạnh giảm sâu, chi phí duy trì bảo dưỡng vượt quá giá trị kinh tế hoặc block máy nén bị hỏng nặng không thể phục hồi an toàn. Kỹ thuật viên chuyển phiếu sang giai đoạn "Loại bỏ" (Scrap) để lập thủ tục thanh lý và cập nhật mã thiết bị mới 100% thay thế vào phòng.

#### 📸 Ảnh 1: Kéo phiếu bảo trì sang cột Loại bỏ trên Kanban Odoo
* **Tên hình:** `Hình 3.89: Kéo phiếu bảo trì sang cột Loại bỏ trên Kanban Odoo`
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Phiếu Sửa Chữa Kỹ Thuật}$$  
  *(Chế độ xem **Kanban**)*
* **Thao tác thực hiện từng bước:**
  1. Trên bảng Kanban phân hệ Bảo trì, tìm thẻ phiếu bảo dưỡng của thiết bị cũ/hỏng nặng cần thanh lý.
  2. Dùng chuột **nhấn giữ thẻ này $\longrightarrow$ kéo rê sang cột ngoài cùng bên phải: `Loại bỏ` (Scrap) $\longrightarrow$ thả chuột ra**.  
     *(Hoặc mở form phiếu, bấm thẳng vào mốc "Loại bỏ" trên statusbar ở góc trên bên phải).*
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Bảng Kanban phân hệ Bảo trì với cột ngoài cùng bên phải **`Loại bỏ`** đang chứa thẻ công việc của thiết bị cần thanh lý.
  - Thể hiện căn cứ kỹ thuật để khách sạn lập hội đồng thanh lý tài sản cố định hết niên hạn sử dụng.
* **Vị trí khoanh đỏ:** Cột **"Loại bỏ"** (Scrap) và thẻ thiết bị được thanh lý.

#### 📸 Ảnh 2: Cập nhật thiết bị thay thế mới vào danh mục trang thiết bị phòng P.104
* **Tên hình:** `Hình 3.90: Cập nhật thiết bị thay thế mới vào danh mục trang thiết bị phòng P.104 trên Odoo`
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Sơ Đồ \& Phòng} \longrightarrow \textbf{Danh Sách Phòng} \longrightarrow \text{mở phòng } \textbf{P.104}$$
* **Thao tác thực hiện từng bước:**
  1. Mở Form chi tiết phòng **`P.104`**.
  2. Nhìn xuống nửa dưới form, click chọn tab **`Trang Thiết Bị Trong Phòng`**.
  3. Bảng danh sách thiết bị hiển thị thiết bị thay thế mới 100% (ví dụ: *Điều hòa Daikin Inverter 1.5HP Model 2026*, mã Serial mới: `DAIKIN-15-104-NEW` hoặc `DAIKIN-15-104-GL-2026`).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Tiêu đề phòng: **`P.104`**.
  - Tab **`Trang Thiết Bị Trong Phòng`** hiển thị dòng thiết bị mới thay thế với số sê-ri mới.
  - Chứng minh vòng đời quản trị tài sản buồng phòng được khép kín hoàn chỉnh từ khi đưa vào sử dụng, bảo dưỡng định kỳ, thanh lý cho đến khi thay mới.
* **Vị trí khoanh đỏ:** Dòng thiết bị mới thay thế trong tab **Trang Thiết Bị Trong Phòng**.

---

## 📋 BẢNG CHECKLIST TỔNG HỢP TOÀN BỘ 20 ẢNH CẦN CHỤP CHO MỤC 3.9

| STT | Tên Hình trong Báo Cáo | Đường dẫn Menu trên Web | Thao tác trọng tâm & Điểm cần thấy rõ |
| :---: | :--- | :--- | :--- |
| **1** | **Hình 3.71**: Hồ sơ trang thiết bị buồng phòng | `Kỹ Thuật & Thiết Bị` $\rightarrow$ `Thiết Bị Theo Từng Phòng` | Form thiết bị Daikin P.104, thấy số Serial & thông số |
| **2** | **Hình 3.72**: Dữ liệu phiếu bảo dưỡng định kỳ | `Kỹ Thuật & Thiết Bị` $\rightarrow$ `Phiếu Sửa Chữa Kỹ Thuật` | Form phiếu bảo dưỡng, thấy loại **Phòng ngừa** |
| **3** | **Hình 3.73**: Thiết lập chu kỳ bảo dưỡng | Form Thiết bị $\rightarrow$ Mục Kế hoạch bảo trì | Chu kỳ lặp lại bảo dưỡng (30/90 ngày) |
| **4** | **Hình 3.74**: Hồ sơ phòng tích hợp thiết bị | `Sơ Đồ & Phòng` $\rightarrow$ `Danh Sách Phòng` $\rightarrow$ P.104 | Smart Button Thiết bị, Bảo trì & Tab Thiết bị trong phòng |
| **5** | **Hình 3.75**: Bước 1 Danh mục thiết bị theo phòng | `Kỹ Thuật & Thiết Bị` $\rightarrow$ `Thiết Bị Theo Từng Phòng` | List view thiết bị, thấy Điều hòa & TV phòng P.104 |
| **6** | **Hình 3.76**: Bước 2 Chi tiết hồ sơ thiết bị Daikin | Click dòng Điều hòa Daikin phòng P.104 | Chi tiết Serial, đội bảo dưỡng, ngày vận hành |
| **7** | **Hình 3.77**: Bước 3 Khởi tạo phiếu bảo dưỡng | `Phiếu Sửa Chữa Kỹ Thuật` $\rightarrow$ bấm Mới | Điền tiêu đề, chọn thiết bị, tích radio **Phòng ngừa** |
| **8** | **Hình 3.78**: Bước 4 Lên lịch & Phân công kỹ thuật | Form phiếu bảo dưỡng | Điền Ngày đã lên lịch, Đội bảo trì & Kỹ thuật viên |
| **9** | **Hình 3.79**: Bước 5 Chuyển sang Đang thực hiện | Kanban phân hệ Bảo trì | Kéo thẻ P.104 sang cột **Đang thực hiện** |
| **10**| **Hình 3.80**: Bước 6 Bảo dưỡng theo chuẩn SOP | Form phiếu bảo dưỡng $\rightarrow$ Ghi chú | Ghi chú tháo màng lọc, xịt dàn, đo áp suất gas 135 PSI |
| **11**| **Hình 3.81**: Bước 7 Chạy thử tải & Thời lượng | Form phiếu bảo dưỡng | Điền Thời lượng: 1.0 giờ & Chạy thử tải 20 phút 22°C |
| **12**| **Hình 3.82**: Bước 8 Chuyển sang Đã sửa chữa | Kanban phân hệ Bảo trì | Kéo thẻ P.104 sang cột **Đã sửa chữa** |
| **13**| **Hình 3.83**: Bước 9 Nghiệm thu trên Chatter | Form phiếu bảo dưỡng $\rightarrow$ Khung Chatter | Giám sát buồng phòng đăng ghi chú nghiệm thu đạt chuẩn |
| **14**| **Hình 3.84**: Bước 10 Smart Button tăng số lượt | Hồ sơ phòng P.104 | Smart Button Bảo trì nhảy số lượt bảo trì tích lũy |
| **15**| **Hình 3.85**: Ngoại lệ a1 Phát hiện lịch trùng khách | `Sơ Đồ Phòng Trực Quan` | Phòng P.104 màu đỏ có khách lưu trú dài ngày |
| **16**| **Hình 3.86**: Ngoại lệ a2 Dời lịch bảo dưỡng | Form phiếu bảo dưỡng | Sửa Ngày đã lên lịch sang thời điểm sau check-out |
| **17**| **Hình 3.87**: Ngoại lệ b1 Cảnh báo linh kiện mòn | Form phiếu bảo dưỡng $\rightarrow$ Ghi chú | Nhập cảnh báo tụ quạt giảm điện dung cần thay phòng ngừa |
| **18**| **Hình 3.88**: Ngoại lệ b2 Thay thế linh kiện mới | Form phiếu bảo dưỡng $\rightarrow$ Giải pháp | Xác nhận đã thay tụ quạt mới chính hãng Daikin |
| **19**| **Hình 3.89**: Ngoại lệ c1 Kéo sang Loại bỏ | Kanban phân hệ Bảo trì | Kéo thẻ thiết bị cũ sang cột **Loại bỏ** (Scrap) |
| **20**| **Hình 3.90**: Ngoại lệ c2 Gắn thiết bị mới vào phòng| Hồ sơ phòng P.104 $\rightarrow$ Tab Thiết bị | Hiển thị mã thiết bị mới thay thế đã cập nhật vào phòng |

