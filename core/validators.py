"""Shared validators and pagination helpers used across BaoLong_Nhom2 apps."""

import os
import re
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator


PHONE_PATTERN = re.compile(r"^(0|\+?84)[1-9][0-9]{7,9}$")
CV_ALLOWED_EXTENSIONS = {".rar", ".zip", ".doc", ".docx", ".pdf"}
MAX_CV_BYTES = 1024 * 1024  # < 1MB


def normalize_vietnam_phone(value):
    """Strip spaces, parentheses, dots, and hyphens from a phone input."""
    return re.sub(r"[\s().-]", "", str(value or ""))


def validate_vietnam_phone(value):
    """Validate Vietnamese landline or mobile phone numbers in domestic or +84 E.164 format."""
    normalized = normalize_vietnam_phone(value)
    if not PHONE_PATTERN.match(normalized):
        raise ValidationError(
            "Số điện thoại không hợp lệ (ví dụ: 0901234567 hoặc +84 28 3823 9219)."
        )


def validate_cv_file(uploaded_file):
    """Allow only .rar, .zip, .doc, .docx, .pdf files strictly smaller than 1MB."""
    if not uploaded_file:
        return
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    if ext not in CV_ALLOWED_EXTENSIONS:
        raise ValidationError(
            "Chỉ chấp nhận tệp định dạng: .rar, .zip, .doc, .docx, .pdf."
        )
    if uploaded_file.size >= MAX_CV_BYTES:
        raise ValidationError("Dung lượng tệp đính kèm phải nhỏ hơn 1MB.")


def validate_attachment_file(uploaded_file, allowed_exts=None, max_mb=5):
    """Validate generic attachment extension and max size."""
    if not uploaded_file:
        return
    exts = allowed_exts or {".pdf", ".doc", ".docx", ".jpg", ".jpeg", ".png"}
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    if ext not in exts:
        raise ValidationError(f"Định dạng tệp không hợp lệ ({', '.join(sorted(exts))}).")
    if uploaded_file.size > max_mb * 1024 * 1024:
        raise ValidationError(f"Dung lượng tệp tối đa là {max_mb}MB.")


def paginate_queryset(request, items, per_page=10):
    """Return a Page object for a list or QuerySet using ?page= query param."""
    paginator = Paginator(items, per_page)
    page_number = request.GET.get("page")
    return paginator.get_page(page_number)

