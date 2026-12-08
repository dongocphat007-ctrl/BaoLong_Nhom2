"""PDF and OOXML DOCX builders for claims guides and downloadable templates."""

import io
import re
import unicodedata
import zipfile
from xml.sax.saxutils import escape

from core.i18n import translate_text


def _to_ascii_clean(text):
    """Normalize Vietnamese text into clean ASCII safe for minimal PDF streams and filenames."""
    cleaned = str(text or "").replace("đ", "d").replace("Đ", "D")
    ascii_text = unicodedata.normalize("NFKD", cleaned).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", ascii_text).strip()


def safe_download_slug(text):
    """Build an ASCII-only filename slug without broken encoding."""
    ascii_text = _to_ascii_clean(text)
    slug = re.sub(r"[^A-Za-z0-9_-]+", "-", ascii_text).strip("-")
    return slug or "document"


def _pdf_escape(line):
    return (
        _to_ascii_clean(line)
        .replace("\\", "/")
        .replace("(", "[")
        .replace(")", "]")
    )


def build_claim_guide_pdf_bytes(guide, kind="process"):
    """Build a valid multi-line %PDF-1.4 guide or checklist document."""
    en_title = translate_text(guide.title, "en") or guide.slug
    heading = "CLAIMS SETTLEMENT PROCESS" if kind == "process" else "REQUIRED CLAIM DOCUMENT CHECKLIST"
    raw_body = guide.steps_content if kind == "process" else guide.documents_required
    en_body = translate_text(raw_body, "en") or raw_body
    eff_date = guide.effective_date.strftime("%d/%m/%Y") if guide.effective_date else "01/07/2026"

    lines = [
        ("F1", 15, "BAO LONG INSURANCE CORPORATION"),
        ("F1", 12, f"{heading} - {_pdf_escape(en_title)[:58]}"),
        ("F1", 10, f"Effective from: {eff_date} | 24/7 Claims Hotline: 1900 545517"),
        ("F1", 10, "Head Office: 185 Dien Bien Phu, Tan Dinh Ward, Ho Chi Minh City | Tel: +84 28 3823 9219"),
        ("F1", 10, "-----------------------------------------------------------------------"),
    ]
    for raw_line in en_body.splitlines():
        clean_line = _pdf_escape(raw_line)
        if clean_line:
            lines.append(("F1", 11, clean_line[:88]))

    cmds = ["BT", "52 760 Td"]
    first = True
    for font, size, txt in lines:
        if not first:
            cmds.append("0 -22 Td")
        first = False
        cmds.append(f"/{font} {size} Tf ({txt}) Tj")
    cmds.append("ET")
    stream = "\n".join(cmds).encode("ascii")

    objects = [
        b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >> endobj\n",
        b"4 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
        b"5 0 obj << /Length " + str(len(stream)).encode("ascii") + b" >> stream\n" + stream + b"\nendstream endobj\n",
    ]
    buf = bytearray(b"%PDF-1.4\n")
    offsets = []
    for obj in objects:
        offsets.append(len(buf))
        buf.extend(obj)
    xref_pos = len(buf)
    buf.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets:
        buf.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    buf.extend(
        f"trailer << /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode(
            "ascii"
        )
    )
    return bytes(buf)


def build_claim_form_docx_bytes(form_file):
    """Build a valid minimal OOXML .docx document for a downloadable claim form."""
    guide = form_file.guide
    eff_date = guide.effective_date.strftime("%d/%m/%Y") if guide.effective_date else "01/07/2026"
    paragraphs = [
        "TỔNG CÔNG TY CỔ PHẦN BẢO HIỂM BẢO LONG (BAO LONG INSURANCE)",
        f"Biểu mẫu / Form Code: {form_file.form_code}",
        f"Tên biểu mẫu / Title: {form_file.title}",
        f"Nghiệp vụ / Line of Business: {guide.title}",
        f"Áp dụng từ ngày / Effective from: {eff_date}",
        "Hotline hỗ trợ 24/7: 1900 545517 | Email: info@baohiembaolong.vn",
        "Trụ sở chính: 185 Điện Biên Phủ, Phường Tân Định, TP. Hồ Chí Minh (+84 28 3823 9219)",
        "------------------------------------------------------------------",
        "1. Thông tin người yêu cầu bảo hiểm / Claimant Full Name: ..............................",
        "2. Số điện thoại / Phone Number: ..............................",
        "3. Số GCNBH / Policy / Certificate No.: ..............................",
        "4. Ngày xảy ra sự kiện bảo hiểm / Date of Loss: ....../....../20......",
        "5. Mô tả chi tiết tổn thất / Incident Description: ........................................",
        "6. Hồ sơ chứng từ đính kèm / Attached Supporting Documents: ..............................",
        "Chữ ký & Họ tên người yêu cầu / Signature: ..............................",
    ]
    para_xml = "".join(
        f"<w:p><w:r><w:t xml:space=\"preserve\">{escape(p)}</w:t></w:r></w:p>"
        for p in paragraphs
    )
    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{para_xml}<w:sectPr/></w:body>"
        "</w:document>"
    ).encode("utf-8")

    content_types_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        "</Types>"
    ).encode("utf-8")

    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
        'Target="word/document.xml"/>'
        "</Relationships>"
    ).encode("utf-8")

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.writestr("word/document.xml", document_xml)
    return buf.getvalue()
