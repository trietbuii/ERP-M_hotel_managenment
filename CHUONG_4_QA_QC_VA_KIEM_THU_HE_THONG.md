# CHƯƠNG 4. ĐẢM BẢO CHẤT LƯỢNG (QA) VÀ KIỂM THỬ HỆ THỐNG (QC)

> **Hệ thống kiểm thử:** M-Hotel ERP trên nền tảng Odoo 19 Community Edition + PostgreSQL 15 (Dockerized)  
> **Cơ sở dữ liệu kiểm thử:** `mhotel_dev` (`Khách Sạn M — Cơ sở 1 Gia Lai` & `M-Hotel Vũng Tàu`)  
> **Người phụ trách QA/QC & DevOps:** Nguyễn Quốc Triệu (cùng kiểm thử chéo liên phòng ban của Nhóm 12)  
> **Kết quả kiểm thử tổng hợp:** **20/20 Unit Tests tự động PASS (100%)** | **20/20 Tài khoản xác thực HTTP PASS** | **16/16 Kịch bản UAT nghiệp vụ PASS**

---

## 4.1. Tổng quan Chiến lược Đảm bảo Chất lượng (QA) & Kiểm soát Chất lượng (QC)

Trong quá trình triển khai hệ thống Hoạch định Nguồn lực Doanh nghiệp (ERP) cho chuỗi **Khách Sạn M (M-Hotel)**, nhóm thực hiện áp dụng song song hai trụ cột **QA (*Quality Assurance*)** và **QC (*Quality Control*)** theo mô hình kiểm thử chữ V (*V-Model*) gồm 4 cấp độ:

1. **QA — Đảm bảo chất lượng (Phòng ngừa lỗi theo chuẩn mực & quy trình):** Thiết lập quy chuẩn kỹ thuật Odoo 19, chuẩn hóa sơ đồ nghiệp vụ BPMN theo hướng *System-Oriented*, rà soát tính hợp lý của dữ liệu nền (*Master Data*), thiết lập quy trình cô lập phân quyền RBAC và cơ chế đóng gói Docker + sao lưu phục hồi dữ liệu định kỳ.
2. **QC — Kiểm soát chất lượng (Kiểm thử phát hiện & xử lý lỗi sản phẩm):** Triển khai đồng thời **Kiểm thử tự động (*Automated Unit Tests*)** ở tầng logic ORM/ràng buộc nghiệp vụ và **Kiểm thử thủ công (*Integration, RBAC Security & UAT*)** trên giao diện web trực tiếp theo 14 quy trình nghiệp vụ của 6 phòng ban.

**Bảng 4.1: Phân tách 4 cấp độ kiểm thử áp dụng cho hệ thống M-Hotel ERP**

| Cấp độ kiểm thử | Phạm vi & Mục tiêu | Công cụ / Phương pháp | Số lượng / Tiêu chí đạt |
| :--- | :--- | :--- | :--- |
| **1. Unit Testing** *(Kiểm thử đơn vị tự động)* | Kiểm tra hàm tính giá phòng, chống trùng lịch, vòng đời trạng thái buồng phòng, trừ kho định mức, ràng buộc dữ liệu & logic RBAC. | Odoo Test Runner (`TransactionCase`, `--test-tags`) | **20 test cases**, đạt **100% Pass (0 failed, 0 error)** |
| **2. Integration Testing** *(Kiểm thử tích hợp liên phân hệ)* | Kiểm tra luồng dữ liệu tự động giữa `m_hotel_booking` $\rightarrow$ `m_hotel_housekeeping` $\rightarrow$ `m_hotel_inventory` $\rightarrow$ `account` $\rightarrow$ `maintenance` $\rightarrow$ `m_hotel_report`. | Kịch bản liên phòng ban trên dữ liệu thực tế `mhotel_dev` | Dữ liệu đồng bộ tức thời, không phát sinh lỗi khóa ngoại / quyền truy cập |
| **3. Security & RBAC Testing** *(Kiểm thử phân quyền & đa chi nhánh)* | Kiểm tra cô lập App Switcher, menu, nút bấm thao tác, quyền CRUD và Record Rules theo chi nhánh cho 6 vai trò bộ phận. | Đăng nhập kiểm thử 6 vai trò & xác thực HTTP `/web/session/authenticate` | **6/6 bộ phận** cô lập đúng vai trò; **20/20 tài khoản** đăng nhập hợp lệ |
| **4. UAT & Data QA** *(Kiểm thử chấp nhận & Rà soát dữ liệu)* | Kiểm tra 14 quy trình nghiệp vụ thực tế, xử lý ngoại lệ, giao diện tiếng Việt, tính hợp lý của Master Data & đối chiếu số liệu báo cáo. | Kịch bản kiểm thử UAT & truy vấn đối soát PostgreSQL | **16/16 kịch bản UAT Pass**, `0` tồn kho âm, bảo toàn `31` phòng & giá phòng |

---

## 4.2. Hoạt động Đảm bảo Chất lượng (QA — Quality Assurance)

### 4.2.1. Chuẩn hóa kỹ thuật nền tảng Odoo 19 & Kiến trúc Module

- **Tuân thủ RelaxNG Schema & ORM Odoo 19:** Toàn bộ các file XML View trong 7 module backend đã chuyển đổi từ thẻ `<tree>` cũ sang `<list>`, loại bỏ các thuộc tính tìm kiếm lỗi thời (`expand="0"`, `string` trên `<group>` trong `<search>`), sử dụng `models.Constraint` thay thế `_sql_constraints` kiểu cũ và dùng `res.groups.privilege` (`privilege_id`) cho nhóm quyền người dùng.
- **Chuẩn hóa kiến trúc phân rã module:** Tách bạch rõ ràng trách nhiệm giữa `m_hotel_base` (dữ liệu nền & RBAC), `m_hotel_booking` (đặt phòng & hóa đơn), `m_hotel_housekeeping` (buồng phòng & sự cố), `m_hotel_inventory` (định mức vật tư), `m_hotel_asset` (thiết bị & bảo trì), `m_hotel_report` (SQL View Pivot/Graph) và `m_hotel` (meta-package).

### 4.2.2. Chuẩn hóa Nghiệp vụ BPMN & Dữ liệu nền (Master Data QA)

- **Kiểm soát chuẩn System-Oriented BPMN:** Đối chiếu toàn bộ 14 quy trình từ Chương 3 với mã nguồn thực tế, đảm bảo mỗi BPMN chỉ phục vụ đúng 1 quy trình nguyên tử theo đúng phân quyền phòng ban, tách biệt *User Task* và *Service Task*.
- **Kiểm định Master Data sát thực tế doanh nghiệp:** Rà soát và tinh gọn dữ liệu tại **Khách Sạn M (Cơ sở 1 - Gia Lai, 13 phòng)** theo đúng quy mô vừa và nhỏ:
  - Loại bỏ toàn bộ dịch vụ nghỉ dưỡng xa xỉ từ dữ liệu thử nghiệm ban đầu (*Massage Body, Buffet sáng Á-Âu, Set Trà chiều ban công, Nước khoáng Perrier*) và lưu trữ (`active = False`) **14 dịch vụ món tự nấu / thuê xe máy** (*Phở khô/Bún bò, Cơm đặc sản/Cơm phần, Cháo, Bánh mì ốp la, Nước cam vắt, Thuê xe máy Wave/Vision...*) không phù hợp mô hình không có Bộ phận Bếp; chỉ giữ **27 sản phẩm/dịch vụ đang hoạt động** gồm **12 mặt hàng Minibar đóng gói sẵn**, **7 vật tư tiêu hao buồng phòng**, **5 dịch vụ thuê ngoài & đồ uống tại quầy** (*Giặt ủi, Đưa đón sân bay Pleiku/Bến xe, Cà phê/trà tại quầy*) và **3 khoản phụ thu/đền bù**.
  - Chuẩn hóa **23 trang thiết bị phòng** hợp lý với phân khúc vừa và nhỏ (tất cả có Serial chuẩn hóa như `DAIKIN-15-104-GL`), đồng thời đặt tên toàn bộ địa điểm kho nội bộ sang tiếng Việt rõ ràng: **`Gia Lai/Kho Tổng`**, **`Gia Lai/Kho Tổng/Tủ Minibar`**, **`Gia Lai/Kho Tổng/Kệ Buồng Phòng`** và **`Vũng Tàu/Kho Tổng`**.
  - **Kiểm tra bất biến dữ liệu phòng:** Xác minh sau mọi đợt chuẩn hóa không làm sai lệch cấu trúc **13 phòng Cơ sở 1 (Gia Lai) + 18 phòng Cơ sở 2 (Vũng Tàu) = 31 phòng đang hoạt động**, **8 bản ghi hạng phòng thuộc 6 mã chuẩn (`DON`, `DOI`, `BA`, `TAPTHE`, `GD`, `APMAI`)** và đơn giá phòng niêm yết.

### 4.2.3. Hạ tầng Docker & Cơ chế Sao lưu / Phục hồi (Backup & Recovery QA)

- Toàn bộ hệ thống được đóng gói bằng `Docker Compose` (`odoo:19` + `postgres:15`) trong [compose.yaml](file:///home/trietbui/Documents/HK5/Hoach_Dinh/ERP-M_hotel_managenment/M-Hotel_Docker/compose.yaml), tách biệt volume dữ liệu (`db-data`, `odoo-data`), đảm bảo chạy đồng nhất trên máy trạm của mọi thành viên và khi demo trước giảng viên.
- Thiết lập quy trình sao lưu toàn bộ cơ sở dữ liệu `mhotel_dev` trước mỗi đợt thay đổi lớn bằng `pg_dump` ra file [backup_mhotel_dev.sql](file:///home/trietbui/Documents/HK5/Hoach_Dinh/ERP-M_hotel_managenment/M-Hotel_Docker/backup_mhotel_dev.sql) (`22 MB`) và quản lý phiên bản mã nguồn trên GitHub.

---

## 4.3. Kiểm thử Tự động (Automated Unit Tests — QC Kỹ thuật)

### 4.3.1. Phương pháp và Lệnh thực thi kiểm thử

Bộ kiểm thử tự động được viết bằng `odoo.tests.common.TransactionCase` (mỗi test case chạy trong một transaction độc lập và tự rollback sau khi hoàn tất để không làm bẩn dữ liệu sản xuất). Lệnh chạy toàn bộ bộ test trên container `m-hotel-web`:

```bash
docker exec -i m-hotel-web odoo -c /etc/odoo/odoo.conf -d mhotel_dev --http-port=8070 \
  --test-tags /m_hotel_base,/m_hotel_booking,/m_hotel_housekeeping,/m_hotel_inventory \
  --stop-after-init
```

### 4.3.2. Kết quả tổng hợp theo Module

**Bảng 4.2: Thống kê kết quả thực thi Unit Tests trên Odoo 19 (`mhotel_dev`)**

| Module kiểm thử | File mã nguồn kiểm thử | Số Test Case (`test_*`) | Bộ đếm `odoo.tests.stats` * | Thời gian chạy | Số truy vấn SQL | Kết quả |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `m_hotel_base` | `tests/test_rbac_ui.py` | 3 | 5 tests | 0.90s | 1,100 | **0 failed, 0 error(s)** |
| `m_hotel_booking` | `tests/test_hotel_workflow.py` | 10 | 12 tests | 2.78s | 1,345 | **0 failed, 0 error(s)** |
| `m_hotel_housekeeping` | `tests/test_housekeeping.py` | 3 | 5 tests | 0.31s | 91 | **0 failed, 0 error(s)** |
| `m_hotel_inventory` | `tests/test_inventory.py` | 4 | 6 tests | 1.25s | 727 | **0 failed, 0 error(s)** |
| **Tổng cộng (`result`)** | **4 bộ test tự động** | **20** | **20 test cases** | **5.24s** | **3,263** | **100% PASS** |

> *Ghi chú:* Trong log `odoo.tests.stats`, mỗi module cộng thêm 2 bộ đếm thiết lập/nạp class của Odoo Test Runner (`5 + 12 + 5 + 6 = 28`), trong khi dòng tổng kết `odoo.tests.result` báo cáo chính xác **20 test cases** (`3 + 10 + 3 + 4`), với **0 failed, 0 error(s)**.

### 4.3.3. Bảng chi tiết 20 Kịch bản Unit Test Tự động

**Bảng 4.3: Danh sách chi tiết 20 Automated Test Cases đã kiểm chứng**

| Mã TC | Tên hàm Test (`Method`) | Module | Nội dung & Kịch bản kiểm thử | Kết quả mong đợi | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | `test_01_department_matrix_seeded` | `m_hotel_base` | Kiểm tra nạp đủ 6 bản ghi ma trận bộ phận (`hotel.department.role`), đếm nhân sự thuộc Ban Giám Đốc và mở action danh sách nhân sự. | Tồn tại đủ 6 mã vai trò; `user_count >= 1`; action trả về model `res.users`. | **PASS** |
| **TC-02** | `test_02_role_switching_cleans_old_functional_groups` | `m_hotel_base` | Tạo nhân viên mới ở vai trò Kho (`stock`), sau đó chuyển sang Buồng phòng (`housekeeping`) qua trường `hotel_role`. | Tự động gỡ `group_hotel_stock`, `stock.group_stock_user`, `purchase.group_purchase_user` và cấp `group_hotel_housekeeping`. | **PASS** |
| **TC-03** | `test_03_branch_scope_and_room_master_protection` | `m_hotel_base` | Nhân viên Buồng phòng đổi trạng thái phòng sang `cleaning` và thử sửa `price_night`; kiểm tra nút cấp/thu hồi đa chi nhánh. | Đổi trạng thái phòng thành công; sửa giá gốc bị chặn (`UserError`); `action_grant_all_branches` / `action_restrict_primary_branch` cập nhật đúng `hotel_branch_scope`. | **PASS** |
| **TC-04** | `test_01_booking_creation_and_totals` | `m_hotel_booking` | Tạo đơn đặt phòng thuê 2 đêm giá `1.000.000 đ/đêm`, tiền cọc `500.000 đ`. | `nights_count = 2`, `amount_room = 2.000.000`, `amount_total = 2.000.000`, `amount_residual = 1.500.000`. | **PASS** |
| **TC-05** | `test_02_folio_services` | `m_hotel_booking` | Thêm dòng dịch vụ vào `hotel.booking.line` (số lượng 3 × `30.000 đ`) trên đơn `1.000.000 đ`. | `amount_services = 90.000`, `amount_total = 1.090.000`. | **PASS** |
| **TC-06** | `test_03_double_booking_prevention` | `m_hotel_booking` | Xác nhận đơn `b1` (ngày `T+5` $\rightarrow$ `T+8`), sau đó xác nhận đơn `b2` trùng khoảng ngày (`T+6` $\rightarrow$ `T+9`) trên cùng phòng. | Hệ thống phát sinh `ValidationError` chặn xác nhận đặt trùng phòng. | **PASS** |
| **TC-07** | `test_04_checkin_checkout_workflow` | `m_hotel_booking` | Thực thi tuần tự `action_confirm()` $\rightarrow$ `action_check_in()` $\rightarrow$ `action_check_out()`. | Trạng thái phòng chuyển chính xác: `reserved` $\rightarrow$ `occupied` (gán tên khách) $\rightarrow$ `cleaning` (xóa tên khách). | **PASS** |
| **TC-08** | `test_05_create_invoice` | `m_hotel_booking` | Gọi `action_create_invoice()` sau khi trả phòng. | Sinh chứng từ `account.move` loại `out_invoice`, gắn `invoice_id`, đơn chuyển sang `invoiced`. | **PASS** |
| **TC-09** | `test_06_minibar_stock_warning` | `m_hotel_booking` | Chọn sản phẩm Minibar có tồn kho `0` với số lượng yêu cầu `3.0` và gọi `_onchange_product_id()`. | Trả về hộp thoại `warning` tiêu đề *"Cảnh Báo Tồn Kho Minibar"*. | **PASS** |
| **TC-10** | `test_07_receptionist_invoice_and_payment` | `m_hotel_booking` | Dùng user quyền **Lễ tân** tạo đơn có cọc `200.000 đ`, check-in/out, tạo hóa đơn `account.move`, bấm vào sổ `action_post()` và đăng ký thanh toán `account.payment.register`. | Hóa đơn tự khấu trừ cọc còn `800.000 đ`, vào sổ `posted`, sau thu tiền `amount_residual = 0.0` và `payment_state` chuyển `paid`/`in_payment`. | **PASS** |
| **TC-11** | `test_08_cross_rent_type_and_wizard_occupied_filter` | `m_hotel_booking` | (a) Phòng đang `occupied` quá hạn check-out khi tìm trên Wizard; (b) Tạo đơn thuê theo giờ đè lên khoảng thời gian đơn thuê theo đêm tương lai. | (a) Wizard loại phòng đang có khách khỏi kết quả trống; (b) Chặn trùng lịch chéo đêm–giờ bằng `ValidationError`. | **PASS** |
| **TC-12** | `test_09_cancel_future_booking_and_block_cleaning_checkin` | `m_hotel_booking` | Hủy đơn đặt tương lai khi phòng đang có khách ở; sau khi check-out thử check-in đơn khác lúc phòng đang `cleaning`. | Hủy đơn tương lai không làm mất `occupied`; cố check-in khi phòng `cleaning` bị chặn bởi `UserError`. | **PASS** |
| **TC-13** | `test_10_checkout_and_invoice_not_blocked_by_checked_out_booking` | `m_hotel_booking` | Khách `b1` trả phòng sớm sau 1 đêm, dọn phòng `available`, nhận khách `b2` vào đêm kế tiếp và xuất hóa đơn cho cả 2 đơn. | Cả `b1` và `b2` đều hoàn tất `invoiced` không bị ràng buộc chéo chặn ngược. | **PASS** |
| **TC-14** | `test_01_housekeeping_task_lifecycle` | `m_hotel_housekeeping` | Khởi tạo nhiệm vụ dọn phòng `pending` $\rightarrow$ `action_start()` $\rightarrow$ `action_complete()`. | Nhiệm vụ chuyển `in_progress` (phòng `cleaning`) $\rightarrow$ `done` (phòng tự về `available`). | **PASS** |
| **TC-15** | `test_02_incident_block_and_resolve` | `m_hotel_housekeeping` | Tạo sự cố `hotel.incident` với `block_room=True` và sau đó bấm `action_resolve()`. | Phòng tự khóa sang `maintenance`; khi khắc phục xong tự mở về `cleaning`. | **PASS** |
| **TC-16** | `test_03_incident_cancel_unlocks_room` | `m_hotel_housekeeping` | Tạo sự cố `block_room=True` rồi bấm `action_cancel()`. | Trạng thái sự cố thành `cancel` và phòng tự mở khóa về `cleaning`. | **PASS** |
| **TC-17** | `test_01_auto_supply_consumption` | `m_hotel_inventory` | Thiết lập định mức `3.0` cho hạng phòng và hoàn thành nhiệm vụ dọn phòng. | Tự động tạo 1 dòng `hotel.task.supply.consumed` đúng sản phẩm và `quantity = 3.0`. | **PASS** |
| **TC-18** | `test_02_company_scoped_norm` | `m_hotel_inventory` | Tạo định mức riêng ở Chi nhánh 2 cho cùng hạng phòng, hoàn thành dọn phòng ở Chi nhánh 1. | Chỉ trừ đúng vật tư thuộc Chi nhánh 1, không lấy nhầm định mức Chi nhánh 2. | **PASS** |
| **TC-19** | `test_03_prevent_duplicate_supply_norm` | `m_hotel_inventory` | Tạo trùng dòng định mức cùng hạng phòng, vật tư, loại công việc và chi nhánh. | Chặn tạo trùng bằng `ValidationError`. | **PASS** |
| **TC-20** | `test_04_positive_quantity_constraint` | `m_hotel_inventory` | Sửa `quantity = 0.0` trên dòng định mức vật tư. | Chặn lưu số lượng $\le 0$ bằng `ValidationError`. | **PASS** |

**Trích xuất nhật ký (Log) chạy kiểm thử thực tế trên Odoo 19:**

```text
2026-12-09 07:22:59,314 90 INFO mhotel_dev odoo.tests.stats: m_hotel_base: 5 tests 0.90s 1100 queries
2026-12-09 07:22:59,314 90 INFO mhotel_dev odoo.tests.stats: m_hotel_booking: 12 tests 2.78s 1345 queries
2026-12-09 07:22:59,314 90 INFO mhotel_dev odoo.tests.stats: m_hotel_housekeeping: 5 tests 0.31s 91 queries
2026-12-09 07:22:59,314 90 INFO mhotel_dev odoo.tests.stats: m_hotel_inventory: 6 tests 1.25s 727 queries
2026-12-09 07:22:59,314 90 INFO mhotel_dev odoo.tests.result: 0 failed, 0 error(s) of 20 tests when loading database 'mhotel_dev'
```

---

## 4.4. Kiểm thử Phân quyền RBAC & Chấp nhận Người dùng (UAT — QC Nghiệp vụ)

### 4.4.1. Kiểm chứng Ma trận Cô lập Giao diện & Xác thực 6 Bộ phận

Nhóm thực hiện kiểm thử trực tiếp trên giao diện và thông qua Odoo Registry (`ir.ui.menu._visible_menu_ids()`) cùng API `/web/session/authenticate`:
- **Xác thực đăng nhập HTTP:** `20/20` tài khoản (6 tài khoản chuẩn bộ phận + 5 tài khoản viết tắt + `admin` + 8 tài khoản cá nhân thành viên) trả về `uid` hợp lệ (**100% Pass**).
- **Cô lập giao diện App Switcher & Menu M-Hotel theo 6 bộ phận:**

**Bảng 4.4: Kết quả kiểm chứng phân quyền hiển thị giao diện thực tế trên `mhotel_dev`**

| Tài khoản kiểm thử | App Switcher hiển thị | Phân mục trong `Khách Sạn (M-Hotel)` | Kiểm tra cô lập & Bảo mật dữ liệu | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **`bangiamdoc`** *(Ban Giám Đốc)* | `Khách Sạn (M-Hotel)`, `Thảo luận`, `Liên hệ`, `Hóa đơn`, `Mua hàng`, `Tồn kho`, `Bảo dưỡng`, `Cài đặt` *(8 apps)* | Đầy đủ 10 phân mục kể cả `Phân Quyền & Nhân Sự` và `Cấu Hình` | Truy cập hợp nhất cả 2 chi nhánh (*Gia Lai* & *Vũng Tàu*), sửa được cấu hình gốc phòng & giá phòng. | **PASS** |
| **`bophanletan`** *(Lễ tân)* | `Khách Sạn (M-Hotel)`, `Thảo luận`, `Liên hệ`, `Hóa đơn` *(4 apps)* | `Sơ Đồ & Phòng`, `Lễ Tân & Đặt Phòng`, `Khách Hàng` | Ẩn Bảng dọn phòng, Kỹ thuật, Kho, Báo cáo quản trị, Cấu hình; không sửa được giá gốc phòng. | **PASS** |
| **`bophanbuongphong`** *(Buồng phòng)* | `Khách Sạn (M-Hotel)`, `Thảo luận` *(2 apps)* | `Sơ Đồ & Phòng` (chỉ Sơ đồ trực quan), `Buồng Phòng & Sự Cố` | Ẩn hoàn toàn Đặt phòng, Khách hàng (CCCD), Hóa đơn, Kho, Kỹ thuật, Báo cáo; chỉ thao tác dọn buồng & báo sự cố. | **PASS** |
| **`bophankythuat`** *(Kỹ thuật)* | `Khách Sạn (M-Hotel)`, `Thảo luận`, `Bảo dưỡng` *(3 apps)* | `Sơ Đồ & Phòng` (chỉ Sơ đồ trực quan), `Kỹ Thuật & Thiết Bị` | Ẩn nút mở bán phòng trên Sơ đồ; ẩn Đặt phòng, Khách hàng, Kho, Hóa đơn; tạo/sửa `maintenance.equipment` & `maintenance.request`. | **PASS** |
| **`bophankho`** *(Kho & Mua hàng)* | `Khách Sạn (M-Hotel)`, `Thảo luận`, `Liên hệ`, `Mua hàng`, `Tồn kho` *(5 apps)* | `Kho & Vật Tư` *(5 menu: Định mức, Nhật ký xuất, Vật tư & Minibar, RFQ/PO, Nhập xuất kho)* | Ẩn hoàn toàn Sơ đồ phòng, Đặt phòng, Buồng phòng, Kỹ thuật, Hóa đơn tài chính & Báo cáo doanh thu. | **PASS** |
| **`bophantaichinhketoan`** *(Kế toán)* | `Khách Sạn (M-Hotel)`, `Thảo luận`, `Liên hệ`, `Hóa đơn` *(4 apps)* | `Tài Chính & Kế Toán` *(INV, BILL, Đối soát đặt phòng chỉ đọc)*, `Báo Cáo & Phân Tích` | Xem báo cáo & hóa đơn cả 2 chi nhánh; ẩn nút thao tác Check-in/out; ẩn Buồng phòng, Kỹ thuật, Kho, Cấu hình. | **PASS** |

### 4.4.2. Bộ Kịch bản Kiểm thử Chấp nhận Người dùng (UAT) cho 14 Quy trình

**Bảng 4.5: Kết quả kiểm thử UAT theo quy trình nghiệp vụ & tình huống ngoại lệ**

| Mã UAT | Quy trình nghiệp vụ | Kịch bản kiểm thử thực tế trên Odoo 19 | Kết quả đạt được & Đối chiếu DB | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **UAT-01** | Đặt phòng (`3.2`) | Dùng `Tìm Phòng Trống Nhanh` lọc phòng theo đêm/giờ $\rightarrow$ `Đặt Phòng Này Ngay` $\rightarrow$ nhập cọc $\rightarrow$ `Xác Nhận Giữ Phòng`. | Sinh mã `HB/2026/...`, tự áp giá mùa/lễ hoặc giá chuẩn, phòng đổi vàng (`reserved`), trừ tiền cọc đúng vào `Còn lại thanh toán`. | **PASS** |
| **UAT-02** | Ngoại lệ trùng lịch (`3.2`) | Đặt mới 1 đơn theo giờ đè vào khung giờ của đơn thuê đêm đã xác nhận trên cùng phòng. | Hệ thống bật hộp thoại lỗi `ValidationError` báo rõ mã đơn bị trùng, chặn lưu xác nhận. | **PASS** |
| **UAT-03** | Nhận phòng (`3.3`) | Mở đơn `Đã xác nhận`, nhập CCCD khách và bấm `Nhận Phòng`; thử nhận phòng vào phòng đang `Cần dọn dẹp`. | Phòng `Sẵn sàng` chuyển đỏ `Đang có khách` và gán tên khách; phòng đang bẩn bị chặn bằng `UserError`. | **PASS** |
| **UAT-04** | Dịch vụ & Minibar (`3.4`) | Thêm dòng *Nước suối Lavie 500ml* / *Giặt ủi* vào tab Folio; thử nhập số lượng vượt tồn kho Minibar. | Cộng dồn chính xác `Tiền dịch vụ`, `Tổng cộng`; bật popup *Cảnh Báo Tồn Kho Minibar* khi vượt tồn khả dụng. | **PASS** |
| **UAT-05** | Trả phòng (`3.5`) | Rà soát Folio, thêm phụ thu trả trễ và bấm `Trả Phòng`. | Đơn chuyển `Đã trả phòng`, phòng xóa tên khách sang xanh dương `Cần dọn dẹp`, tự sinh phiếu `HK/2026/...` mức Khẩn cấp. | **PASS** |
| **UAT-06** | Hóa đơn & Thu tiền (`3.6`) | Lễ tân bấm `Tạo Hóa Đơn Khách Hàng` $\rightarrow$ `Xác nhận` $\rightarrow$ `Thanh toán` (Tiền mặt/Ngân hàng). | Bóc tách tiền phòng + dịch vụ + dòng âm khấu trừ cọc; hóa đơn cấp số `INV/2026/...` và hiển thị ruy-băng *Đã thanh toán*. | **PASS** |
| **UAT-07** | Điều phối buồng phòng (`3.7`) | Buồng phòng kéo thẻ `HK/...` hoặc bấm `Bắt Đầu Dọn Dẹp` $\rightarrow$ `Hoàn Thành (Phòng Sạch)`. | Trạng thái phòng đổi về xanh lá `Sẵn sàng`; trường hợp phòng *Stay-over* vẫn giữ nguyên `Đang có khách`. | **PASS** |
| **UAT-08** | Xử lý sự cố (`3.8`) | Tạo `INC/...`, tích `Khóa phòng`, bấm `Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)` $\rightarrow$ Kỹ thuật sửa $\rightarrow$ Buồng phòng bấm `Đã khắc phục`. | Phòng tự khóa `Bảo trì`, sinh phiếu `maintenance.request` ưu tiên 3 sao; khi giải quyết xong tự mở về `Cần dọn dẹp`. | **PASS** |
| **UAT-09** | Bảo dưỡng định kỳ (`3.9`) | Kỹ thuật tạo phiếu `Phòng ngừa (Preventive)` gắn thiết bị phòng (VD: `DAIKIN-15-104-GL`), hoàn tất qua Kanban. | Chọn thiết bị tự điền đúng `room_id` & `company_id`; Smart Button `Bảo trì` trên hồ sơ phòng tự cộng dồn lịch sử. | **PASS** |
| **UAT-10** | Định mức & Xuất tiêu hao (`3.10`) | Hoàn thành dọn phòng thuộc hạng phòng có định mức; kiểm tra tab `Vật Tư Tiêu Hao (Kho)` và menu `Nhật Ký Xuất Vật Tư Phòng`. | Tự ghi nhận đúng số lượng theo hạng phòng và chi nhánh; nhật ký Chatter ghi rõ danh sách vật tư xuất dùng. | **PASS** |
| **UAT-11** | Mua hàng & Nhập kho (`3.11–3.12`) | Tạo `RFQ` gửi nhà cung cấp Gia Lai $\rightarrow$ Xác nhận `PO` $\rightarrow$ Nhận hàng vào `Gia Lai/Kho Tổng` (`GL/IN/...`). | Tồn kho tăng đúng số lượng thực nhận; hỗ trợ tạo Backorder nếu giao thiếu hoặc Return nếu hàng lỗi. | **PASS** |
| **UAT-12** | Kiểm kê & Hủy hàng (`3.13`) | Nhập số lượng đếm thực tế tại `Điều chỉnh tồn kho` và áp dụng (`Apply`); lập phiếu `Loại bỏ (Scrap)` cho hàng hỏng. | Cập nhật tồn kho thực tế, ghi vết dịch chuyển kho, toàn bộ kho không có mặt hàng âm (`0` negative quants). | **PASS** |
| **UAT-13** | Công nợ NCC (`3.14`) | Kiểm tra 5 hóa đơn NCC (`BILL/2026/10/0001–0005`), thanh toán từng phần và lập Giấy báo có trả hàng. | Trạng thái chuyển `Một phần` / `Đã thanh toán` khớp sổ cái phải trả. | **PASS** |
| **UAT-14** | Báo cáo Pivot/Graph & Dashboard (`3.15`) | Mở `Công Suất & Doanh Thu Phòng` (146 dòng đặt phòng hợp lệ) và `Báo cáo tổng quan` (Tài chính & Kho vận). | Pivot/Graph đối chiếu khớp hóa đơn theo chi nhánh/hạng phòng; Dashboard hiển thị 100% tiếng Việt, hết lỗi đè chữ Top 10. | **PASS** |
| **UAT-15** | Quản trị Phân quyền UI | Đăng nhập `bangiamdoc`, mở `Phân Quyền & Nhân Sự`: xem Ma trận 6 bộ phận, kéo-thả nhân sự sang cột khác, bấm cấp/thu hồi đa chi nhánh. | Thay đổi vai trò tự động đồng bộ nhóm quyền Odoo + App Switcher; đổi mật khẩu trực tiếp trên form hoạt động ngay. | **PASS** |
| **UAT-16** | Bảo toàn dữ liệu phòng & Đa cơ sở | Chuyển đổi công ty trên góc phải màn hình với `bangiamdoc` và `bophantaichinhketoan`. | Cơ sở 1 (Gia Lai) hiển thị đúng `13` phòng; Cơ sở 2 (Vũng Tàu) hiển thị đúng `18` phòng; nhân viên 1 cơ sở không xem chéo được. | **PASS** |

---

## 4.5. Nhật ký Lỗi Đã Phát Hiện & Khắc Phục (Defect Log)

Trong quá trình rà soát kỹ thuật và kiểm thử liên phòng ban, nhóm QA/QC đã phát hiện và khắc phục triệt để **8 lỗi trọng yếu** trước khi đóng gói bàn giao:

**Bảng 4.6: Nhật ký ghi nhận và xử lý lỗi (Defect Log)**

| Mã Lỗi | Mức độ | Phân hệ / Vị trí | Mô tả lỗi phát hiện (Bug Description) | Nguyên nhân gốc rễ & Giải pháp đã khắc phục | Trạng thái |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **DEF-01** | **Nghiêm trọng** | `m_hotel_booking` | Không chặn được trùng lịch khi đặt phòng **theo giờ** đè lên đơn **theo đêm** (và ngược lại), lệch múi giờ GMT+7/UTC; Wizard tìm phòng vẫn hiện phòng đang `occupied` quá giờ trả. | Chuẩn hóa hàm `_get_rent_interval()` quy đổi cả 2 hình thức về UTC; cập nhật domain Wizard loại phòng đang ở. Đã kiểm chứng qua `TC-11`. | **Closed** |
| **DEF-02** | **Cao** | `m_hotel_booking` | Hủy một đơn đặt tương lai trên phòng đang có khách làm reset phòng từ `Đang có khách` về `Sẵn sàng`; khách trả phòng sớm không đặt tiếp được vào ngày trống còn lại. | Bổ sung kiểm tra `prev_state == 'confirmed'` trong `action_cancel()` và chỉ chặn trùng các đơn `confirmed`, `check_in`. Đã kiểm chứng qua `TC-12`, `TC-13`. | **Closed** |
| **DEF-03** | **Cao** | `m_hotel_base`, `m_hotel_booking` | Tài khoản Bộ phận Lễ tân khi bấm `Xác nhận` hoặc `Thanh toán` hóa đơn khách hàng (`account.move`) gặp lỗi thiếu quyền kế toán. | Gắn kế thừa `account.group_account_invoice` vào `group_hotel_receptionist` và bổ sung test phân quyền `TC-10`. | **Closed** |
| **DEF-04** | **Trung bình** | `m_hotel_asset` | Nhân viên Buồng phòng hoặc Lễ tân bấm `Tạo Yêu Cầu Sửa Chữa (Kỹ Thuật)` trên biên bản sự cố bị lỗi quyền tạo/mở `maintenance.request`. | Dùng `sudo()` tại bước tạo `maintenance.request` liên kết và chỉ điều hướng mở form khi user có quyền Kỹ thuật hoặc Giám đốc. | **Closed** |
| **DEF-05** | **Trung bình** | `m_hotel_inventory` | Có thể nhập trùng định mức vật tư cho cùng hạng phòng hoặc nhập số lượng $\le 0$; thiếu ràng buộc chi nhánh khi tính tiêu hao. | Thêm `@api.constrains` `_check_positive_quantity`, `_check_unique_norm` và Record Rule theo `company_id` cho `hotel.task.supply.consumed` (`TC-17..20`). | **Closed** |
| **DEF-06** | **Cao** | `m_hotel_base` & toàn bộ UI | App Switcher gốc của Odoo (`Apps`, `Bảo dưỡng`, `Liên hệ`) hiển thị chưa cô lập chặt giữa 6 bộ phận; chưa có UI quản trị gán quyền trực quan cho Giám đốc. | Cô lập toàn bộ App Switcher & menu theo 6 bộ phận; xây dựng phân hệ `Phân Quyền & Nhân Sự` (`hotel.department.role` & custom views `res.users`), kèm `TC-01..03`. | **Closed** |
| **DEF-07** | **Trung bình** | Master Data (`mhotel_dev`) | Dữ liệu mẫu chứa dịch vụ nghỉ dưỡng xa xỉ (*Massage Body, Buffet Á-Âu, Perrier*) và món tự nấu / thuê xe máy không phù hợp mô hình không có Bộ phận Bếp (*Phở khô, Cơm phần, Thuê xe máy*), tên kho cũ. | Tinh gọn sang **27 sản phẩm/dịch vụ** tối giản không bếp (12 Minibar đóng gói, 7 vật tư tiêu hao, 5 dịch vụ/đồ uống quầy, 3 phụ thu), lưu trữ 14 món nấu/xe máy, đổi tên kho thành `Gia Lai/Kho Tổng`, `Tủ Minibar`, `Kệ Buồng Phòng`; đối chiếu bảo toàn 31 phòng & giá phòng. | **Closed** |
| **DEF-08** | **Thấp (UI)** | `Dashboards` (`Số liệu Tồn kho`) | Bảng *Top 10 sản phẩm tồn kho âm* bị đè chữ *"Không có số liệu"* lên thanh tab `Biểu đồ / Top 10` và còn sót nhãn tiếng Anh. | Sửa lỗi lệch 1 dòng trong JSON dashboard (`row=60`, `height=44px`), mở rộng khung `580px`, Việt hóa toàn bộ tiêu đề & bộ lọc của cả 2 Dashboard. | **Closed** |

---

## 4.6. Kết luận Đánh giá Chất lượng (QA/QC Sign-off)

Qua quá trình kiểm thử tự động (**20/20 test cases đạt 100%**), kiểm thử phân quyền bảo mật RBAC (**6/6 bộ phận**, **20/20 tài khoản xác thực thành công**), rà soát Master Data và kiểm thử tích hợp UAT trên **14 quy trình nghiệp vụ**, hệ thống **M-Hotel ERP** đáp ứng đầy đủ các tiêu chí vận hành thực tế cho **Khách Sạn M (Cơ sở 1 - Gia Lai)** và **M-Hotel Vũng Tàu Resort (Cơ sở 2 - Vũng Tàu)**, sẵn sàng cho công tác nghiệm thu và báo cáo đồ án môn học.
