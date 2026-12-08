"""Models for claim guidelines, downloadable forms, and online claim submissions."""

from datetime import date
import uuid
from django.db import models
from django.urls import reverse
from django.utils import timezone
from core.validators import validate_attachment_file


class ClaimGuide(models.Model):
    """Claim resolution guide for one of the 5 insurance lines."""

    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    summary = models.TextField()
    effective_date = models.DateField(
        "Ngày hiệu lực áp dụng",
        default=date(2026, 7, 1),
    )
    steps_content = models.TextField(help_text="Các bước quy trình bồi thường")
    documents_required = models.TextField(help_text="Danh mục chứng từ hồ sơ")
    process_pdf = models.FileField(
        upload_to="claims/guides/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    checklist_pdf = models.FileField(
        upload_to="claims/checklists/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Hướng dẫn bồi thường"
        verbose_name_plural = "Hướng dẫn bồi thường"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("claims:guide_detail", kwargs={"slug": self.slug})


class ClaimFormFile(models.Model):
    """Downloadable DOCX/PDF claim form template belonging to a ClaimGuide."""

    guide = models.ForeignKey(
        ClaimGuide, on_delete=models.CASCADE, related_name="form_files"
    )
    form_code = models.CharField(max_length=50)
    title = models.CharField(max_length=200)
    doc_file = models.FileField(
        upload_to="claims/forms/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Biểu mẫu bồi thường"
        verbose_name_plural = "Biểu mẫu bồi thường"

    def __str__(self):
        return f"{self.form_code} — {self.title}"


class ClaimRequest(models.Model):
    """Customer claim notification or support request submitted online."""

    STATUS_CHOICES = [
        ("received", "Đã tiếp nhận"),
        ("reviewing", "Đang thẩm định"),
        ("approved", "Đã duyệt chi trả"),
        ("rejected", "Từ chối / Cần bổ sung"),
    ]

    claim_code = models.CharField(max_length=32, unique=True, editable=False)
    full_name = models.CharField("Họ và tên", max_length=150)
    phone = models.CharField("Số điện thoại", max_length=20)
    email = models.EmailField("Email")
    policy_number = models.CharField("Số GCNBH / Hợp đồng", max_length=60, blank=True)
    title = models.CharField("Tiêu đề", max_length=200)
    content = models.TextField("Nội dung")
    attachment = models.FileField(
        "Tệp đính kèm (tùy chọn)",
        upload_to="claims/requests/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    status = models.CharField(
        "Trạng thái xử lý", max_length=20, choices=STATUS_CHOICES, default="received"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Yêu cầu giải quyết bồi thường"
        verbose_name_plural = "Yêu cầu giải quyết bồi thường"

    def save(self, *args, **kwargs):
        if not self.claim_code:
            stamp = timezone.now().strftime("%Y%m%d")
            suffix = uuid.uuid4().hex[:4].upper()
            self.claim_code = f"BT-{stamp}-{suffix}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.claim_code} — {self.full_name}"

