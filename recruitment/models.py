"""Models for job postings, CV applications, and agent registrations."""

from django.db import models
from django.urls import reverse
from core.validators import validate_cv_file
from network.models import Province, Ward


class JobPosting(models.Model):
    """Open recruitment position."""

    title = models.CharField("Vị trí", max_length=200)
    location = models.CharField("Khu vực", max_length=120)
    submission_unit = models.CharField(
        "Nộp đơn tại", max_length=150, default="Trụ sở chính — Ban Nhân sự"
    )
    deadline = models.DateField("Hạn nộp hồ sơ")
    year = models.PositiveIntegerField("Năm tuyển dụng", default=2026)
    apply_email = models.EmailField(
        "Email nhận hồ sơ", default="b.ns@baohiembaolong.vn"
    )
    requirements = models.TextField("Điều kiện dự tuyển")
    description = models.TextField("Mô tả công việc")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-deadline", "id"]
        verbose_name = "Tin tuyển dụng"
        verbose_name_plural = "Tin tuyển dụng"

    def __str__(self):
        return f"{self.title} ({self.location})"

    def get_absolute_url(self):
        return reverse("recruitment:job_detail", kwargs={"pk": self.pk})


class JobApplication(models.Model):
    """Candidate application with CV validation (.rar/.zip/.doc/.docx/.pdf, < 1MB)."""

    job = models.ForeignKey(
        JobPosting, on_delete=models.CASCADE, related_name="applications"
    )
    full_name = models.CharField("Họ tên", max_length=150)
    phone = models.CharField("Điện thoại", max_length=20)
    email = models.EmailField("Email")
    message = models.TextField("Nội dung", blank=True)
    cv_file = models.FileField(
        "File đính kèm (rar, zip, doc, docx, pdf < 1MB)",
        upload_to="recruitment/cv/",
        validators=[validate_cv_file],
    )
    agreed_privacy = models.BooleanField(
        "Đồng ý Chính sách bảo vệ và xử lý dữ liệu cá nhân", default=False
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Hồ sơ ứng tuyển"
        verbose_name_plural = "Hồ sơ ứng tuyển"

    def __str__(self):
        return f"{self.full_name} — {self.job.title}"


class AgentRegistration(models.Model):
    """Prospective insurance agent registration with 2-tier Province/Ward."""

    GENDER_CHOICES = [
        ("Nam", "Nam"),
        ("Nữ", "Nữ"),
        ("Không xác định", "Không xác định"),
    ]

    full_name = models.CharField("Họ và tên", max_length=150)
    phone = models.CharField("Số điện thoại", max_length=20)
    email = models.EmailField("Email")
    province = models.ForeignKey(
        Province, on_delete=models.PROTECT, verbose_name="Tỉnh / Thành"
    )
    ward = models.ForeignKey(
        Ward,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Phường / Xã",
    )
    id_number = models.CharField("Số CMND/ CCCD", max_length=20)
    issue_date = models.DateField("Ngày cấp")
    issue_place = models.CharField("Nơi cấp", max_length=150)
    gender = models.CharField("Giới tính", max_length=20, choices=GENDER_CHOICES)
    purpose = models.TextField("Mục đích làm đại lý")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Đăng ký làm đại lý"
        verbose_name_plural = "Đăng ký làm đại lý"

    def __str__(self):
        return f"{self.full_name} ({self.province.name})"

