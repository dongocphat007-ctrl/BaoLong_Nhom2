"""Models for About Us, Policies, News & Events, and Contact."""

from django.db import models
from django.urls import reverse
from core.validators import validate_attachment_file


class CompanyMilestone(models.Model):
    """Historical milestone item shown on the About Us timeline."""

    year = models.PositiveIntegerField("Năm")
    title = models.CharField("Mốc sự kiện", max_length=200)
    description = models.TextField("Mô tả")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-year", "order"]
        verbose_name = "Mốc lịch sử"
        verbose_name_plural = "Mốc lịch sử"

    def __str__(self):
        return f"{self.year} — {self.title}"


class LeadershipMember(models.Model):
    """Board, Supervisory Board, and Executive Management member."""

    GROUP_CHOICES = [
        ("hdqt", "Hội đồng quản trị"),
        ("bks", "Ban kiểm soát"),
        ("btgd", "Ban Tổng Giám đốc"),
    ]

    group = models.CharField("Khối lãnh đạo", max_length=10, choices=GROUP_CHOICES)
    full_name = models.CharField("Họ và tên", max_length=150)
    position = models.CharField("Chức vụ hiện nay", max_length=150)
    qualification = models.CharField("Trình độ chuyên môn", max_length=200)
    experience = models.TextField("Kinh nghiệm làm việc")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["group", "order", "id"]
        verbose_name = "Cơ cấu tổ chức"
        verbose_name_plural = "Cơ cấu tổ chức"

    def __str__(self):
        return f"{self.full_name} ({self.get_group_display()})"


class PolicyDocument(models.Model):
    """Corporate compliance and personal data protection policies."""

    title = models.CharField("Tiêu đề chính sách", max_length=200)
    summary = models.TextField("Tóm tắt")
    content = models.TextField("Nội dung chính")
    pdf_file = models.FileField(
        "Tệp PDF song ngữ",
        upload_to="cms/policies/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Chính sách"
        verbose_name_plural = "Chính sách"

    def __str__(self):
        return self.title


class NewsCategory(models.Model):
    """News category (Tin nổi bật, Tin hoạt động, Tin công ty, Tin tức cổ đông)."""

    name = models.CharField("Tên chuyên mục", max_length=120)
    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Chuyên mục tin tức"
        verbose_name_plural = "Chuyên mục tin tức"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("cms:news_category", kwargs={"category_slug": self.slug})


class Article(models.Model):
    """News & Events article."""

    category = models.ForeignKey(
        NewsCategory, on_delete=models.CASCADE, related_name="articles"
    )
    title = models.CharField("Tiêu đề", max_length=255)
    slug = models.SlugField(unique=True)
    summary = models.TextField("Tóm tắt")
    content = models.TextField("Nội dung")
    external_cta_url = models.URLField("Liên kết CTA ngoài (nếu có)", blank=True)
    published_at = models.DateField("Ngày đăng")
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-published_at", "-id"]
        verbose_name = "Bài viết Tin tức - Sự kiện"
        verbose_name_plural = "Bài viết Tin tức - Sự kiện"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("cms:news_detail", kwargs={"slug": self.slug})


class ContactDocument(models.Model):
    """Customer care workflow PDFs displayed on /lien-he/."""

    title = models.CharField("Tên quy trình", max_length=200)
    description = models.TextField("Mô tả", blank=True)
    pdf_file = models.FileField(
        "Tệp PDF",
        upload_to="cms/contact/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Tài liệu quy trình tiếp nhận"
        verbose_name_plural = "Tài liệu quy trình tiếp nhận"

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Message submitted via /lien-he/."""

    full_name = models.CharField("Họ và tên", max_length=150)
    phone = models.CharField("Số điện thoại", max_length=20)
    email = models.EmailField("Email")
    content = models.TextField("Nội dung")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tin nhắn Liên hệ"
        verbose_name_plural = "Tin nhắn Liên hệ"

    def __str__(self):
        return f"{self.full_name} ({self.email})"

