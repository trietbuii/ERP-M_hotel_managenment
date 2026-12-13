# CẨM NANG HƯỚNG DẪN CHỤP ẢNH MÀN HÌNH MINH CHỨNG 3.8 TRÊN WEB ODOO 19
**QUY TRÌNH XỬ LÝ SỰ CỐ BUỒNG PHÒNG (CHUẨN 100% THEO GIAO DIỆN WEB THỰC TẾ)**

---

## 🧭 CẤU TRÚC THANH MENU TRÊN WEB ODOO (ĐỐI CHIẾU GIAO DIỆN WEB THỰC TẾ)

Từ thanh điều hướng ngang trên cùng của hệ thống:
1. **`Sơ Đồ & Phòng`**: Chứa menu con **`Sơ Đồ Phòng Trực Quan`** (URL: `http://localhost:8069/odoo/action-112`) và **`Danh Sách Phòng`**.
2. **`Lễ Tân & Đặt Phòng`**: Chứa menu con **`Tìm Phòng Trống Nhanh`** và **`Danh Sách Đặt Phòng`**.
3. **`Buồng Phòng & Sự Cố`**: Chứa menu con **`Báo Cáo Sự Cố Phòng`** (URL: `http://localhost:8069/odoo/action-421`) và **`Nhiệm Vụ Dọn Phòng`**.
4. **`Kỹ Thuật & Thiết Bị`**: Chứa **`Phiếu Sửa Chữa Kỹ Thuật`** (`maintenance.request`) và **`Thiết Bị Theo Từng Phòng`**.

> **Các nhãn (badge) trạng thái phòng trên Sơ Đồ Phòng Trực Quan:**
> - Màu xanh lá cây: **`Trống`** (Available - Sẵn sàng đón khách)
> - Màu xanh ngọc: **`Cần dọn`** (Cleaning - Đang chờ/đang dọn dẹp)
> - Màu đỏ: **`Đang ở`** (Occupied - Có khách lưu trú)
> - Màu cam/nâu: **`Bảo trì`** (Maintenance - Phòng hỏng, bị khóa bán)

---

# PHẦN 0: HƯỚNG DẪN CHỤP ẢNH 4 HÌNH ĐẶC TẢ THƯ VIỆN DỮ LIỆU (3.8.2.2)

Trong mục **3.8.2.2 Đặc tả thư viện dữ liệu**, dưới mỗi bảng thuộc tính đều cần có 1 ảnh chụp màn hình dữ liệu thực tế trên Odoo:

### 📸 1. Hình 3.44: Dữ liệu báo cáo sự cố buồng phòng trên Odoo 19
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.26: Đặc tả thư viện dữ liệu báo cáo sự cố buồng phòng*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Buồng Phòng \& Sự Cố} \longrightarrow \textbf{Báo Cáo Sự Cố Phòng}$$
  *(URL trực tiếp: `http://localhost:8069/odoo/action-421`)*
* **Thao tác chụp:**
  - Chụp màn hình dạng **Danh sách (List view)** của phân hệ Sự cố buồng phòng.
  - **Chi tiết cần thấy rõ:** Các cột Mã sự cố (`INC/...`), Tiêu đề sự cố, Phòng xảy ra sự cố, Mức độ nghiêm trọng (badge đỏ/vàng/xanh), Khóa phòng (toggle có/không), Người ghi nhận, Trạng thái (Mới tiếp nhận / Đang xử lý / Đã khắc phục).

---

### 📸 2. Hình 3.48: Dữ liệu phiếu bảo trì kỹ thuật
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.27: Đặc tả thư viện dữ liệu phiếu yêu cầu bảo trì kỹ thuật*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Phiếu Sửa Chữa Kỹ Thuật}$$
  *(URL trực tiếp: `http://localhost:8069/odoo/action-424`)*
* **Thao tác chụp:**
  - Để ở chế độ **Kanban** hoặc chuyển sang chế độ **Danh sách (List view)**.
  - **Chi tiết cần thấy rõ:** Các thẻ hoặc dòng yêu cầu bảo trì sửa chữa kỹ thuật có tiêu đề kèm mã phòng (ví dụ `[P.305] Hỏng van vòi sen...`, `[P.104]...`), cột giai đoạn (`Yêu cầu mới`, `Đang thực hiện`, `Đã sửa chữa`), mức ưu tiên sao đỏ và người phụ trách.

---

### 📸 3. Hình 3.47: Dữ liệu trang thiết bị phòng khách sạn
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.28: Đặc tả thư viện dữ liệu thiết bị trong phòng*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Kỹ Thuật \& Thiết Bị} \longrightarrow \textbf{Thiết Bị Theo Từng Phòng}$$
  *(URL trực tiếp: `http://localhost:8069/odoo/action-423`)*
* **Thao tác chụp:**
  - Chụp màn hình dạng **Danh sách (List view)** hoặc nhóm theo phòng (**Nhóm theo $\rightarrow$ Phòng**).
  - **Chi tiết cần thấy rõ:** Danh sách các trang thiết bị tài sản gắn liền với từng phòng: Tên thiết bị (Smart TV Samsung 43", Điều hòa Daikin 1.5HP, Tủ lạnh minibar...), Phòng lắp đặt, Số sê-ri (Serial Number), Đội bảo trì nội bộ, Trạng thái.

---

### 📸 4. Hình 3.49: Dữ liệu danh mục phòng và trạng thái buồng phòng
* **Vị trí trong báo cáo:** Đặt ngay dưới *Bảng 3.29: Đặc tả thư viện dữ liệu trạng thái phòng*.
* **Đường dẫn Menu trên Web:** 
  $$\text{Menu ngang} \longrightarrow \textbf{Sơ Đồ \& Phòng} \longrightarrow \textbf{Danh Sách Phòng}$$
  *(URL trực tiếp: `http://localhost:8069/odoo/action-213`)*
* **Thao tác chụp:**
  - Chụp màn hình danh sách toàn bộ phòng khách sạn dạng **List view**.
  - **Chi tiết cần thấy rõ:** Cột Số phòng (P.101, P.102, P.104, P.203...), Vị trí tầng, Hạng phòng (Phòng đơn, Phòng đôi...), Cơ sở, và đặc biệt là cột **Trạng thái phòng** hiển thị đa dạng các trạng thái: *Sẵn sàng (Available), Cần dọn dẹp (Cleaning), Bảo trì (Maintenance), Đang ở (Occupied)*.

---

# PHẦN 1: HƯỚNG DẪN CHỤP 4 BƯỚC QUY TRÌNH CHÍNH (3.8.3.1)

---

### 📸 BƯỚC 1: Lập biên bản "Sự cố buồng phòng" và tích chọn "Khóa phòng"
* **Tên hình:** `Hình 3.58: Bước 1 lập biên bản sự cố buồng phòng và chọn Khóa phòng trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ chọn **`Buồng Phòng & Sự Cố`** $\rightarrow$ chọn **`Báo Cáo Sự Cố Phòng`** $\rightarrow$ bấm nút màu tím **`Mới`** (góc trên bên trái).
  *(Hoặc truy cập trực tiếp URL: `http://localhost:8069/odoo/action-421` rồi bấm `Mới`)*
* **Thao tác điền form:**
  1. `Tiêu đề sự cố`: Nhập tiêu đề, ví dụ: `Hỏng van vòi sen nóng lạnh rò rỉ nước` (hoặc `Điều hòa Daikin không mát, nhỏ giọt nước`).
  2. `Phòng xảy ra sự cố`: Chọn phòng (ví dụ: `P.305` hoặc `P.104`).
  3. `Mức độ nghiêm trọng`: Chọn `critical` (Nghiêm trọng (Không thể cho thuê - Khóa phòng)) hoặc `medium` (Trung bình).
  4. `Khóa phòng (Không đón khách)`: **TÍCH CHỌN checkbox này** (`block_room = True`).
  5. `Mô tả sự cố`: Nhập triệu chứng hư hỏng (ví dụ: `Van nước nóng lạnh bị kẹt van đóng mở, nước rò rỉ sàn nhà tắm`).
  6. Bấm biểu tượng **Lưu** (Ctrl+S hoặc icon đám mây).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form **Sự Cố Buồng Phòng** với mã biên bản tự sinh `INC/2026/000xx`.
  - Ô `Tiêu đề sự cố` và ô `Phòng xảy ra sự cố`.
  - Checkbox **`Khóa phòng (Không đón khách)`** được tích chọn rõ ràng.
  - Mức độ nghiêm trọng hiển thị `Nghiêm trọng` (hoặc `Trung bình`).
  - Thanh trạng thái (statusbar) ở mốc **`Mới tiếp nhận`** (reported).
* **Vị trí khoanh đỏ:** Checkbox **"Khóa phòng (Không đón khách)"**, ô **"Phòng xảy ra sự cố"** và ô **"Tiêu đề sự cố"**.

---

### 📸 BƯỚC 2: Trạng thái phòng tự động chuyển sang "Bảo trì / Sửa chữa" và khóa bán
* **Tên hình:** `Hình 3.59: Bước 2 phòng tự động chuyển sang trạng thái Bảo trì trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ chọn **`Sơ Đồ & Phòng`** $\rightarrow$ chọn **`Sơ Đồ Phòng Trực Quan`**.
  *(URL trực tiếp: `http://localhost:8069/odoo/action-112`)*
* **Thao tác thực hiện:**
  - Trên màn hình Sơ Đồ Phòng Trực Quan, nhìn vào cột tầng của phòng bạn vừa lập sự cố (ví dụ: cột **`Tầng 3 (3)`** tìm ô phòng **`P.305`**).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Toàn cảnh sơ đồ phòng với các cột Tầng 1, Tầng 2, Tầng 3.
  - Ô phòng **`P.305`** tự động chuyển sang badge **`Bảo trì`** màu cam/nâu (thay vì màu xanh lá Trống).
  - Chứng minh hệ thống tự động khóa phòng, chặn lễ tân xếp khách nhầm vào phòng đang hỏng.
* **Vị trí khoanh đỏ:** Ô phòng **`P.305`** với nhãn **`Bảo trì`** màu cam.

---

### 📸 BƯỚC 3: Nhấn "Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)", hệ thống tự động sinh Phiếu yêu cầu sửa chữa kỹ thuật
* **Tên hình:** `Hình 3.60: Bước 3 tạo phiếu yêu cầu bảo trì kỹ thuật trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Quay lại form biên bản sự cố ở Bước 1 (Menu `Buồng Phòng & Sự Cố` $\rightarrow$ `Báo Cáo Sự Cố Phòng` $\rightarrow$ mở biên bản `INC/2026/000xx`).
* **Thao tác thực hiện:**
  1. Trên thanh Header góc trên bên trái của biên bản sự cố, rê chuột vào nút màu vàng cam **`Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)`**.
  2. Bấm nút này. Hệ thống sẽ tự động tạo phiếu sửa chữa và điều hướng mở ngay màn hình **Phiếu Bảo Trì Kỹ Thuật** (`maintenance.request`).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - *(Phương án A - Chụp thao tác bấm):* Rê chuột thấy rõ nút màu vàng cam **`Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)`** trên thanh Header biên bản sự cố.
  - *(Phương án B - Chụp kết quả phiếu sinh ra - Khuyên dùng):* Form **Yêu Cầu Bảo Trì** vừa được sinh tự động:
    * Tiêu đề: `[P.305] Hỏng van vòi sen nóng lạnh rò rỉ nước`.
    * Phòng: `P.305`.
    * Mức độ ưu tiên: **3 sao đỏ** (hoặc 2 sao) kế thừa từ mức nghiêm trọng.
    * Giai đoạn: `Yêu cầu mới` (New Request).
    * Trường liên kết: `Biên bản sự cố gốc: INC/2026/000xx`.
* **Vị trí khoanh đỏ:** Nút **"Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)"** và thông tin phiếu bảo trì tự sinh.

---

### 📸 BƯỚC 4: Nghiệm thu hoàn tất sửa chữa và bấm "Đã khắc phục" để mở lại phòng
* **Tên hình:** `Hình 3.61: Bước 4 hoàn tất khắc phục sự cố và khôi phục phòng trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Menu ngang $\rightarrow$ **`Buồng Phòng & Sự Cố`** $\rightarrow$ chọn **`Báo Cáo Sự Cố Phòng`** $\rightarrow$ mở lại biên bản `INC/2026/000xx`.
* **Thao tác thực hiện:**
  1. Tại ô **`Biện pháp & Kết quả khắc phục`** (trong notebook): Nhập nội dung nghiệm thu thực tế, ví dụ:  
     *`"Kỹ thuật viên đã thay mới cụm van vòi sen nóng lạnh inox 304, kiểm tra xả nước áp lực cao không rò rỉ, vận hành ổn định."`*
  2. Trên thanh Header, bấm nút màu xanh lá cây **`Đã Khắc Phục Hoàn Tất`** (hoặc nút `Đã khắc phục`).
  3. Thanh trạng thái (statusbar) ở góc trên bên phải nhảy sang mốc **`Đã khắc phục`** (resolved).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form Sự Cố Buồng Phòng với thanh statusbar chuyển sang mốc **`Đã khắc phục`** (màu xanh lá/đậm).
  - Nội dung tại ô **`Biện pháp & Kết quả khắc phục`** đã ghi nhận chi tiết phương án kỹ thuật.
  - Trường liên kết `Phiếu bảo trì Kỹ thuật` đã có mã phiếu bảo trì.
  *(Nếu chuyển sang Sơ đồ phòng trực quan, ô phòng P.305 tự động đổi từ `Bảo trì` sang `Cần dọn` để chuẩn bị vệ sinh đón khách).*
* **Vị trí khoanh đỏ:** Nút **"Đã Khắc Phục Hoàn Tất"**, mốc statusbar **"Đã khắc phục"** và trường **"Biện pháp & Kết quả khắc phục"**.

---

# PHẦN 2: HƯỚNG DẪN CHỤP NGOẠI LỆ: SỰ CỐ KHẨN CẤP KHI PHÒNG CÓ KHÁCH (STAY-OVER) (3.8.3.2)

> **Bối cảnh kịch bản minh họa:**  
> Khách hàng **Trần Thị Bích** đang ở phòng **`P.203`** thì thiết bị gặp sự cố khẩn cấp (điều hòa hỏng, chập điện...). Khách sạn ưu tiên giải quyết trải nghiệm khách hàng bằng cách: **Tìm phòng trống cùng hạng $\rightarrow$ Đổi phòng ngay cho khách sang P.201 $\rightarrow$ Lập biên bản khóa bảo trì phòng cũ P.203 $\rightarrow$ Chuyển giao phiếu sửa chữa cho kỹ thuật.**

---

### 📸 NGOẠI LỆ - BƯỚC 1: Tiếp nhận thông báo sự cố khẩn cấp và tra cứu Sơ đồ phòng trực quan để tìm phòng trống thay thế
* **Tên hình:** `Hình 3.62: Bước 1 tra cứu phòng trống trên Sơ đồ phòng để chuẩn bị đổi phòng trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ chọn **`Sơ Đồ & Phòng`** $\rightarrow$ chọn **`Sơ Đồ Phòng Trực Quan`**.
  *(URL: `http://localhost:8069/odoo/action-112`)*
* **Thao tác thực hiện:**
  - Quan sát sơ đồ phòng tại Tầng 2:
    * Thấy phòng **`P.203`** đang có khách **Trần Thị Bích** (icon người màu đỏ).
    * Tìm phòng trống cùng hạng (Phòng đơn) ngay cạnh đó: phòng **`P.201`** đang ở trạng thái **`Trống`** (màu xanh lá cây).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Toàn cảnh sơ đồ phòng hiển thị phòng **`P.203`** có khách lưu trú `Trần Thị Bích`.
  - Phòng trống thay thế **`P.201`** có badge **`Trống`** màu xanh lá cây sẵn sàng để chuyển khách sang.
* **Vị trí khoanh đỏ:** Ô phòng sự cố **`P.203`** (khách Trần Thị Bích) và ô phòng trống thay thế **`P.201`**.

---

### 📸 NGOẠI LỆ - BƯỚC 2: Mở Đơn đặt phòng của khách đang ở, thực hiện thao tác Đổi phòng sang số phòng mới P.201
* **Tên hình:** `Hình 3.63: Bước 2 thực hiện đổi phòng trên Đơn đặt phòng lưu trú trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ chọn **`Lễ Tân & Đặt Phòng`** $\rightarrow$ chọn **`Danh Sách Đặt Phòng`**.
* **Thao tác thực hiện:**
  1. Trong danh sách đơn đặt phòng, click mở đơn đặt phòng của khách **`Trần Thị Bích`** (mã đơn dạng `HB/2026/003xx` đang ở trạng thái *Đang lưu trú*).
  2. Tại phần **Thông tin phòng**, tìm trường **`Phòng xếp chỗ`**: Click chọn đổi từ `P.203` sang **`P.201`**.
  3. Bấm biểu tượng **Lưu** (Ctrl+S).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form Phiếu Đặt Phòng mang tên khách hàng: **Trần Thị Bích**.
  - Trường **`Phòng xếp chỗ`** đã được cập nhật thành **`P.201`** (thay vì P.203).
  - Trạng thái đơn đặt phòng vẫn duy trì **`Đang lưu trú`** (Khách tiếp tục kỳ nghỉ tại phòng mới mà không gián đoạn dịch vụ).
* **Vị trí khoanh đỏ:** Tên khách hàng **Trần Thị Bích** và ô **Phòng xếp chỗ: P.201**.

---

### 📸 NGOẠI LỆ - BƯỚC 3: Lập biên bản Sự cố buồng phòng cho P.203 và tích chọn "Khóa phòng" để tự động chuyển sang trạng thái Bảo trì
* **Tên hình:** `Hình 3.64: Bước 3 lập biên bản sự cố và khóa bảo trì phòng P.203 trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Menu ngang $\rightarrow$ **`Buồng Phòng & Sự Cố`** $\rightarrow$ **`Báo Cáo Sự Cố Phòng`** $\rightarrow$ bấm nút **`Mới`**.
  *(URL: `http://localhost:8069/odoo/action-421`)*
* **Thao tác thực hiện:**
  1. `Tiêu đề sự cố`: Nhập `[Khẩn cấp] Điều hòa P.203 chảy nước nghiêm trọng - Đã đổi khách sang P.201`.
  2. `Phòng xảy ra sự cố`: Chọn phòng **`P.203`**.
  3. `Mức độ nghiêm trọng`: Chọn `critical` (Nghiêm trọng (Không thể cho thuê - Khóa phòng)).
  4. `Khóa phòng (Không đón khách)`: **TÍCH CHỌN checkbox**.
  5. `Mô tả sự cố`: Ghi rõ: *"Sự cố phát sinh khi khách đang ở, đã hỗ trợ chuyển khách sang P.201 an toàn. Cần khóa phòng P.203 xử lý gấp."*
  6. Bấm **Lưu**.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form biên bản sự cố phòng **`P.203`**.
  - Checkbox **`Khóa phòng (Không đón khách)`** được tích chọn.
  - Mức độ nghiêm trọng: **Nghiêm trọng**.
* **Vị trí khoanh đỏ:** Ô **Phòng: P.203** và checkbox **"Khóa phòng (Không đón khách)"**.

---

### 📸 NGOẠI LỆ - BƯỚC 4: Nhấn nút "Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)" để bàn giao cho bộ phận kỹ thuật xử lý
* **Tên hình:** `Hình 3.65: Bước 4 chuyển giao phiếu sửa chữa kỹ thuật cho phòng P.203 trên Odoo`
* **Đường dẫn Menu trên Web:** 
  Trên chính form biên bản sự cố phòng P.203 vừa tạo ở Bước 3.
* **Thao tác thực hiện:**
  1. Rê chuột vào nút màu vàng cam **`Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)`** trên thanh Header.
  2. Bấm nút. Hệ thống tự động tạo và mở ra **Phiếu Bảo Trì Kỹ Thuật** cho phòng P.203.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form **Yêu Cầu Bảo Trì** tự động sinh liên kết với phòng `P.203`.
  - Tiêu đề phiếu: `[P.203] [Khẩn cấp] Điều hòa P.203 chảy nước nghiêm trọng...`.
  - Mức độ ưu tiên: **3 sao đỏ (Khẩn cấp)**.
  - Trường `Biên bản sự cố gốc`: Liên kết đúng mã `INC/2026/...` của phòng P.203.
* **Vị trí khoanh đỏ:** Nút **"Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)"** và tiêu đề phiếu bảo trì kèm mức ưu tiên 3 sao đỏ.

---

## 📋 BẢNG CHECKLIST TỔNG HỢP TOÀN BỘ 12 ẢNH CẦN CHỤP CHO MỤC 3.8

### A. 4 Hình Đặc tả thư viện dữ liệu (3.8.2.2)
| STT | Tên Hình trong Báo Cáo | Đường dẫn Menu trên Web | Thao tác trọng tâm & Chi tiết cần thấy |
| :---: | :--- | :--- | :--- |
| **1** | **Hình 3.44**: Dữ liệu báo cáo sự cố buồng phòng | `Buồng Phòng & Sự Cố` $\rightarrow$ `Báo Cáo Sự Cố Phòng` | Chụp List view danh sách sự cố buồng phòng (INC/...) |
| **2** | **Hình 3.48**: Dữ liệu phiếu bảo trì kỹ thuật | `Kỹ Thuật & Thiết Bị` $\rightarrow$ `Phiếu Sửa Chữa Kỹ Thuật` | Chụp Kanban / List view phiếu bảo trì kỹ thuật |
| **3** | **Hình 3.47**: Dữ liệu trang thiết bị phòng khách sạn | `Kỹ Thuật & Thiết Bị` $\rightarrow$ `Thiết Bị Theo Từng Phòng` | Chụp List view danh sách thiết bị theo phòng và số Serial |
| **4** | **Hình 3.49**: Dữ liệu danh mục phòng và trạng thái | `Sơ Đồ & Phòng` $\rightarrow$ `Danh Sách Phòng` | Chụp List view danh mục tất cả phòng và cột Trạng thái phòng |

### B. 4 Hình Minh họa quy trình chính (3.8.3.1)
| STT | Tên Hình trong Báo Cáo | Đường dẫn Menu trên Web | Thao tác trọng tâm & Chi tiết cần thấy |
| :---: | :--- | :--- | :--- |
| **5** | **Hình 3.58**: Bước 1 Lập biên bản & Khóa phòng | `Buồng Phòng & Sự Cố` $\rightarrow$ `Báo Cáo Sự Cố Phòng` $\rightarrow$ Mới | Điền phòng P.104 (hoặc P.305), tích chọn checkbox "Khóa phòng" |
| **6** | **Hình 3.59**: Bước 2 Phòng chuyển Bảo trì | `Sơ Đồ & Phòng` $\rightarrow$ `Sơ Đồ Phòng Trực Quan` | Ô phòng P.104 hiện badge "Bảo trì" màu cam |
| **7** | **Hình 3.60**: Bước 3 Tạo phiếu sửa chữa kỹ thuật | Header Biên bản sự cố $\rightarrow$ Bấm nút | Nút "Tạo Yêu Cầu Sửa Chữa" & phiếu bảo trì sinh tự động |
| **8** | **Hình 3.61**: Bước 4 Nghiệm thu & Mở lại phòng | Form Sự Cố $\rightarrow$ Nhập kết quả & bấm nút | Bấm "Đã Khắc Phục", statusbar nhảy "Đã khắc phục" |

### C. 4 Hình Minh họa trường hợp ngoại lệ (3.8.3.2)
| STT | Tên Hình trong Báo Cáo | Đường dẫn Menu trên Web | Thao tác trọng tâm & Chi tiết cần thấy |
| :---: | :--- | :--- | :--- |
| **9** | **Hình 3.62**: Ngoại lệ B1 Tra cứu phòng trống | `Sơ Đồ & Phòng` $\rightarrow$ `Sơ Đồ Phòng Trực Quan` | Thấy P.203 (có khách Bích) và P.103 (Trống xanh) |
| **10**| **Hình 3.63**: Ngoại lệ B2 Đổi phòng sang P.103 | `Lễ Tân & Đặt Phòng` $\rightarrow$ `Danh Sách Đặt Phòng` | Đổi ô Phòng xếp chỗ từ P.203 sang P.103 cho khách Bích |
| **11**| **Hình 3.64**: Ngoại lệ B3 Khóa bảo trì P.203 | `Buồng Phòng & Sự Cố` $\rightarrow$ `Báo Cáo Sự Cố Phòng` | Tạo sự cố P.203, tích chọn "Khóa phòng" |
| **12**| **Hình 3.65**: Ngoại lệ B4 Chuyển giao kỹ thuật | Header Sự cố P.203 $\rightarrow$ Bấm nút | Sinh phiếu bảo trì khẩn cấp 3 sao đỏ cho phòng P.203 |

