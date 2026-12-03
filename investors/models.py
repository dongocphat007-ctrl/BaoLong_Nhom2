"""Models for investor relations documents across 5 official categories."""

from django.db import models
from core.validators import validate_attachment_file


class InvestorDocument(models.Model):
    """Financial reports, annual reports, shareholder news, risk governance, and charter."""

    CATEGORY_CHOICES = [
        ("bctc", "Báo cáo tài chính"),
        ("bctn", "Báo cáo thường niên"),
        ("co-dong", "Thông tin cổ đông"),
        ("qtrr", "Báo cáo quản trị rủi ro"),
        ("dieu-le", "Điều lệ"),
    ]

    category = models.CharField("Chuyên mục", max_length=20, choices=CATEGORY_CHOICES)
    year = models.PositiveIntegerField("Năm")
    title = models.CharField("Tiêu đề tài liệu", max_length=255)
    summary = models.TextField("Tóm tắt", blank=True)
    pdf_file = models.FileField(
        "Tệp PDF",
        upload_to="investors/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    external_url = models.URLField("Liên kết ngoài (nếu có)", blank=True)
    published_date = models.DateField("Ngày công bố")

    class Meta:
        ordering = ["-year", "-published_date", "id"]
        verbose_name = "Tài liệu Nhà đầu tư"
        verbose_name_plural = "Tài liệu Nhà đầu tư"

    def __str__(self):
        return f"[{self.get_category_display()} - {self.year}] {self.title}"

