from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR
from pathlib import Path

OUT = Path(r"C:/Users/USER/DATN-ecommerce-customer-sales-2020-2026/docs/Slide_DATN_Phan_tich_hanh_vi_khach_hang_va_hieu_qua_kinh_doanh.pptx")
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(31, 78, 121)
TEAL = RGBColor(0, 166, 166)
BLUE = RGBColor(37, 99, 235)
GREEN = RGBColor(16, 185, 129)
ORANGE = RGBColor(245, 158, 11)
RED = RGBColor(239, 68, 68)
PURPLE = RGBColor(124, 58, 237)
SLATE = RGBColor(100, 116, 139)
BG = RGBColor(244, 247, 250)
WHITE = RGBColor(255, 255, 255)
TEXT = RGBColor(31, 41, 55)
MUTED = RGBColor(107, 114, 128)
BORDER = RGBColor(217, 226, 236)

TITLE = "Phân tích hành vi khách hàng và hiệu quả kinh doanh\ntrên nền tảng thương mại điện tử"
TEAM = "Nhóm thực hiện: Phạm Minh Tài, Nguyễn Đình Mai Vy, Nguyễn Thị Mỹ Huyền, Nguyễn Bảo Thi, Lê Nhựt Thái, Hồ Gia Huy"
SUB = "DATN • Lớp DP20302 • GVHD: Nguyễn Phạm Khánh Ngọc"


def set_bg(slide, color=BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text(slide, text, x, y, w, h, size=18, bold=False, color=TEXT, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    r = p.runs[0]
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return box


def add_title(slide, text, subtitle=None):
    add_text(slide, text, 0.65, 0.35, 8.9, 0.65, 30, True, NAVY)
    if subtitle:
        add_text(slide, subtitle, 0.68, 1.02, 11.6, 0.35, 13, False, MUTED)


def add_round_rect(slide, x, y, w, h, fill=WHITE, line=BORDER, radius=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = line
    shape.line.width = Pt(1)
    return shape


def add_card(slide, x, y, w, h, label, value, color=NAVY, note=None):
    add_round_rect(slide, x, y, w, h)
    add_text(slide, value, x+0.18, y+0.18, w-0.36, 0.42, 22, True, color)
    add_text(slide, label, x+0.18, y+0.68, w-0.36, 0.35, 11, False, MUTED)
    if note:
        add_text(slide, note, x+0.18, y+1.02, w-0.36, 0.28, 9, False, MUTED)


def add_bullets(slide, items, x, y, w, h, size=16, color=TEXT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear(); tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.space_after = Pt(6)
        p.font.name = "Calibri"
        p.font.size = Pt(size)
        p.font.color.rgb = color
    return box


def add_section_badge(slide, text, x, y, color=TEAL):
    shp = add_round_rect(slide, x, y, 1.4, 0.35, fill=color, line=color)
    add_text(slide, text, x+0.05, y+0.055, 1.3, 0.18, 9, True, WHITE, PP_ALIGN.CENTER)
    return shp


def add_placeholder(slide, x, y, w, h, text):
    shp = add_round_rect(slide, x, y, w, h, fill=RGBColor(232, 238, 243), line=BORDER)
    add_text(slide, text, x+0.25, y+h/2-0.25, w-0.5, 0.5, 16, True, SLATE, PP_ALIGN.CENTER)
    return shp


def slide_cover():
    slide = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide, NAVY)
    add_text(slide, "BÁO CÁO DỰ ÁN DATN", 0.75, 0.6, 5, 0.4, 16, True, TEAL)
    add_text(slide, TITLE, 0.75, 1.35, 10.8, 1.45, 36, True, WHITE)
    add_text(slide, "E-Commerce Sales Performance & Customer Behavior Analytics", 0.78, 3.05, 9.7, 0.35, 18, False, RGBColor(202,220,252))
    add_text(slide, SUB, 0.78, 5.75, 9.5, 0.35, 15, False, WHITE)
    add_text(slide, TEAM, 0.78, 6.22, 11.6, 0.55, 13, False, RGBColor(202,220,252))
    for i,c in enumerate([TEAL, BLUE, GREEN, ORANGE]):
        shp=slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.3+i*0.55), Inches(4.7-i*0.16), Inches(0.42), Inches(0.42))
        shp.fill.solid(); shp.fill.fore_color.rgb=c; shp.line.color.rgb=c


def slide_agenda():
    slide = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide, "Nội dung trình bày", "Từ dữ liệu gốc đến dashboard Power BI và insight kinh doanh")
    items = ["1. Giới thiệu đề tài và mục tiêu", "2. Dữ liệu đầu vào và kiểm tra chất lượng", "3. Làm sạch dữ liệu, Star Schema và SQL Server", "4. Thiết kế dashboard Power BI", "5. Kết quả phân tích chính", "6. Khó khăn, hướng xử lý và kết luận"]
    colors=[NAVY,TEAL,BLUE,GREEN,ORANGE,PURPLE]
    for idx,item in enumerate(items):
        row=idx//2; col=idx%2; x=0.9+col*6.0; y=1.65+row*1.35
        add_round_rect(slide,x,y,5.25,0.9)
        shp=slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x+0.18), Inches(y+0.19), Inches(0.5), Inches(0.5)); shp.fill.solid(); shp.fill.fore_color.rgb=colors[idx]; shp.line.color.rgb=colors[idx]
        add_text(slide, str(idx+1), x+0.31, y+0.29, 0.25, 0.2, 11, True, WHITE, PP_ALIGN.CENTER)
        add_text(slide, item[3:], x+0.85, y+0.25, 4.1, 0.36, 16, True, TEXT)


def slide_intro():
    slide = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide, "Giới thiệu đề tài", "Phân tích dữ liệu thương mại điện tử phục vụ ra quyết định")
    add_round_rect(slide,0.8,1.55,5.5,4.6)
    add_text(slide,"Bối cảnh",1.15,1.85,2,0.35,22,True,NAVY)
    add_bullets(slide,["Dữ liệu thương mại điện tử phát sinh từ đơn hàng, khách hàng, sản phẩm, thanh toán, thiết bị và đánh giá.","Nếu không xử lý và trực quan hóa, dữ liệu khó hỗ trợ ra quyết định.","Dự án mô phỏng quy trình BI: làm sạch dữ liệu → SQL Server → Power BI dashboard."],1.15,2.35,4.75,2.8,15)
    add_card(slide,7.0,1.55,2.2,1.25,"Đơn hàng","25,000",NAVY)
    add_card(slide,9.55,1.55,2.2,1.25,"Khách hàng","8,000",TEAL)
    add_card(slide,7.0,3.15,2.2,1.25,"Doanh thu","$3.14M",GREEN)
    add_card(slide,9.55,3.15,2.2,1.25,"Hoàn trả","8.08%",ORANGE)
    add_text(slide,"Lưu ý: Dữ liệu dùng cho mục đích học tập/mô phỏng, không đại diện cho một công ty cụ thể.",7.0,5.05,4.8,0.55,13,False,MUTED)


def slide_goals():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Mục tiêu dự án","Kết quả cần đạt được sau quá trình xử lý và phân tích")
    goals=[("Chuẩn hóa dữ liệu","Kiểm tra, làm sạch và chuyển đổi dữ liệu CSV gốc."),("Thiết kế mô hình","Tạo Star Schema gồm fact_orders và các bảng dimension."),("Lưu trữ SQL Server","Đưa dữ liệu đã xử lý vào database DATN_Ecommerce."),("Dashboard Power BI","Trực quan hóa doanh thu, đơn hàng, khách hàng, sản phẩm và hành vi."),("Rút ra insight","Đưa ra nhận xét dựa trên số liệu đã kiểm tra, không suy đoán quá mức.")]
    for i,(h,b) in enumerate(goals):
        x=0.9+(i%2)*6.0; y=1.45+(i//2)*1.45
        if i==4: x=3.9
        add_round_rect(slide,x,y,5.35,1.05)
        add_section_badge(slide,f"Mục tiêu {i+1}",x+0.25,y+0.2,[NAVY,TEAL,BLUE,GREEN,ORANGE][i])
        add_text(slide,h,x+1.85,y+0.16,3.2,0.3,17,True,TEXT)
        add_text(slide,b,x+1.85,y+0.52,3.2,0.32,12,False,MUTED)


def slide_workflow():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Quy trình thực hiện","Luồng xử lý từ dữ liệu thô đến báo cáo phân tích")
    steps=[("Raw CSV","orders, customers, product, monthly"),("Python Cleaning","chuẩn hóa, kiểm tra, tạo cột mới"),("Star Schema","fact_orders + dimensions"),("SQL Server","DATN_Ecommerce"),("Power BI","dashboard và insight")]
    colors=[NAVY,TEAL,BLUE,GREEN,ORANGE]
    for i,(h,b) in enumerate(steps):
        x=0.65+i*2.52; y=2.35
        add_round_rect(slide,x,y,2.05,1.4,fill=WHITE,line=colors[i])
        add_text(slide,h,x+0.12,y+0.25,1.82,0.28,17,True,colors[i],PP_ALIGN.CENTER)
        add_text(slide,b,x+0.12,y+0.68,1.82,0.42,10,False,MUTED,PP_ALIGN.CENTER)
        if i<4:
            add_text(slide,"→",x+2.05,y+0.47,0.45,0.35,28,True,SLATE,PP_ALIGN.CENTER)
    add_text(slide,"Nguyên tắc: không sửa trực tiếp dữ liệu gốc; mọi bước xử lý được viết bằng script để có thể chạy lại và kiểm tra.",1.1,5.2,11.2,0.45,16,True,NAVY,PP_ALIGN.CENTER)


def slide_dataset():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Dữ liệu đầu vào","4 file CSV chính trong thư mục data/raw")
    rows=[("orders.csv","25,000 dòng","Đơn hàng, doanh thu, trạng thái, hành vi mua"),("customers.csv","8,000 dòng","Thông tin khách hàng, quốc gia, hạng thành viên"),("product_summary.csv","140 dòng","Sản phẩm, danh mục, giá, rating, return rate"),("monthly_revenue.csv","75 dòng","Tổng hợp doanh thu tháng để tham khảo xu hướng")]
    for i,(f,n,role) in enumerate(rows):
        y=1.45+i*1.05
        add_round_rect(slide,0.85,y,11.6,0.78)
        add_text(slide,f,1.1,y+0.19,2.4,0.25,16,True,NAVY)
        add_text(slide,n,3.75,y+0.19,1.8,0.25,15,True,TEAL)
        add_text(slide,role,5.9,y+0.19,5.95,0.25,14,False,TEXT)
    add_text(slide,"Dashboard chính ưu tiên tính KPI từ fact_orders sau xử lý để đảm bảo số liệu chi tiết và nhất quán.",1.05,6.0,11.2,0.35,14,False,MUTED)


def slide_quality():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Kiểm tra chất lượng dữ liệu","Các vấn đề quan trọng được kiểm tra trước khi phân tích")
    add_card(slide,0.85,1.45,2.45,1.25,"Dòng trùng","0",GREEN)
    add_card(slide,3.55,1.45,2.45,1.25,"Thiếu rating","15,749",ORANGE,"63.00% đơn hàng")
    add_card(slide,6.25,1.45,2.45,1.25,"Công thức tiền","Khớp",GREEN)
    add_card(slide,8.95,1.45,2.45,1.25,"Return Rate","8.08%",ORANGE)
    add_round_rect(slide,0.9,3.15,5.5,2.5)
    add_text(slide,"Cách xử lý customer_rating",1.15,3.45,4.5,0.32,20,True,NAVY)
    add_bullets(slide,["Không xóa dòng thiếu rating vì sẽ làm mất nhiều đơn hàng.","Giữ nguyên customer_rating để tính điểm TB trên nhóm có đánh giá.","Tạo has_rating và rating_status để phân biệt Rated/Not rated."],1.15,3.95,4.8,1.25,14)
    add_round_rect(slide,7.05,3.15,4.95,2.5)
    add_text(slide,"Điểm cần lưu ý",7.3,3.45,4.2,0.32,20,True,NAVY)
    add_bullets(slide,["dim_date bắt đầu từ 2011 vì có ngày đăng ký khách hàng.","Dữ liệu đơn hàng bắt đầu từ 2020.","Năm 2026 chưa đủ cả năm nên không kết luận mạnh."],7.3,3.95,4.25,1.25,14)


def slide_model():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Mô hình dữ liệu Star Schema","fact_orders là bảng trung tâm, liên kết với các bảng chiều")
    add_round_rect(slide,5.15,2.55,3.0,1.15,fill=NAVY,line=NAVY)
    add_text(slide,"fact_orders\n25,000 đơn hàng",5.32,2.78,2.65,0.5,18,True,WHITE,PP_ALIGN.CENTER)
    dims=[("dim_customers",1.0,1.25,TEAL),("dim_products",9.6,1.25,BLUE),("dim_date",1.0,4.8,GREEN),("dim_payment",9.6,4.8,ORANGE),("dim_device",5.15,5.35,PURPLE)]
    for name,x,y,c in dims:
        add_round_rect(slide,x,y,2.65,0.85,fill=WHITE,line=c)
        add_text(slide,name,x+0.1,y+0.27,2.45,0.25,15,True,c,PP_ALIGN.CENTER)
    add_text(slide,"Quan hệ khuyến nghị: Many-to-one (*:1), Single direction, Active",2.1,6.65,9.1,0.3,14,False,MUTED,PP_ALIGN.CENTER)


def slide_sql():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Lưu trữ dữ liệu trong SQL Server","Database DATN_Ecommerce dùng để kiểm tra và kết nối Power BI")
    add_round_rect(slide,0.85,1.45,5.3,4.65)
    add_text(slide,"SQL Server",1.15,1.8,4.4,0.35,24,True,NAVY)
    add_bullets(slide,["Server: MINH\\MINHTAI_SQL_DEV","Database: DATN_Ecommerce","Bảng fact/dimension được nạp từ data/processed","Dùng query để kiểm tra số dòng, khóa liên kết và KPI"],1.15,2.35,4.55,2.3,15)
    add_placeholder(slide,6.8,1.45,5.2,4.65,"CHÈN ẢNH\nSQL Server / Power BI loaded tables")


def slide_dashboard_design():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Thiết kế dashboard Power BI","Modern E-Commerce Blue / Teal")
    add_placeholder(slide,0.85,1.35,5.6,4.9,"CHÈN ẢNH\nPower BI Model View / Dashboard Theme")
    add_round_rect(slide,7.05,1.35,4.95,4.9)
    add_text(slide,"Nguyên tắc thiết kế",7.35,1.7,4.2,0.35,22,True,NAVY)
    add_bullets(slide,["Ưu tiên KPI dễ đọc ở phần đầu.","Dùng slicer năm, quốc gia, danh mục.","Màu sắc thống nhất: navy, teal, xanh lá, cam, đỏ.","Không lặp lại biểu đồ cùng ý nghĩa.","Insight phải dựa trên số liệu đã kiểm tra."],7.35,2.25,4.1,2.4,14)


def slide_overview():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Page 1 - Business Overview","Tổng quan hiệu suất kinh doanh thương mại điện tử")
    add_placeholder(slide,0.75,1.35,7.25,4.95,"CHÈN ẢNH DASHBOARD\nTổng quan kinh doanh")
    add_round_rect(slide,8.35,1.35,4.2,4.95)
    add_text(slide,"Nội dung chính",8.65,1.7,3.5,0.3,21,True,NAVY)
    add_bullets(slide,["Tổng doanh thu, đơn hàng, khách hàng, AOV.","Tỷ lệ hoàn trả và tỷ lệ giao hàng.","Xu hướng doanh thu theo thời gian.","Doanh thu theo danh mục, quốc gia, thanh toán, trạng thái đơn."],8.65,2.25,3.45,1.85,14)
    add_text(slide,"Insight nổi bật",8.65,4.45,3.5,0.3,18,True,TEAL)
    add_text(slide,"Electronics chiếm 36.63% doanh thu; United States chiếm 31.19%; Return Rate là 8.08%.",8.65,4.85,3.45,0.72,13,False,TEXT)


def slide_customer():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Page 2 - Customer Analysis","Phân tích khách hàng theo thị trường, độ tuổi và phân khúc")
    add_placeholder(slide,0.75,1.35,7.25,4.95,"CHÈN ẢNH DASHBOARD\nCustomer Analysis")
    add_round_rect(slide,8.35,1.35,4.2,4.95)
    add_text(slide,"Trả lời câu hỏi",8.65,1.7,3.5,0.3,21,True,NAVY)
    add_bullets(slide,["Khách hàng đến từ quốc gia nào?","Nhóm tuổi/hạng thành viên nào tạo doanh thu cao?","Nhóm Active/Churned phân bố ra sao?","Bảng chi tiết giúp xem theo country và membership tier."],8.65,2.25,3.45,2.0,14)
    add_text(slide,"Người phụ trách: Nguyễn Đình Mai Vy",8.65,5.2,3.45,0.3,13,True,TEAL)


def slide_product():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Page 3-4 - Product & Return Analysis","Phân tích hiệu quả sản phẩm và rủi ro hoàn trả")
    add_placeholder(slide,0.75,1.35,5.6,4.95,"CHÈN ẢNH\nProduct Performance")
    add_placeholder(slide,6.75,1.35,5.6,4.95,"CHÈN ẢNH\nReturn Analysis")
    add_text(slide,"Mục tiêu: xác định danh mục/sản phẩm đóng góp doanh thu tốt và nhóm có tỷ lệ hoàn trả cần theo dõi.",1.0,6.55,11.3,0.35,14,False,MUTED,PP_ALIGN.CENTER)


def slide_behavior():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Page 5 - Behavior & Payment Analysis","Hành vi mua hàng, thiết bị, thanh toán và đánh giá")
    add_placeholder(slide,0.75,1.35,7.25,4.95,"CHÈN ẢNH DASHBOARD\nBehavior & Payment")
    add_round_rect(slide,8.35,1.35,4.2,4.95)
    add_text(slide,"Insight đã kiểm tra",8.65,1.7,3.5,0.3,21,True,NAVY)
    add_bullets(slide,["Mobile chiếm 55.96% số đơn hàng.","Credit Card chiếm 38.25% doanh thu thanh toán.","Chỉ 37.00% đơn hàng có đánh giá.","63.00% đơn hàng chưa có rating nên cần tách Rated/Not rated."],8.65,2.25,3.45,2.0,14)
    add_text(slide,"Người phụ trách: Nguyễn Bảo Thi",8.65,5.2,3.45,0.3,13,True,TEAL)


def slide_insights():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Kết quả phân tích chính","Các nhận xét dựa trên số liệu đã kiểm tra")
    insights=[("$3.14M","Tổng doanh thu",NAVY),("25,000","Tổng đơn hàng",TEAL),("125.46 USD","AOV",BLUE),("8.08%","Return Rate",ORANGE),("36.63%","Electronics",GREEN),("31.19%","United States",PURPLE)]
    for i,(v,l,c) in enumerate(insights):
        x=0.85+(i%3)*4.05; y=1.55+(i//3)*1.65
        add_card(slide,x,y,3.45,1.25,l,v,c)
    add_text(slide,"Lưu ý khi trình bày: không kết luận nguyên nhân nếu dữ liệu không chứng minh trực tiếp; năm 2026 là dữ liệu chưa đủ cả năm.",1.0,6.25,11.3,0.45,14,True,MUTED,PP_ALIGN.CENTER)


def slide_difficulties():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Khó khăn và cách xử lý","Các vấn đề nhóm gặp trong quá trình làm dữ liệu và dashboard")
    items=[("Thiếu customer_rating 63%","Không xóa dòng; tạo has_rating và rating_status."),("dim_date có năm 2011","Giải thích do bao phủ registration_date; khi phân tích doanh thu tập trung 2020-2026."),("Boolean trong DAX","Dùng TRUE() cho returned, has_rating, is_repeat_customer nếu Power BI nhận dạng True/False."),("Dashboard dễ bị rối","Dùng theme thống nhất, tránh biểu đồ trùng ý nghĩa, giữ slicer quan trọng.")]
    for i,(h,b) in enumerate(items):
        x=0.95+(i%2)*5.9; y=1.55+(i//2)*1.85
        add_round_rect(slide,x,y,5.25,1.3)
        add_text(slide,h,x+0.25,y+0.22,4.8,0.3,18,True,NAVY)
        add_text(slide,b,x+0.25,y+0.65,4.75,0.4,13,False,TEXT)


def slide_limit_future():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide)
    add_title(slide,"Hạn chế và hướng phát triển","Nhìn nhận phạm vi hiện tại và khả năng mở rộng")
    add_round_rect(slide,0.85,1.45,5.55,4.65)
    add_text(slide,"Hạn chế",1.15,1.8,4,0.35,22,True,ORANGE)
    add_bullets(slide,["Dữ liệu mô phỏng, không đại diện trực tiếp cho doanh nghiệp cụ thể.","Không có dữ liệu nguyên nhân hoàn trả.","customer_rating thiếu nhiều nên phân tích rating cần thận trọng.","Năm 2026 chưa đủ cả năm."],1.15,2.35,4.65,2.1,14)
    add_round_rect(slide,6.95,1.45,5.55,4.65)
    add_text(slide,"Hướng phát triển",7.25,1.8,4,0.35,22,True,GREEN)
    add_bullets(slide,["Bổ sung lý do hoàn trả và dữ liệu marketing.","Xây dựng mô hình dự đoán churn/khả năng hoàn trả.","Tự động hóa cập nhật dữ liệu từ SQL Server sang Power BI.","Tạo dashboard theo vai trò người dùng."],7.25,2.35,4.65,2.1,14)


def slide_conclusion():
    slide=prs.slides.add_slide(prs.slide_layouts[6]); set_bg(slide,NAVY)
    add_text(slide,"Kết luận",0.85,0.75,5,0.5,36,True,WHITE)
    add_text(slide,"Dự án đã xây dựng được quy trình phân tích dữ liệu thương mại điện tử từ CSV gốc đến dashboard Power BI.",0.9,1.65,10.8,0.45,20,False,RGBColor(202,220,252))
    add_round_rect(slide,0.95,2.65,3.5,1.15,fill=WHITE,line=WHITE)
    add_text(slide,"Dữ liệu sạch",1.2,2.95,3.0,0.3,20,True,NAVY,PP_ALIGN.CENTER)
    add_round_rect(slide,4.95,2.65,3.5,1.15,fill=WHITE,line=WHITE)
    add_text(slide,"SQL Server",5.2,2.95,3.0,0.3,20,True,TEAL,PP_ALIGN.CENTER)
    add_round_rect(slide,8.95,2.65,3.5,1.15,fill=WHITE,line=WHITE)
    add_text(slide,"Power BI Insight",9.2,2.95,3.0,0.3,20,True,BLUE,PP_ALIGN.CENTER)
    add_text(slide,"Nhóm rút ra được các insight về doanh thu, danh mục sản phẩm, quốc gia, trạng thái đơn hàng, thiết bị mua hàng, thanh toán và đánh giá khách hàng.",1.0,4.6,11.1,0.75,18,False,WHITE,PP_ALIGN.CENTER)
    add_text(slide,"Q&A",5.4,6.05,2.5,0.6,40,True,TEAL,PP_ALIGN.CENTER)

for f in [slide_cover, slide_agenda, slide_intro, slide_goals, slide_workflow, slide_dataset, slide_quality, slide_model, slide_sql, slide_dashboard_design, slide_overview, slide_customer, slide_product, slide_behavior, slide_insights, slide_difficulties, slide_limit_future, slide_conclusion]:
    f()

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(OUT)
