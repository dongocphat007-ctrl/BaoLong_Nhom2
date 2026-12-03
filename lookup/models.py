"""Models for policy certificate and payment lookup portals."""

from django.db import models


class PolicyCertificate(models.Model):
    """Insurance certificate record searchable by vehicle or person attributes."""

    CERT_TYPES = [
        ("vehicle", "Xe cơ giới"),
        ("person", "Con người"),
    ]

    cert_number = models.CharField("Số GCNBH", max_length=60, unique=True)
    cert_type = models.CharField(
        "Loại bảo hiểm", max_length=20, choices=CERT_TYPES, default="vehicle"
    )
    holder_name = models.CharField("Tên chủ xe / NĐBH", max_length=150)
    license_plate = models.CharField("Biển kiểm soát", max_length=30, blank=True)
    chassis_number = models.CharField("Số khung", max_length=60, blank=True)
    engine_number = models.CharField("Số máy", max_length=60, blank=True)
    id_type = models.CharField("Loại định danh", max_length=40, default="CCCD/CMND", blank=True)
    id_number = models.CharField("Số định danh", max_length=40, blank=True)
    product_name = models.CharField("Sản phẩm", max_length=150)
    valid_from = models.DateField("Hiệu lực từ")
    valid_to = models.DateField("Hiệu lực đến")
    status = models.CharField("Trạng thái", max_length=50, default="Đang hiệu lực")

    class Meta:
        ordering = ["-valid_from", "cert_number"]
        verbose_name = "Giấy chứng nhận bảo hiểm"
        verbose_name_plural = "Giấy chứng nhận bảo hiểm"

    def __str__(self):
        return f"{self.cert_number} — {self.holder_name}"


class PaymentRecord(models.Model):
    """Contract premium payment record searchable via contract & lookup code."""

    contract_number = models.CharField("Số hợp đồng", max_length=60)
    lookup_code = models.CharField("Mã số tra cứu", max_length=60)
    holder_name = models.CharField("Tên khách hàng", max_length=150)
    amount = models.PositiveIntegerField("Số tiền thanh toán (VNĐ)")
    paid_at = models.DateTimeField("Thời gian thanh toán")
    status = models.CharField("Trạng thái", max_length=50, default="Đã thanh toán")

    class Meta:
        ordering = ["-paid_at"]
        verbose_name = "Lịch sử thanh toán hợp đồng"
        verbose_name_plural = "Lịch sử thanh toán hợp đồng"

    def __str__(self):
        return f"{self.contract_number} ({self.lookup_code})"

