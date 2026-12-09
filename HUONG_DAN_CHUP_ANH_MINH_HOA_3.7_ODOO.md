# CẨM NANG HƯỚNG DẪN CHỤP ẢNH MÀN HÌNH MINH CHỨNG 3.7 TRÊN WEB ODOO 19
**QUY TRÌNH ĐIỀU PHỐI DỌN BUỒNG PHÒNG (CHUẨN 100% THEO GIAO DIỆN WEB THỰC TẾ)**

---

## 🧭 CẤU TRÚC THANH MENU TRÊN WEB ODOO (ĐỐI CHIẾU 100% GIAO DIỆN WEB CỦA BẠN)

Từ thanh điều hướng ngang trên cùng của hệ thống:
1. **`Sơ Đồ & Phòng`**: Chứa menu con **`Sơ Đồ Phòng Trực Quan`** và **`Danh Sách Phòng`**.
2. **`Lễ Tân & Đặt Phòng`**: Chứa menu con **`Tìm Phòng Trống Nhanh`** và **`Danh Sách Đặt Phòng`**.
3. **`Buồng Phòng & Sự Cố`**: Chứa menu con **`Bảng Nhiệm Vụ Dọn Phòng`** và **`Báo Cáo Sự Cố Phòng`**.
4. **`Khách Hàng`**: Chứa **`Hồ Sơ Khách Lưu Trú`**.
5. **`Kỹ Thuật & Thiết Bị`**: Chứa **`Thiết Bị Theo Từng Phòng`** và **`Phiếu Sửa Chữa Kỹ Thuật`**.

> **Các nhãn (badge) trạng thái phòng trên Sơ Đồ Phòng Trực Quan:**
> - Màu xanh lá cây: **`Trống`** (Available)
> - Màu xanh ngọc/info: **`Cần dọn`** (Cleaning)
> - Màu đỏ: **`Đang ở`** (Occupied - có icon người đỏ kèm tên khách)
> - Màu vàng: **`Đã đặt`** (Reserved)
> - Màu xám: **`Bảo trì`** (Maintenance)

---

# PHẦN 0: HƯỚNG DẪN CHỤP ẢNH CÁC "HÌNH 3.XX" CHO ĐẶC TẢ THƯ VIỆN DỮ LIỆU (3.7.2.2)

Trong mục **3.7.2.2 Đặc tả thư viện dữ liệu**, dưới mỗi bảng thuộc tính đều cần có 1 ảnh chụp màn hình thực tế trên Odoo kèm caption **`Hình 3.xx: ...`**:

### 📸 Hình 3.xx (a): Dữ liệu nhiệm vụ buồng phòng
* **Caption chuẩn:** `Hình 3.xx: Dữ liệu nhiệm vụ buồng phòng`
* **Vị trí trong báo cáo:** Đặt ngay bên dưới Bảng đặc tả thuộc tính của mục *a. Nhiệm vụ buồng phòng*.
* **Đường dẫn Menu trên Web:** 
  Menu ngang $\rightarrow$ **`Buồng Phòng & Sự Cố`** $\rightarrow$ chọn **`Nhiệm Vụ Dọn Phòng`** (URL: `http://localhost:8069/odoo/action-420`).
* **Thao tác chụp:** Chuyển sang dạng xem **Danh sách (List view)** hoặc để dạng **Kanban** hiển thị danh sách các thẻ nhiệm vụ dọn phòng có mã HK/..., số phòng, loại công việc, nhân viên phụ trách và trạng thái.

### 📸 Hình 3.xx (b): Dữ liệu định mức vật tư tiêu hao buồng phòng
* **Caption chuẩn:** `Hình 3.xx: Dữ liệu định mức vật tư tiêu hao buồng phòng`
* **Vị trí trong báo cáo:** Đặt ngay bên dưới Bảng đặc tả thuộc tính của mục *b. Định mức vật tư tiêu hao*.
* **Đường dẫn Menu trên Web:** 
  Menu ngang $\rightarrow$ **`Cấu Hình`** $\rightarrow$ chọn **`Định Mức Vật Tư Tiêu Hao`** (URL: `http://localhost:8069/odoo/action-425`).
* **Thao tác chụp:** Chụp bảng danh sách các dòng định mức cấp phát vật tư tiêu hao (ví dụ: Phòng đôi - Bộ bàn chải & kem đánh răng: 2.0; Dầu gội: 2.0; Nước suối: 2.0...).

### 📸 Hình 3.xx (c): Dữ liệu chi tiết vật tư đã tiêu hao cho lượt dọn
* **Caption chuẩn:** `Hình 3.xx: Dữ liệu chi tiết vật tư đã tiêu hao cho lượt dọn`
* **Vị trí trong báo cáo:** Đặt ngay bên dưới Bảng đặc tả thuộc tính của mục *c. Chi tiết vật tư đã tiêu hao cho lượt dọn*.
* **Đường dẫn Menu trên Web:** 
  Mở bất kỳ nhiệm vụ dọn phòng nào đã hoàn thành (ví dụ nhiệm vụ `HK/2026/00040` phòng `P.104`) $\rightarrow$ Click chọn tab **`Vật Tư Tiêu Hao (Kho)`**.
* **Thao tác chụp:** Chụp rõ bảng danh sách vật tư đã tiêu hao hiển thị các cột: *Vật tư (Sản phẩm), Số lượng xuất, ĐVT, Thời điểm xuất dùng*.

---

# PHẦN 1: HƯỚNG DẪN CHỤP 8 BƯỚC QUY TRÌNH CHÍNH (3.7.3.1)

---

### 📸 BƯỚC 1: Lễ tân mở đơn đặt phòng và bấm nút "Trả Phòng"
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ bấm chọn **`Lễ Tân & Đặt Phòng`** $\rightarrow$ chọn **`Danh Sách Đặt Phòng`**.
* **Thao tác thực hiện:**
  1. Trong danh sách đơn đặt phòng, tìm và click mở đơn đang ở trạng thái **`Nhận phòng` / `Đang lưu trú`** (Ví dụ: Đơn đặt phòng của khách **`Nguyễn Văn An`** phòng **`P.104`** hoặc khách **`Nguyễn Kim Ngân`** phòng **`P.202`**).
  2. Màn hình mở ra form **Phiếu Đặt Phòng**.
  3. Rê chuột vào nút **`Trả Phòng`** (nút màu vàng cam `btn-warning` nằm trên thanh Header góc trên bên trái).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Tiêu đề: **Phiếu Đặt Phòng** kèm mã đơn (ví dụ: `BKG/2026/000xx`).
  - Tên khách hàng (ví dụ: `Nguyễn Văn An`), số phòng (`P.104`).
  - Thanh trạng thái (statusbar) ở góc phải đang ở mốc **`Nhận phòng`** (Check-in).
  - Nút bấm **`Trả Phòng`** màu vàng cam ở góc trái Header.
* **Vị trí khoanh đỏ:** Nút **"Trả Phòng"** và ô **Phòng: P.104**.

---

### 📸 BƯỚC 2: Sơ đồ phòng trực quan tự động đổi sang "Cần dọn" (màu xanh ngọc)
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ bấm chọn **`Sơ Đồ & Phòng`** $\rightarrow$ chọn **`Sơ Đồ Phòng Trực Quan`**.
* **Thao tác thực hiện:**
  - Nhìn vào cột **`Tầng 1 (5)`** tìm ô phòng **`P.104`** (hoặc tầng tương ứng với phòng bạn vừa làm thủ tục trả phòng).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Toàn cảnh giao diện **Sơ Đồ Phòng Trực Quan** chia theo các cột Tầng 1, Tầng 2, Tầng 3.
  - Ô phòng **`P.104`** hiển thị badge **`Cần dọn`** màu xanh ngọc (Cyan/Light Blue).
  - Tên khách hàng cũ đã được xóa bỏ khỏi ô phòng (phòng chuyển sang diện chờ làm vệ sinh).
* **Vị trí khoanh đỏ:** Ô thẻ phòng **`P.104`** với nhãn **`Cần dọn`**.

---

### 📸 BƯỚC 3: Hệ thống tự sinh nhiệm vụ mới ở cột "Chờ xử lý" trên Bảng Nhiệm Vụ Dọn Phòng
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ bấm chọn **`Buồng Phòng & Sự Cố`** $\rightarrow$ chọn **`Bảng Nhiệm Vụ Dọn Phòng`**.
* **Thao tác thực hiện:**
  - Hệ thống mở bảng Kanban với 4 cột giai đoạn: **`Chờ xử lý`** | **`Đang dọn dẹp`** | **`Đã sạch & Sẵn sàng`** | **`Đã hủy`**.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Ở cột ngoài cùng bên trái **`Chờ xử lý`**, xuất hiện một thẻ nhiệm vụ mới:
    - Mã nhiệm vụ tự sinh: dạng **`HK/2026/0000x`**.
    - Số phòng: **`P.104`**.
    - Loại công việc: **`Dọn phòng sau khi khách trả (Check-out)`**.
    - Mức độ ưu tiên: **2 ngôi sao màu đỏ / Khẩn cấp** *(do hệ thống tự động gán khi có sự kiện trả phòng)*.
    - Mã đơn liên quan: liên kết đúng mã đơn `BKG/...` vừa trả.
* **Vị trí khoanh đỏ:** Thẻ nhiệm vụ `HK/...` phòng `P.104` ở cột **Chờ xử lý** và biểu tượng **2 sao ưu tiên đỏ**.

---

### 📸 BƯỚC 4: Mở nhiệm vụ, gán nhân viên dọn phòng và thiết lập hạn hoàn thành
* **Thao tác thực hiện:**
  1. Click trực tiếp vào thẻ nhiệm vụ `HK/2026/0000x` ở Bước 3 để mở Form chi tiết.
  2. Tại trường **`Nhân viên dọn phòng`**: Chọn nhân viên phụ trách (ví dụ: `Administrator` hoặc tài khoản nhân viên buồng phòng).
  3. Tại trường **`Hạn hoàn thành`**: Chọn giờ cần hoàn thành (ví dụ: cộng thêm 30-45 phút).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Form **Nhiệm Vụ Dọn Phòng** với mã `HK/2026/0000x`.
  - Ô `Phòng`: `P.104`.
  - Ô `Nhân viên dọn phòng`: Đã có tên nhân sự được chỉ định.
  - Ô `Hạn hoàn thành`: Đã có mốc giờ cụ thể.
  - Ô `Đơn đặt phòng liên quan`: Mã đơn `BKG/...`.
* **Vị trí khoanh đỏ:** Trường **Nhân viên dọn phòng** và **Hạn hoàn thành**.

---

### 📸 BƯỚC 5: Bấm "Bắt Đầu Dọn Dẹp" chuyển trạng thái sang "Đang dọn dẹp"
* **Thao tác thực hiện:**
  - Trên thanh Header góc trên bên trái của form nhiệm vụ, bấm nút **`Bắt Đầu Dọn Dẹp`** (nút màu tím/xanh đậm `btn-primary`).
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Thanh trạng thái (statusbar) ở góc phải trên nhảy từ mốc *Chờ xử lý* sang mốc **`Đang dọn dẹp`**.
  - Nút mới xuất hiện trên Header: **`Hoàn Thành (Phòng Sạch)`** (nút màu xanh lá cây `btn-success`).
* **Vị trí khoanh đỏ:** Nút **"Bắt Đầu Dọn Dẹp"** (hoặc nút **"Hoàn Thành (Phòng Sạch)"** vừa xuất hiện) và mốc statusbar **"Đang dọn dẹp"**.

---

### 📸 BƯỚC 6: Hoàn tất dọn dẹp và bấm "Hoàn Thành (Phòng Sạch)"
* **Thao tác thực hiện:**
  - Bấm nút màu xanh lá cây **`Hoàn Thành (Phòng Sạch)`** trên thanh Header.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Thanh trạng thái (statusbar) chuyển sang mốc cuối cùng: **`Đã sạch & Sẵn sàng`** (Done).
  - Các nút hành động dọn dẹp biến mất khỏi header, chỉ còn nút in hoặc hủy.
* **Vị trí khoanh đỏ:** Mốc statusbar **"Đã sạch & Sẵn sàng"**.

---

### 📸 BƯỚC 7: Sơ đồ phòng trực quan tự động đổi sang "Trống" (màu xanh lá)
* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ bấm chọn **`Sơ Đồ & Phòng`** $\rightarrow$ chọn **`Sơ Đồ Phòng Trực Quan`**.
* **Thao tác thực hiện:**
  - Quan sát lại ô phòng **`P.104`** ở cột Tầng 1.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Ô phòng **`P.104`** đã chuyển sang badge **`Trống`** màu xanh lá cây (Success) giống như các phòng P.101, P.102, P.103.
  - Phòng hoàn toàn sạch sẽ, sẵn sàng đón khách lưu trú mới.
* **Vị trí khoanh đỏ:** Ô phòng **`P.104`** với nhãn **`Trống`** màu xanh lá cây.

---

### 📸 BƯỚC 8: Kiểm tra Tab "Vật Tư Tiêu Hao (Kho)" và thông báo tự động trên Chatter
* **Đường dẫn Menu trên Web:** 
  Menu **`Buồng Phòng & Sự Cố`** $\rightarrow$ **`Bảng Nhiệm Vụ Dọn Phòng`** $\rightarrow$ mở lại form nhiệm vụ `HK/...` vừa hoàn tất.
* **Thao tác thực hiện:**
  1. Click chọn tab **`Vật Tư Tiêu Hao (Kho)`** ở notebook bên dưới.
  2. Kéo màn hình để thấy song song cả bảng vật tư và khung **Chatter** bên phải.
* **Chi tiết CẦN THẤY RÕ trên ảnh chụp:**
  - Trong bảng **Vật Tư Tiêu Hao (Kho)**: Hiển thị danh sách các món đồ tiêu hao đã tự động trừ theo định mức (Bàn chải, Dầu gội, Nước suối... kèm số lượng).
  - Bên khung **Chatter**: Có dòng tin nhắn tự động từ hệ thống:
    *`"Đã tự động xuất tiêu hao vật tư buồng phòng theo định mức: Bàn chải...: 2, Dầu gội...: 2, Nước suối...: 2"`*
* **Vị trí khoanh đỏ:** Bảng danh sách vật tư đã xuất và dòng thông báo tương ứng trên Chatter.

---

# PHẦN 2: HƯỚNG DẪN CHỤP 2 TRƯỜNG HỢP NGOẠI LỆ (3.7.3.2)

---

### 📸 NGOẠI LỆ 1: Dọn phòng khách đang ở (Stay-over / Turn-down)

#### Ảnh 1a: Tạo nhiệm vụ dọn phòng thủ công cho phòng có khách
* **Đường dẫn Menu:** **`Buồng Phòng & Sự Cố`** $\rightarrow$ **`Bảng Nhiệm Vụ Dọn Phòng`** $\rightarrow$ bấm nút **`Mới`** (góc trên bên trái).
* **Thao tác điền form:**
  - `Phòng`: Chọn một phòng **đang có khách lưu trú** (ví dụ: phòng `P.202` của khách `Nguyễn Kim Ngân` trên sơ đồ của bạn).
  - `Loại công việc`: Click chọn **`Dọn phòng khách đang ở (Stay-over)`** *(hoặc `Chỉnh trang phòng buổi tối (Turn-down)`)*.
  - Bấm nút **`Bắt Đầu Dọn Dẹp`**.
* **Chi tiết CẦN THẤY RÕ:**
  - Form nhiệm vụ mới với trường `Loại công việc` là **`Dọn phòng khách đang ở (Stay-over)`**.
  - Thanh trạng thái đang ở mốc **`Đang dọn dẹp`**.
* **Vị trí khoanh đỏ:** Ô `Loại công việc` và mốc `Đang dọn dẹp`.

#### Ảnh 1b: Kiểm tra Sơ đồ phòng trực quan vẫn giữ nguyên khách lưu trú
* **Đường dẫn Menu:** **`Sơ Đồ & Phòng`** $\rightarrow$ **`Sơ Đồ Phòng Trực Quan`**.
* **Chi tiết CẦN THẤY RÕ:**
  - Ô phòng **`P.202`** **vẫn giữ nguyên biểu tượng người màu đỏ và tên khách Nguyễn Kim Ngân**.
  - Chứng minh logic code chuẩn xác: Việc dọn dẹp định kỳ trong ngày không làm mất thông tin khách đang ở và không chuyển phòng về trạng thái trống.
* **Vị trí khoanh đỏ:** Ô phòng **`P.202`** trên sơ đồ phòng.

---

### 📸 NGOẠI LỆ 2: Hủy nhiệm vụ dọn phòng

* **Đường dẫn Menu trên Web:** 
  Menu ngang trên cùng $\rightarrow$ bấm chọn **`Buồng Phòng & Sự Cố`** $\rightarrow$ chọn **`Nhiệm Vụ Dọn Phòng`** (hoặc truy cập URL: `http://localhost:8069/odoo/action-420`).

#### Ảnh 2a: Thao tác bấm nút "Hủy Nhiệm Vụ"
* **Đường dẫn Menu:** **`Buồng Phòng & Sự Cố`** $\rightarrow$ **`Nhiệm Vụ Dọn Phòng`** $\rightarrow$ Click mở 1 nhiệm vụ bất kỳ đang ở cột **`Chờ xử lý`** (ví dụ: `HK/2026/00036` phòng `P.401` hoặc `HK/2026/00010` phòng `P.103`).
* **Thao tác thực hiện:**
  - Mở một nhiệm vụ dọn phòng bất kỳ đang ở cột *Chờ xử lý* hoặc *Đang dọn dẹp*.
  - Rê chuột vào nút **`Hủy Nhiệm Vụ`** trên thanh Header (nút nằm cạnh nút Bắt Đầu Dọn Dẹp / Hoàn Thành).
* **Chi tiết CẦN THẤY RÕ:** Nút bấm **`Hủy Nhiệm Vụ`** trên thanh Header góc trên bên trái.
* **Vị trí khoanh đỏ:** Nút **"Hủy Nhiệm Vụ"**.

#### Ảnh 2b: Trạng thái chuyển sang "Đã hủy" và không trừ vật tư
* **Thao tác thực hiện:**
  - Bấm nút **`Hủy Nhiệm Vụ`** xong, hệ thống chuyển sang trạng thái đã hủy.
  - Click chọn tab **`Vật Tư Tiêu Hao (Kho)`**.
  - Chụp lại toàn bộ form nhiệm vụ.
* **Chi tiết CẦN THẤY RÕ:**
  - Badge trạng thái ở góc trên bên phải hiển thị **`Đã hủy`** (màu xám / cancel).
  - Tab **`Vật Tư Tiêu Hao (Kho)`**: Bảng hoàn toàn **trống trơn**, không có bất kỳ dòng vật tư nào bị trừ kho.
* **Vị trí khoanh đỏ:** Badge **"Đã hủy"** và bảng vật tư trống trơn.

---

## 📋 BẢNG CHECKLIST TỔNG HỢP ẢNH CẦN CHỤP CHO MỤC 3.7

| STT | Tên ảnh chụp | Đường dẫn menu chính xác trên web | Thao tác trọng tâm |
| :---: | :--- | :--- | :--- |
| **1** | Bước 1: Bấm Trả Phòng | `Lễ Tân & Đặt Phòng` $\rightarrow$ `Danh Sách Đặt Phòng` | Mở đơn phòng P.104, thấy nút "Trả Phòng" |
| **2** | Bước 2: Phòng P.104 Cần dọn | `Sơ Đồ & Phòng` $\rightarrow$ `Sơ Đồ Phòng Trực Quan` | Ô P.104 hiện badge "Cần dọn" màu xanh ngọc |
| **3** | Bước 3: Nhiệm vụ HK tự sinh | `Buồng Phòng & Sự Cố` $\rightarrow$ `Bảng Nhiệm Vụ Dọn Phòng` | Thẻ HK/... phòng P.104 ở cột Chờ xử lý, 2 sao đỏ |
| **4** | Bước 4: Gán nhân viên | Form Nhiệm Vụ HK/... | Điền Nhân viên dọn phòng & Hạn hoàn thành |
| **5** | Bước 5: Bắt Đầu Dọn Dẹp | Form Nhiệm Vụ HK/... | Bấm Bắt đầu, statusbar nhảy "Đang dọn dẹp" |
| **6** | Bước 6: Hoàn Thành | Form Nhiệm Vụ HK/... | Bấm Hoàn thành, statusbar nhảy "Đã sạch & Sẵn sàng" |
| **7** | Bước 7: Phòng P.104 Trống | `Sơ Đồ & Phòng` $\rightarrow$ `Sơ Đồ Phòng Trực Quan` | Ô P.104 chuyển sang badge "Trống" màu xanh lá |
| **8** | Bước 8: Vật tư & Chatter | Form Nhiệm Vụ HK/... | Tab Vật tư tiêu hao có dữ liệu & Chatter có thông báo |
| **9** | Ngoại lệ 1a: Tạo Stay-over | `Bảng Nhiệm Vụ Dọn Phòng` $\rightarrow$ bấm Mới | Chọn loại "Dọn phòng khách đang ở (Stay-over)" |
| **10**| Ngoại lệ 1b: Phòng vẫn có khách | `Sơ Đồ & Phòng` $\rightarrow$ `Sơ Đồ Phòng Trực Quan` | Ô phòng P.202 vẫn giữ icon đỏ và tên khách |
| **11**| Ngoại lệ 2a: Nút Hủy Nhiệm Vụ | Form Nhiệm Vụ HK/... | Thấy nút "Hủy Nhiệm Vụ" trên thanh Header |
| **12**| Ngoại lệ 2b: Trạng thái Đã hủy | Form Nhiệm Vụ HK/... | Badge "Đã hủy" (xám), tab vật tư trống trơn |
