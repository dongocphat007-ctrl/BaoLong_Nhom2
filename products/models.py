"""Models for personal, corporate, online, and disclosed insurance products."""

from django.db import models
from django.urls import reverse
from core.validators import validate_attachment_file


class ProductCategory(models.Model):
    """Category grouping products into Personal or Corporate lines."""

    GROUP_CHOICES = [
        ("ca-nhan", "Sản phẩm cá nhân"),
        ("doanh-nghiep", "Sản phẩm doanh nghiệp"),
    ]

    group_type = models.CharField(max_length=20, choices=GROUP_CHOICES)
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon_label = models.CharField(max_length=50, default="shield")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["group_type", "order", "id"]
        verbose_name = "Danh mục sản phẩm"
        verbose_name_plural = "Danh mục sản phẩm"

    def __str__(self):
        return f"[{self.get_group_type_display()}] {self.name}"


class Product(models.Model):
    """Insurance product detail page entity."""

    category = models.ForeignKey(
        ProductCategory, on_delete=models.CASCADE, related_name="products"
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.TextField()
    insured_object = models.TextField(blank=True)
    coverage_scope = models.TextField(blank=True)
    exclusions = models.TextField(blank=True)
    claim_guide = models.TextField(blank=True)
    reference_fee_note = models.TextField(blank=True)
    rules_file = models.FileField(
        upload_to="products/rules/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    brochure_file = models.FileField(
        upload_to="products/brochures/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    is_featured = models.BooleanField(default=False)
    is_online_bta = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Sản phẩm bảo hiểm"
        verbose_name_plural = "Sản phẩm bảo hiểm"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        if self.is_online_bta:
            return reverse("orders:register")
        return reverse("products:detail", kwargs={"slug": self.slug})


class ProductBenefitTab(models.Model):
    """Benefit / program tab on a product detail page."""

    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="benefit_tabs"
    )
    title = models.CharField(max_length=150)
    content = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Tab quyền lợi sản phẩm"
        verbose_name_plural = "Tab quyền lợi sản phẩm"

    def __str__(self):
        return f"{self.product.name} — {self.title}"


class ProductFAQ(models.Model):
    """Accordion FAQ entry on a product detail page."""

    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="faqs"
    )
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Câu hỏi thường gặp (SP)"
        verbose_name_plural = "Câu hỏi thường gặp (SP)"

    def __str__(self):
        return self.question


class ProductDisclosure(models.Model):
    """Online insurance channel notices and new product disclosures."""

    DISCLOSURE_TYPES = [
        ("online", "Sản phẩm trên môi trường mạng"),
        ("new-product", "Công bố sản phẩm mới"),
    ]

    disclosure_type = models.CharField(max_length=20, choices=DISCLOSURE_TYPES)
    title = models.CharField(max_length=255)
    summary = models.TextField()
    content = models.TextField(blank=True)
    document_file = models.FileField(
        upload_to="products/disclosures/",
        blank=True,
        null=True,
        validators=[validate_attachment_file],
    )
    published_date = models.DateField()

    class Meta:
        ordering = ["-published_date", "id"]
        verbose_name = "Công bố sản phẩm & Kênh mạng"
        verbose_name_plural = "Công bố sản phẩm & Kênh mạng"

    def __str__(self):
        return self.title

