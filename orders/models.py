"""Models for Bao Tam An online plans and contract orders."""

import uuid
from django.conf import settings
from django.db import models
from django.utils import timezone


class InsurancePlan(models.Model):
    """Selectable Bao Tam An benefit package with monthly and yearly premiums."""

    code = models.CharField(max_length=40, unique=True)
    name = models.CharField(max_length=150)
    coverage_limit = models.PositiveIntegerField(help_text="Hạn mức bảo hiểm (VNĐ)")
    monthly_fee = models.PositiveIntegerField(help_text="Phí theo tháng (VNĐ)")
    yearly_fee = models.PositiveIntegerField(help_text="Phí theo năm (VNĐ)")
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Gói Bảo Tâm An"
        verbose_name_plural = "Gói Bảo Tâm An"

    def __str__(self):
        return f"{self.name} ({self.yearly_fee:,}đ/năm)"

    def fee_for_cycle(self, billing_cycle):
        """Return authoritative premium amount for the selected billing cycle."""
        return self.monthly_fee if billing_cycle == "month" else self.yearly_fee


class InsuranceOrder(models.Model):
    """Customer online policy registration order."""

    BILLING_CHOICES = [
        ("month", "Tháng"),
        ("year", "Năm"),
    ]
    GENDER_CHOICES = [
        ("Nam", "Nam"),
        ("Nữ", "Nữ"),
    ]
    RELATION_CHOICES = [
        ("Bản thân", "Bản thân"),
        ("Vợ", "Vợ"),
        ("Chồng", "Chồng"),
        ("Cha ruột", "Cha ruột"),
        ("Mẹ ruột", "Mẹ ruột"),
        ("Cha vợ/chồng", "Cha vợ/chồng"),
        ("Mẹ vợ/chồng", "Mẹ vợ/chồng"),
        ("Con", "Con"),
        ("Con nuôi", "Con nuôi"),
    ]
    PAYMENT_STATUS = [
        ("pending", "Chờ thanh toán"),
        ("paid", "Đã thanh toán"),
    ]

    order_code = models.CharField(max_length=32, unique=True, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="bta_orders",
    )
    buyer_name = models.CharField("Họ tên người mua", max_length=150)
    buyer_email = models.EmailField("Email")
    buyer_phone = models.CharField("Số điện thoại di động", max_length=20)
    plan = models.ForeignKey(
        InsurancePlan, on_delete=models.PROTECT, verbose_name="Quyền lợi bảo hiểm"
    )
    billing_cycle = models.CharField(
        "Chu kỳ thanh toán", max_length=10, choices=BILLING_CHOICES, default="year"
    )
    calculated_fee = models.PositiveIntegerField("Phí thanh toán mỗi kỳ (VNĐ)")
    insured_name = models.CharField("Họ tên người được bảo hiểm", max_length=150)
    insured_dob = models.DateField("Ngày sinh")
    insured_gender = models.CharField("Giới tính", max_length=10, choices=GENDER_CHOICES)
    relationship = models.CharField(
        "Mối quan hệ với người mua", max_length=30, choices=RELATION_CHOICES
    )
    insured_id_number = models.CharField("Số CMND/CCCD", max_length=20)
    agreed_terms = models.BooleanField("Đồng ý quy tắc bảo hiểm", default=False)
    payment_status = models.CharField(
        "Trạng thái thanh toán", max_length=20, choices=PAYMENT_STATUS, default="pending"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Đơn đăng ký Bảo Tâm An"
        verbose_name_plural = "Đơn đăng ký Bảo Tâm An"

    def save(self, *args, **kwargs):
        if not self.order_code:
            stamp = timezone.now().strftime("%Y%m%d")
            suffix = uuid.uuid4().hex[:4].upper()
            self.order_code = f"BTA-{stamp}-{suffix}"
        if self.plan_id:
            # Always compute fee on the server from the authoritative plan record.
            self.calculated_fee = self.plan.fee_for_cycle(self.billing_cycle)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order_code} — {self.buyer_name}"

