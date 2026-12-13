# -*- coding: utf-8 -*-
import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="000000", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_section_3_8_docx_preventive(output_path):
    doc = Document()
    
    # Page setup
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.color.rgb = RGBColor(0, 0, 0)
    
    def add_p(text, bold=False, italic=False, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        return p

    def add_heading_main(text):
        return add_p(text, bold=True, size=13, space_before=12, space_after=6)

    def add_subheading(text):
        return add_p(text, bold=True, size=12.5, space_before=8, space_after=4)

    def add_figure_caption(text):
        return add_p(text, italic=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=8)

    def add_table_title(text):
        return add_p(text, bold=True, size=12, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=8, space_after=4)

    def format_table(table, col_widths, headers, rows):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(table)
        
        # Header
        hdr_cells = table.rows[0].cells
        for i, h_text in enumerate(headers):
            hdr_cells[i].text = h_text
            set_cell_background(hdr_cells[i], "F0F0F0")
            set_cell_margins(hdr_cells[i], 120, 120, 140, 140)
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.runs[0]
            run.bold = True
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10.5)
            
        # Data rows
        for row_idx, data_row in enumerate(rows):
            row_cells = table.add_row().cells
            for col_idx, cell_value in enumerate(data_row):
                row_cells[col_idx].text = str(cell_value)
                set_cell_margins(row_cells[col_idx], 80, 80, 100, 100)
                p = row_cells[col_idx].paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15
                if col_idx == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif col_idx == 1:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                if p.runs:
                    p.runs[0].font.name = 'Times New Roman'
                    p.runs[0].font.size = Pt(10)

        for row in table.rows:
            for idx, width in enumerate(col_widths):
                row.cells[idx].width = width

    # Content generation
    add_heading_main("3.8. Quy trình quản trị tài sản và bảo trì trang thiết bị buồng phòng")
    
    intro_p1 = (
        "Trong hoạt động kinh doanh lưu trú khách sạn tiêu chuẩn 4 sao, hệ thống trang thiết bị buồng phòng "
        "(như điều hòa nhiệt độ, Smart TV, tủ lạnh minibar, két sắt an toàn, bình nước nóng) đóng vai trò then chốt "
        "quyết định trải nghiệm tiện nghi của khách hàng và cấu thành phần lớn giá trị tài sản cố định của doanh nghiệp. "
        "Nếu như Quy trình 3.3 (Vận hành buồng phòng và xử lý sự cố) tập trung giải quyết các hư hỏng đột xuất phát sinh "
        "trong quá trình khách lưu trú (mang tính chất khắc phục sự cố - Corrective Maintenance), thì Quy trình 3.8 này "
        "giữ vai trò là trụ cột quản trị chủ động, tập trung vào hai nghiệp vụ cốt lõi: Quản trị vòng đời tài sản (Asset Lifecycle) "
        "và Bảo dưỡng phòng ngừa định kỳ (Preventive Maintenance)."
    )
    add_p(intro_p1)
    
    intro_p2 = (
        "Quy trình được thiết kế nhằm theo dõi lý lịch chi tiết của từng thiết bị theo mã số định danh duy nhất (Serial Number), "
        "chủ động lên lịch và thực thi các đợt bảo dưỡng định kỳ hàng tháng/hàng quý (vệ sinh dàn tản nhiệt, nạp bổ sung môi chất lạnh, "
        "đo đạc an toàn điện) nhằm triệt tiêu các nguy cơ hỏng hóc tiềm ẩn, tối ưu hóa hiệu suất năng lượng và kéo dài niên hạn sử dụng. "
        "Toàn bộ quy trình được vận hành khép kín trên phân hệ Kỹ thuật & Bảo trì (Maintenance) kết hợp cùng module Quản trị tài sản "
        "m_hotel_asset trên nền tảng Odoo 19."
    )
    add_p(intro_p2)
    
    add_subheading("3.8.1. BPMN")
    bpmn_desc = (
        "Sơ đồ quy trình được mô hình hóa theo chuẩn BPMN 2.0 theo định hướng hệ thống (System-Oriented), "
        "đảm bảo tính tinh gọn (Clean & Clear) và bố cục hiển thị trực quan rõ nét khi in trên khổ giấy A4. "
        "Sơ đồ được phân định qua 3 làn tác nghiệp (Swimlanes): Bộ phận Kỹ thuật & Bảo trì (rà soát tài sản, khởi tạo "
        "phiếu bảo dưỡng phòng ngừa, phân công và thực hiện kỹ thuật), Bộ phận buồng phòng (kiểm tra sơ đồ phòng "
        "trực quan, điều phối thời điểm thực hiện và nghiệm thu buồng phòng), và Hệ thống ERP Odoo 19 (tự động liên kết dữ liệu "
        "tài sản, tự động tích lũy số lượt bảo trì trên Smart Button của phòng và quản lý chu kỳ bảo dưỡng). "
        "Điểm kiểm tra điều kiện (Exclusive Gateway) tập trung xử lý trạng thái sẵn sàng của buồng phòng nhằm bảo đảm "
        "không làm phiền khách đang lưu trú."
    )
    add_p(bpmn_desc)
    add_figure_caption("Hình 3.70: Sơ đồ BPMN quy trình quản trị tài sản và bảo dưỡng định kỳ trang thiết bị buồng phòng chuỗi Khách Sạn M")
    
    add_subheading("3.8.2. Đặc tả")
    add_subheading("3.8.2.1. Đặc tả các bước của quy trình")
    add_table_title("Bảng 3.22: Đặc tả các bước quy trình quản trị tài sản và bảo dưỡng định kỳ trang thiết bị buồng phòng")
    
    steps_data = [
        ("1", "Bộ phận Kỹ thuật", "Rà soát danh mục tài sản đến hạn bảo dưỡng định kỳ",
         "Trưởng bộ phận Kỹ thuật mở phân hệ Kỹ thuật & Thiết bị, rà soát danh sách trang thiết bị buồng phòng theo chu kỳ bảo dưỡng định kỳ (Quý / Tháng)."),
        ("2", "Bộ phận Kỹ thuật", "Khởi tạo Phiếu bảo dưỡng định kỳ (Preventive Maintenance)",
         "Tạo phiếu bảo dưỡng mới, chọn thiết bị cần can thiệp, gán loại bảo trì là Phòng ngừa (Preventive) và nhập các tiêu chuẩn bảo dưỡng cần thực hiện."),
        ("3", "Hệ thống ERP", "Tự động liên kết thông tin phòng và hồ sơ thiết bị",
         "Hệ thống tự động liên kết số phòng lắp đặt, kế thừa mã số định danh Serial Number của thiết bị và thiết lập mức ưu tiên phù hợp."),
        ("4", "Bộ phận Buồng phòng", "Kiểm tra trạng thái phòng trên Sơ đồ phòng trực quan",
         "Bộ phận buồng phòng kiểm tra tình trạng sử dụng của buồng phòng trên sơ đồ trực quan để điều phối thời điểm tiếp cận bảo dưỡng."),
        ("5", "Bộ phận Buồng phòng", "Đánh giá trạng thái phòng và điều phối lịch thực hiện",
         "Cổng rẽ nhánh: Nếu phòng đang có khách ở, điều phối dời lịch thực hiện sang khung giờ phòng trống sau check-out; nếu phòng trống, xác nhận sẵn sàng bảo dưỡng."),
        ("6", "Trưởng bộ phận Kỹ thuật", "Phân công Kỹ thuật viên và ấn định thời gian xử lý",
         "Chỉ định kỹ thuật viên chuyên trách điện lạnh, gán Đội bảo dưỡng nội bộ và thiết lập lịch trình thực hiện cụ thể."),
        ("7", "Kỹ thuật viên", "Tiếp nhận lệnh bảo dưỡng và chuyển sang “Đang thực hiện”",
         "Kỹ thuật viên mở bảng Kanban, kéo thẻ phiếu sang cột Đang thực hiện, chuẩn bị dụng cụ chuyên dụng và di chuyển đến buồng phòng."),
        ("8", "Kỹ thuật viên", "Khảo sát hiện trường và đo đạc thông số ban đầu",
         "Đối chiếu số Serial gắn trên thiết bị thực tế với thông tin trên hệ thống, bật máy kiểm tra tình trạng làm mát và độ ồn ban đầu."),
        ("9", "Kỹ thuật viên", "Thực hiện quy trình bảo dưỡng tiêu chuẩn (SOP)",
         "Tháo và vệ sinh lưới lọc bụi, xịt rửa dàn tản nhiệt, vệ sinh máng thoát nước ngưng, tra dầu quạt gió và siết chặt các tiếp điểm điện."),
        ("10", "Kỹ thuật viên", "Đo áp suất gas lạnh và kiểm tra an toàn điện",
         "Dùng đồng hồ đo áp suất gas, nạp bổ sung môi chất lạnh nếu thiếu hụt, đo dòng điện tiêu thụ định mức và kiểm tra hệ thống tiếp địa an toàn."),
        ("11", "Kỹ thuật viên", "Cổng rẽ nhánh: Đánh giá độ hao mòn linh kiện",
         "Nếu phát hiện linh kiện lão hóa/suy giảm trị số (như tụ quạt yếu, ống xả nứt), chủ động thay thế phụ tùng phòng ngừa hỏng hóc; nếu bình thường, chuyển sang chạy thử."),
        ("12", "Kỹ thuật viên", "Vận hành chạy thử nghiệm tải 20 phút",
         "Bật thiết bị vận hành liên tục 20 phút dưới tải tiêu chuẩn, kiểm tra nhiệt độ làm lạnh sâu 22°C ổn định, kiểm tra độ êm ái và không rò rỉ nước."),
        ("13", "Kỹ thuật viên", "Cập nhật thời lượng công tác và hoàn thành bảo dưỡng",
         "Ghi nhận thời gian thực hiện thực tế (1.0 giờ), ghi chú chi tiết kết quả bảo dưỡng vào phiếu và chuyển phiếu sang cột “Đã sửa chữa” (Repaired)."),
        ("14", "Hệ thống ERP", "Cộng dồn lịch sử bảo dưỡng và lên lịch chu kỳ tiếp theo",
         "Giám sát buồng phòng nghiệm thu phòng đạt chuẩn; hệ thống tự động cộng dồn số lượt bảo trì trên Smart Button của phòng và lên lịch cho kỳ kế tiếp.")
    ]
    format_table(doc.add_table(rows=1, cols=4), [Inches(0.5), Inches(1.8), Inches(2.4), Inches(2.3)],
                 ["STT", "Đối tượng thực hiện", "Mô tả các bước", "Ghi chú"], steps_data)
                 
    add_subheading("3.8.2.2. Đặc tả thư viện dữ liệu")
    
    # a. Danh mục thiết bị trong phòng
    add_subheading("a. Danh mục thiết bị trong phòng (maintenance.equipment)")
    add_table_title("Bảng 3.23: Đặc tả thư viện dữ liệu thiết bị trong phòng")
    equip_data = [
        ("1", "Tên thiết bị", "Tên nhận diện của thiết bị (Ví dụ: Điều hòa Daikin Inverter 1.5HP, Smart TV Samsung 43 inch).", "Trường bắt buộc nhập."),
        ("2", "Số Serial", "Số Serial Number / Mã vạch của nhà sản xuất gắn trên máy (Ví dụ: DAIKIN-15-104-GL).", "Duy nhất theo từng thiết bị."),
        ("3", "Phòng đặt thiết bị", "Số phòng khách sạn được bố trí lắp đặt thiết bị này (Ví dụ: P.104).", "Khóa ngoại liên kết danh mục phòng."),
        ("4", "Nhóm thiết bị", "Chủng loại thiết bị (Điện lạnh, Điện tử, Thiết bị vệ sinh, Khóa cửa thông minh).", "Khóa ngoại nhóm thiết bị."),
        ("5", "Đội ngũ bảo trì", "Đội kỹ thuật phụ trách bảo dưỡng (Ví dụ: Đội bảo dưỡng nội bộ).", "Khóa ngoại đội kỹ thuật."),
        ("6", "Kỹ thuật viên phụ trách", "Nhân sự kỹ thuật được chỉ định theo dõi tình trạng máy.", "Khóa ngoại tài khoản người dùng."),
        ("7", "Ngày đưa vào sử dụng", "Thời điểm thiết bị bắt đầu vận hành tại buồng phòng.", "Kiểu ngày tháng (Date)."),
        ("8", "Chi phí / Nguyên giá", "Giá trị đầu tư ban đầu của tài sản phục vụ quản lý khấu hao.", "Kiểu số thực (VNĐ).")
    ]
    format_table(doc.add_table(rows=1, cols=4), [Inches(0.5), Inches(1.8), Inches(3.0), Inches(1.7)],
                 ["STT", "Tên thuộc tính", "Đặc tả ý nghĩa", "Ghi chú"], equip_data)
    add_figure_caption("(Hình 3.71: Dữ liệu hồ sơ trang thiết bị buồng phòng trên Odoo 19)")
    
    # b. Phiếu bảo dưỡng định kỳ
    add_subheading("b. Phiếu bảo dưỡng định kỳ trang thiết bị (maintenance.request)")
    add_table_title("Bảng 3.24: Đặc tả thư viện dữ liệu phiếu bảo dưỡng định kỳ trang thiết bị")
    req_data = [
        ("1", "Tiêu đề yêu cầu", "Tiêu đề công tác bảo dưỡng (Ví dụ: [P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026).", "Trường bắt buộc nhập."),
        ("2", "Phòng phát sinh", "Số phòng khách sạn thực hiện bảo dưỡng (Ví dụ: P.104).", "Khóa ngoại liên kết phòng."),
        ("3", "Thiết bị bảo dưỡng", "Thiết bị cụ thể lắp tại phòng cần can thiệp bảo dưỡng định kỳ.", "Khóa ngoại danh mục thiết bị."),
        ("4", "Loại bảo trì", "Phân loại bảo dưỡng: Chọn “Phòng ngừa” (Preventive).", "Mặc định: preventive."),
        ("5", "Mức độ ưu tiên", "Độ ưu tiên thực hiện kế hoạch bảo dưỡng (1 sao, 2 sao, 3 sao).", "Quy định tiến độ xử lý."),
        ("6", "Đội ngũ bảo trì", "Đội kỹ thuật chịu trách nhiệm giải quyết phiếu bảo dưỡng.", "Khóa ngoại đội kỹ thuật."),
        ("7", "Người phụ trách", "Kỹ thuật viên trực tiếp thực hiện công tác bảo dưỡng.", "Khóa ngoại tài khoản người dùng."),
        ("8", "Ngày đã lên lịch", "Thời gian dự kiến kỹ thuật viên đến phòng thực hiện bảo dưỡng.", "Kiểu ngày giờ (Datetime)."),
        ("9", "Giai đoạn xử lý", "Tiến độ: Đề nghị mới, Đang thực hiện, Đã sửa, Loại bỏ.", "Theo dõi trên bảng Kanban."),
        ("10", "Thời lượng bảo dưỡng", "Tổng số giờ làm việc thực tế của kỹ thuật viên tại phòng.", "Kiểu số thực (Giờ)."),
        ("11", "Mô tả kết quả kỹ thuật", "Ghi chú chi tiết hiện trạng thiết bị, thông số đo đạc và kết quả nghiệm thu.", "Trường văn bản tự do.")
    ]
    format_table(doc.add_table(rows=1, cols=4), [Inches(0.5), Inches(1.8), Inches(3.0), Inches(1.7)],
                 ["STT", "Tên thuộc tính", "Đặc tả ý nghĩa", "Ghi chú"], req_data)
    add_figure_caption("(Hình 3.72: Dữ liệu phiếu bảo dưỡng định kỳ trang thiết bị trên Odoo 19)")

    # c. Tiêu chuẩn kiểm tra bảo dưỡng
    add_subheading("c. Tiêu chuẩn hạng mục kiểm tra bảo dưỡng kỹ thuật (SOP Checklist)")
    add_table_title("Bảng 3.25: Tiêu chuẩn hạng mục kiểm tra bảo dưỡng kỹ thuật thiết bị buồng phòng")
    sop_data = [
        ("1", "Vệ sinh màng lọc và dàn tản nhiệt", "Tháo rửa màng lọc bụi, xịt rửa cánh tản nhiệt dàn lạnh bằng dung dịch chuyên dụng.", "Định kỳ 1 tháng / lần."),
        ("2", "Thông tắc máng xả nước ngưng", "Xúc rửa máng hứng nước và thông thổi đường ống xả tránh rỉ nước ra sàn gỗ.", "Định kỳ 3 tháng / lần."),
        ("3", "Đo áp suất môi chất lạnh (Gas R32)", "Áp suất hút đạt từ 120 – 140 PSI; nạp bổ sung nếu phát hiện thiếu hụt.", "Định kỳ 6 tháng / lần."),
        ("4", "Kiểm tra dòng điện và an toàn bo mạch", "Đo dòng tải động cơ máy nén, kiểm tra rơ-le nhiệt và siết chặt tiếp điểm điện.", "Định kỳ 6 tháng / lần."),
        ("5", "Khử khuẩn và chạy thử nghiệm tải", "Khử khuẩn dàn lạnh, chạy thử 20 phút đạt nhiệt độ làm lạnh tiêu chuẩn 22°C.", "Bắt buộc sau mỗi đợt bảo dưỡng.")
    ]
    format_table(doc.add_table(rows=1, cols=4), [Inches(0.5), Inches(2.2), Inches(3.1), Inches(1.2)],
                 ["STT", "Hạng mục kiểm tra kỹ thuật", "Nội dung & Tiêu chuẩn kỹ thuật áp dụng", "Chu kỳ áp dụng"], sop_data)
    add_figure_caption("(Hình 3.73: Giao diện thiết lập kế hoạch và chu kỳ bảo dưỡng trên Odoo 19)")

    # d. Danh mục phòng tích hợp quản trị tài sản
    add_subheading("d. Danh mục phòng tích hợp quản trị tài sản (hotel.room)")
    add_table_title("Bảng 3.26: Đặc tả thuộc tính quản trị tài sản trên hồ sơ phòng khách sạn")
    room_data = [
        ("1", "Số phòng", "Mã số phòng khách sạn (Ví dụ: P.101, P.104, P.201...).", "Duy nhất theo từng cơ sở."),
        ("2", "Trạng thái phòng", "6 trạng thái: Sẵn sàng, Đã đặt trước, Đang có khách, Cần dọn dẹp, Bảo trì, Khóa tạm thời.", "Quyết định khả năng mở bán."),
        ("3", "Danh sách thiết bị trong phòng", "Danh mục toàn bộ các thiết bị gắn liền với phòng này (Tab Trang Thiết Bị).", "Kế thừa phân hệ kỹ thuật."),
        ("4", "Số lượng thiết bị", "Tổng số lượng thiết bị đang bố trí tại phòng (hiển thị trên Smart Button).", "Hệ thống tự tính toán."),
        ("5", "Lịch sử bảo trì phòng", "Danh sách toàn bộ các phiếu yêu cầu sửa chữa/bảo dưỡng đã thực hiện tại phòng.", "Lưu trữ lịch sử sửa chữa."),
        ("6", "Số lần bảo trì", "Tổng số lượt bảo trì kỹ thuật đã hoàn thành tại phòng (hiển thị trên Smart Button).", "Hệ thống tự tính toán.")
    ]
    format_table(doc.add_table(rows=1, cols=4), [Inches(0.5), Inches(1.8), Inches(3.0), Inches(1.7)],
                 ["STT", "Tên thuộc tính", "Đặc tả ý nghĩa", "Ghi chú"], room_data)
    add_figure_caption("(Hình 3.74: Dữ liệu hồ sơ phòng tích hợp thiết bị và bảo trì trên Odoo 19)")

    # Section 3.8.3
    add_subheading("3.8.3. Minh họa")
    add_subheading("3.8.3.1. Minh họa quy trình trên hệ thống Odoo")
    
    steps_illus = [
        ("Bước 1: Tra cứu danh mục trang thiết bị buồng phòng theo từng số phòng trên Odoo",
         "Trưởng bộ phận Kỹ thuật truy cập phân hệ Khách Sạn (M-Hotel) -> Kỹ Thuật & Thiết Bị -> chọn menu Thiết Bị Theo Từng Phòng. Màn hình hiển thị danh sách toàn bộ các tài sản được quản lý theo từng số phòng, trong đó có Điều hòa Daikin 1.5HP và Smart TV Samsung 43 inch tại phòng P.104.",
         "Hình 3.75: Bước 1 danh mục trang thiết bị buồng phòng theo từng phòng trên Odoo"),
        
        ("Bước 2: Xem chi tiết hồ sơ tài sản Điều hòa Daikin 1.5HP phòng P.104",
         "Mở chi tiết thiết bị Điều hòa Daikin 1.5HP (Serial: DAIKIN-15-104-GL). Giao diện hiển thị đầy đủ thông tin: Phòng đặt thiết bị P.104, Đội bảo dưỡng nội bộ, ngày bắt đầu đưa vào vận hành và chủng loại thiết bị điện lạnh.",
         "Hình 3.76: Bước 2 chi tiết hồ sơ thiết bị Điều hòa Daikin phòng P.104 trên Odoo"),
         
        ("Bước 3: Khởi tạo Phiếu bảo dưỡng định kỳ trên phân hệ Bảo trì (chọn loại Phòng ngừa)",
         "Tại menu Phiếu Sửa Chữa Kỹ Thuật, bấm Mới: Nhập tiêu đề '[P.104] Bảo dưỡng định kỳ Điều hòa Daikin Quý IV/2026', chọn thiết bị Điều hòa Daikin Inverter 1.5HP, trường Phòng tự động gắn P.104 và tích chọn Loại bảo trì là 'Phòng ngừa' (Preventive).",
         "Hình 3.77: Bước 3 khởi tạo phiếu bảo dưỡng phòng ngừa định kỳ trên Odoo"),
         
        ("Bước 4: Lên lịch bảo dưỡng (Schedule Date) và phân công kỹ thuật viên phụ trách",
         "Trưởng bộ phận Kỹ thuật thiết lập Ngày đã lên lịch, chọn Đội bảo dưỡng nội bộ và chỉ định Kỹ thuật viên phụ trách trực tiếp (Administrator).",
         "Hình 3.78: Bước 4 lên lịch bảo dưỡng và phân công kỹ thuật viên trên Odoo"),
         
        ("Bước 5: Kỹ thuật viên chuyển trạng thái phiếu bảo dưỡng sang “Đang thực hiện”",
         "Kỹ thuật viên mở bảng Kanban phân hệ Bảo trì, kéo phiếu bảo dưỡng từ cột 'Đề nghị mới' sang cột 'Đang thực hiện', mang túi đồ nghề chuyên dụng đến phòng P.104 để tiến hành công tác bảo dưỡng.",
         "Hình 3.79: Bước 5 chuyển trạng thái phiếu bảo dưỡng sang Đang thực hiện trên Odoo"),
         
        ("Bước 6: Kỹ thuật viên tiến hành bảo dưỡng định kỳ màng lọc, dàn tản nhiệt và đo áp suất gas",
         "Kỹ thuật viên tháo rửa màng lọc bụi, xịt rửa dàn tản nhiệt, thông tắc máng xả nước ngưng và dùng đồng hồ chuyên dụng kiểm tra áp suất gas lạnh R32 đạt chuẩn vận hành.",
         "Hình 3.80: Bước 6 kỹ thuật viên thực hiện các thao tác bảo dưỡng thiết bị trên Odoo"),
         
        ("Bước 7: Vận hành chạy thử nghiệm tải thiết bị (SOP Kỹ thuật) và cập nhật thời lượng bảo dưỡng",
         "Bật điều hòa chạy thử tải 20 phút đạt nhiệt độ lạnh sâu 22°C ổn định, máy chạy êm ái. Kỹ thuật viên cập nhật số giờ làm việc thực tế (1.0 giờ) và ghi chú kỹ thuật vào tab Ghi chú của phiếu bảo dưỡng.",
         "Hình 3.81: Bước 7 cập nhật thời lượng và mô tả kết quả bảo dưỡng trên Odoo"),
         
        ("Bước 8: Chuyển phiếu bảo dưỡng sang trạng thái “Đã sửa chữa” (Repaired) trên Kanban",
         "Sau khi hoàn tất toàn bộ quy chuẩn kỹ thuật, kỹ thuật viên kéo phiếu bảo dưỡng sang cột 'Đã sửa chữa' trên bảng Kanban Odoo để hoàn tất lệnh công tác của bộ phận kỹ thuật.",
         "Hình 3.82: Bước 8 chuyển phiếu bảo dưỡng sang cột Đã sửa chữa trên Odoo"),
         
        ("Bước 9: Trưởng bộ phận Kỹ thuật kiểm tra và nghiệm thu đợt bảo dưỡng định kỳ",
         "Trưởng bộ phận Kỹ thuật phối hợp cùng Giám sát buồng phòng kiểm tra thực tế, xác nhận thiết bị hoạt động hoàn hảo, khu vực buồng phòng sạch sẽ và ký biên bản nghiệm thu bảo dưỡng định kỳ.",
         "Hình 3.83: Bước 9 nghiệm thu hoàn tất công tác bảo dưỡng định kỳ trên Odoo"),
         
        ("Bước 10: Kiểm tra Smart Button trên hồ sơ phòng P.104 cập nhật tích lũy lịch sử bảo trì",
         "Mở hồ sơ phòng P.104: Smart Button 'Thiết bị' hiển thị 2 tài sản cố định và Smart Button 'Bảo trì' ghi nhận tăng thêm 1 lượt bảo dưỡng thành công, lưu vết toàn bộ lịch sử phục vụ công tác thanh tra chất lượng.",
         "Hình 3.84: Bước 10 Smart Button cập nhật lịch sử bảo trì trên hồ sơ phòng P.104 trên Odoo")
    ]
    
    for title, desc, fig in steps_illus:
        add_p(title, bold=True, space_before=6, space_after=2)
        add_p(desc, space_before=0, space_after=4)
        add_figure_caption(fig)

    # Section 3.8.3.2 Ngoại lệ
    add_subheading("3.8.3.2. Ngoại lệ")
    
    add_p(
        "a. Dời lịch bảo dưỡng do phòng đang có khách lưu trú dài ngày (Stay-over)",
        bold=True, space_before=6, space_after=4
    )
    add_p(
        "Bối cảnh: Khi đến hạn bảo dưỡng định kỳ theo lịch trình hệ thống, phòng P.104 đang có khách lưu trú dài ngày "
        "và yêu cầu không làm phiền. Để bảo đảm trải nghiệm riêng tư tuyệt đối của khách hàng lưu trú 4 sao, "
        "bộ phận Kỹ thuật phối hợp với Lễ tân điều chỉnh linh hoạt lịch trình bảo dưỡng:"
    )
    ex_a_steps = [
        ("Bước 1: Tra cứu lịch lưu trú của khách trên Sơ đồ phòng trực quan, phát hiện xung đột thời gian bảo dưỡng.",
         "Hình 3.85: Phát hiện lịch bảo dưỡng định kỳ trùng ngày khách đang lưu trú trên Odoo"),
        ("Bước 2: Kỹ thuật viên chỉnh sửa trường 'Ngày đã lên lịch' (Schedule Date) trên phiếu bảo dưỡng, dời sang khung giờ phòng trống ngay sau thời điểm khách làm thủ tục trả phòng (Check-out).",
         "Hình 3.86: Điều chỉnh dời lịch bảo dưỡng sang khung giờ phòng trống sau check-out trên Odoo")
    ]
    for step_t, fig in ex_a_steps:
        add_p(step_t, bold=True, space_before=4, space_after=2)
        add_figure_caption(fig)

    add_p(
        "b. Phát hiện linh kiện xuống cấp trong đợt bảo dưỡng (Chủ động thay thế phòng ngừa)",
        bold=True, space_before=8, space_after=4
    )
    add_p(
        "Bối cảnh: Trong quá trình vệ sinh và đo đạc kỹ thuật định kỳ, kỹ thuật viên phát hiện tụ quạt dàn lạnh bị giảm trị số điện dung "
        "hoặc đường ống mềm có dấu hiệu rạn nứt lão hóa (chưa gây hỏng hóc ngay nhưng có nguy cơ sự cố cao trong tương lai gần):"
    )
    ex_b_steps = [
        ("Bước 1: Kỹ thuật viên ghi chú cảnh báo hao mòn linh kiện vào phiếu bảo dưỡng định kỳ và đề xuất thay thế phụ tùng phòng ngừa.",
         "Hình 3.87: Ghi nhận cảnh báo linh kiện hao mòn trong quá trình bảo dưỡng định kỳ trên Odoo"),
        ("Bước 2: Tiến hành thay thế tụ quạt và đường ống mới đạt chuẩn kỹ thuật ngay trong đợt bảo dưỡng, triệt tiêu hoàn toàn rủi ro phát sinh sự cố đột xuất.",
         "Hình 3.88: Thay thế linh kiện phòng ngừa trước khi phát sinh sự cố thực tế trên Odoo")
    ]
    for step_t, fig in ex_b_steps:
        add_p(step_t, bold=True, space_before=4, space_after=2)
        add_figure_caption(fig)

    add_p(
        "c. Thiết bị hết niên hạn / suy giảm hiệu suất nghiêm trọng — Chuyển giai đoạn “Loại bỏ” & Thay thế mới",
        bold=True, space_before=8, space_after=4
    )
    add_p(
        "Bối cảnh: Thiết bị đã vận hành qua nhiều năm, hiệu suất làm lạnh giảm sâu, chi phí duy trì bảo dưỡng vượt quá giá trị kinh tế "
        "hoặc lốc máy nén bị hư hại nghiêm trọng không còn khả năng phục hồi an toàn:"
    )
    ex_c_steps = [
        ("Bước 1: Kỹ thuật viên kéo phiếu bảo dưỡng sang cột 'Loại bỏ' (Scrap) trên bảng Kanban của phân hệ Bảo trì để làm căn cứ lập thủ tục thanh lý tài sản cố định.",
         "Hình 3.89: Kéo phiếu bảo trì sang cột Loại bỏ trên Kanban Odoo"),
        ("Bước 2: Kỹ thuật viên gỡ số phòng khỏi hồ sơ thiết bị cũ đã thanh lý và liên kết mã thiết bị mới 100% thay thế vào hồ sơ phòng P.104 trên Odoo.",
         "Hình 3.90: Cập nhật thiết bị thay thế mới vào danh mục trang thiết bị phòng P.104 trên Odoo")
    ]
    for step_t, fig in ex_c_steps:
        add_p(step_t, bold=True, space_before=4, space_after=2)
        add_figure_caption(fig)

    try:
        doc.save(output_path)
        print(f"Generated successfully: {output_path}")
    except PermissionError:
        alt_path = output_path.replace(".docx", "_v2.docx")
        doc.save(alt_path)
        print(f"File đang mở trong Word, đã lưu sang: {alt_path}")
    print(f"Generated successfully: {output_path}")

if __name__ == '__main__':
    out_file = r"f:\Project Hoạch định\ERP-M_hotel_managenment\Bao_Cao_3.8_Quy_Trinh_Quan_Tri_Tai_San_Bao_Tri_MHotel.docx"
    build_section_3_8_docx_preventive(out_file)
