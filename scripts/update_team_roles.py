from pathlib import Path
from docx import Document
from pptx import Presentation

ROOT = Path(__file__).resolve().parents[1]
ROLE_LONG = (
    "Hỗ trợ kiểm tra dữ liệu sau xử lý, đối chiếu các KPI chính giữa SQL Server, "
    "Power BI và báo cáo; rà soát nội dung báo cáo, hỗ trợ chuẩn bị slide và "
    "kiểm tra tính thống nhất của số liệu trước khi trình bày."
)
ROLE_SHORT = "Hỗ trợ kiểm tra dữ liệu, đối chiếu KPI, rà soát báo cáo và chuẩn bị slide"
GIA_HUY_ROLE = "Hỗ trợ tổng hợp hình ảnh minh chứng, kiểm tra định dạng báo cáo và chuẩn bị nội dung trình bày"

replacements = {
    "Nguyễn Thành Thái": "Lê Nhựt Thái",
    "Hỗ trợ nhóm / Bổ sung nhiệm vụ nếu cần": ROLE_SHORT,
    "Bổ sung nhiệm vụ nếu cần": ROLE_SHORT,
}

# Markdown files
for path in [ROOT / "docs" / "TOM_TAT_DU_AN_GUI_THANH_VIEN_NHOM.md", ROOT / "README.md"]:
    if not path.exists():
        continue
    text = path.read_text(encoding="utf-8")
    text = text.replace("Nguyễn Thành Thái", "Lê Nhựt Thái")
    text = text.replace("| Lê Nhựt Thái | Bổ sung nhiệm vụ nếu cần |", f"| Lê Nhựt Thái | {ROLE_SHORT} |")
    text = text.replace("| Hồ Gia Huy | Bổ sung nhiệm vụ nếu cần |", f"| Hồ Gia Huy | {GIA_HUY_ROLE} |")
    path.write_text(text, encoding="utf-8")

# DOCX report
report = ROOT / "docs" / "Bao_cao_DATN_Phan_tich_hanh_vi_khach_hang_va_hieu_qua_kinh_doanh.docx"
if report.exists():
    doc = Document(report)
    for p in doc.paragraphs:
        for old, new in replacements.items():
            if old in p.text:
                for r in p.runs:
                    r.text = r.text.replace(old, new)
    for table in doc.tables:
        for row in table.rows:
            cells = [c.text.strip() for c in row.cells]
            if cells and cells[0] == "Lê Nhựt Thái":
                row.cells[1].text = ROLE_LONG
            if cells and cells[0] == "Hồ Gia Huy" and "Bổ sung" in row.cells[1].text:
                row.cells[1].text = GIA_HUY_ROLE
            for cell in row.cells:
                for p in cell.paragraphs:
                    for old, new in replacements.items():
                        if old in p.text:
                            for r in p.runs:
                                r.text = r.text.replace(old, new)
    # Fix appendix numbering visible in paragraph headings.
    numbering = {"20.1": "21.1", "20.2": "21.2", "20.3": "21.3", "20.4": "21.4", "20.5": "21.5", "20.6": "21.6", "20.7": "21.7"}
    for p in doc.paragraphs:
        for old, new in numbering.items():
            if p.text.startswith(old):
                for r in p.runs:
                    r.text = r.text.replace(old, new)
    doc.save(report)

# PPTX files
for ppt in [ROOT / "docs" / "DATN_Ecommerce_Presentation_Detailed_26slides.pptx", ROOT / "docs" / "Slide_DATN_Phan_tich_hanh_vi_khach_hang_va_hieu_qua_kinh_doanh.pptx"]:
    if not ppt.exists():
        continue
    prs = Presentation(ppt)
    for slide in prs.slides:
        for shape in slide.shapes:
            if not hasattr(shape, "text_frame") or shape.text_frame is None:
                continue
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.text = run.text.replace("Nguyễn Thành Thái", "Lê Nhựt Thái")
                    run.text = run.text.replace("Hỗ trợ nhóm / Bổ sung nhiệm vụ nếu cần", ROLE_SHORT)
                    run.text = run.text.replace("Bổ sung nhiệm vụ nếu cần", ROLE_SHORT)
    prs.save(ppt)

print("Updated team roles and appendix numbering.")
