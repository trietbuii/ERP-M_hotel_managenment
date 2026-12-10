# CHƯƠNG 5. KẾ HOẠCH NHÂN SỰ DỰ ÁN

Chương này trình bày cách nhóm tổ chức và phân công công việc trong suốt quá trình thực hiện đồ án **Hệ thống Hoạch định Nguồn lực Doanh nghiệp cho Khách Sạn M (M-Hotel)**. Nhóm áp dụng **ma trận RASCI có tùy biến** để lượng hóa mức độ đóng góp của từng thành viên một cách minh bạch và có cơ sở, bảo đảm sự công bằng trong đánh giá và phản ánh đúng thực tế tham gia của mỗi người.

---

## 5.1. Phương pháp phân công công việc

Nhóm áp dụng **ma trận RASCI** để phân công nhiệm vụ và tính tỷ lệ đóng góp của từng thành viên. Trong đó, mỗi vai trò được gán một trọng số phần trăm cụ thể nhằm lượng hóa mức độ tham gia thực tế:

**Bảng 5.1: Quy đổi Tỷ lệ Đóng góp theo Mô hình RASCI**

| Vai trò | Mô tả vai trò | Trọng số | Ghi chú |
| :---: | :--- | :---: | :--- |
| **R** | Người trực tiếp thực hiện | **70%** | Nếu nhiều người cùng đảm nhận thì chia đều |
| **A** | Người chịu trách nhiệm giải trình, đảm bảo chất lượng đầu ra | **15%** | Chỉ một người duy nhất, thường là trưởng nhóm |
| **S** | Người hỗ trợ thực hiện, cung cấp tài nguyên | **10%** | Nếu không có S và C thì phần % này cộng vào R |
| **C** | Người tham vấn chuyên môn, đưa ý kiến | **5%** | Đóng góp ý kiến chuyên môn cho đầu việc |
| **I** | Người được thông báo kết quả | **0%** | Không tính vào tỷ lệ đóng góp |

---

## 5.2. Ma trận RASCI

Nhóm trình bày bảng phân công theo mẫu ma trận RASCI áp dụng cho các đầu việc triển khai hệ thống M-Hotel như sau:

**Bảng 5.2: Ma trận RASCI phân công công việc**

| Mô tả công việc | Người 1 | Người 2 | Người 3 | Tỷ lệ đóng góp / tổng dự án |
| :--- | :---: | :---: | :---: | :---: |
| Công việc 1 | A | R | S | 1% |
| Công việc 2 | A | R | I | 1% |
| … | … | … | … | … |

---

## 5.3. Tính tỷ lệ đóng góp từng thành viên

### a. Nguyên tắc

- Tổng tỷ lệ đóng góp trên tổng dự án của tất cả các nhiệm vụ phải luôn bằng **100%**.
- Với mỗi công việc, phần trọng số của vai trò vắng mặt (`S`, `C` không xuất hiện) được cộng dồn vào `R` để bảo đảm tổng trọng số trong một công việc luôn bằng **100%**.

### b. Công thức tính

Tỷ lệ đóng góp của mỗi thành viên được tính dựa trên hai yếu tố: vai trò đảm nhận trong từng công việc (trọng số RASCI) và tỷ lệ đóng góp của công việc đó cho toàn dự án.

Cụ thể, với mỗi công việc $j$, tỷ lệ đóng góp của thành viên $i$ được tính như sau:

$$\text{Đóng góp}_{i,j} = \text{Trọng số vai trò }(i,j) \times \text{Tỷ lệ của công việc } j$$

Tổng tỷ lệ đóng góp của thành viên $i$ trong toàn dự án:

$$\text{Tỷ lệ}_i = \sum_{\forall j} \text{Đóng góp}_{i,j}$$

### c. Ví dụ

Lấy ví dụ từ Bảng 5.2 bên trên, áp dụng trọng số RASCI: `R = 70%`, `A = 15%`, `S = 10%`, `C = 5%`, `I = 0%`.

**Tính cho Công việc 1 (tỷ lệ = 1%):**

**Bảng 5.3: Ví dụ tính tỷ lệ đóng góp cho Công việc 1**

| Thành viên | Vai trò | Trọng số vai trò | Đóng góp |
| :--- | :---: | :---: | :---: |
| Người 1 | A | 15% | $15\% \times 1\% = 0,15\%$ |
| Người 2 | R | 70% | $70\% \times 1\% = 0,70\%$ |
| Người 3 | S | 10% | $10\% \times 1\% = 0,10\%$ |
| *(không ai)* | *(C trống)* | 5% | $\rightarrow$ cộng vào R |

Vì không có `C`, phần `5%` cộng vào `R` $\rightarrow$ Người 2 thực tế nhận: $(70\% + 5\%) \times 1\% = 0,75\%$.  
Tổng kiểm tra: $0,15\% + 0,75\% + 0,10\% = 1,00\%$.

**Tính cho Công việc 2 (tỷ lệ = 1%):**

**Bảng 5.4: Ví dụ tính tỷ lệ đóng góp cho Công việc 2**

| Thành viên | Vai trò | Trọng số vai trò | Đóng góp |
| :--- | :---: | :---: | :---: |
| Người 1 | A | 15% | $15\% \times 1\% = 0,15\%$ |
| Người 2 | R | 70% | $70\% \times 1\% = 0,70\%$ |
| Người 3 | I | 0% | $0\% \times 1\% = 0,00\%$ |
| *(không ai)* | *(S, C trống)* | 15% | $\rightarrow$ cộng vào R |

Vì không có `S` và `C`, phần `15%` cộng vào `R` $\rightarrow$ Người 2 thực tế nhận: $(70\% + 15\%) \times 1\% = 0,85\%$.  
Tổng kiểm tra: $0,15\% + 0,85\% + 0,00\% = 1,00\%$.

---

## 5.4. Kết quả nghiệm thu đóng góp dự án

Sau khi áp dụng phương pháp luận của mô hình ma trận RASCI tùy biến và tiến hành tính toán chi tiết dựa trên trọng số công việc cùng mức độ hoàn thành thực tế trên hệ thống **M-Hotel ERP**, nhóm đã đồng bộ và đưa ra kết quả định lượng cuối cùng. Tỷ lệ phần trăm này không chỉ phản ánh minh bạch, công bằng sự tham gia của từng cá nhân trong suốt các giai đoạn triển khai hệ thống mà còn là cơ sở để nghiệm thu trách nhiệm đóng góp vào thành quả chung của đồ án. Kết quả tổng hợp mức độ đóng góp cụ thể cùng sự đồng thuận của tập thể các thành viên được trình bày chi tiết trong bảng dưới đây:

**Bảng 5.5: Tổng hợp tỷ lệ đóng góp của các thành viên trong dự án**

| STT | Họ và tên thành viên | MSSV | Vai trò | Tỷ lệ (%) | Ký tên xác nhận |
| :---: | :--- | :---: | :--- | :---: | :---: |
| 1 | Bùi Minh Triết | 24521845 | Trưởng nhóm | 20,00% | |
| 2 | Trần Hoàng Phúc | 24521398 | Thành viên | 20,00% | |
| 3 | Mai Anh Tuấn | 24521929 | Thành viên | 20,00% | |
| 4 | Nguyễn Quốc Triệu | 24521855 | Thành viên | 20,00% | |
| 5 | Dương Đình Thảo | 24521645 | Thành viên | 20,00% | |
| **Tổng** | **Toàn bộ dự án** | | | **100,00%** | |
