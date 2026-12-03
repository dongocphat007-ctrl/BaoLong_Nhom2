"""Models for provinces, wards, and Bao Long Insurance branch network."""

from django.db import models


class Province(models.Model):
    """Province or centrally-governed city."""

    name = models.CharField(max_length=120, unique=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Tỉnh / Thành phố"
        verbose_name_plural = "Tỉnh / Thành phố"

    def __str__(self):
        return self.name


class Ward(models.Model):
    """Ward or commune belonging to a Province."""

    province = models.ForeignKey(
        Province, on_delete=models.CASCADE, related_name="wards"
    )
    name = models.CharField(max_length=120)

    class Meta:
        ordering = ["name"]
        unique_together = [("province", "name")]
        verbose_name = "Phường / Xã"
        verbose_name_plural = "Phường / Xã"

    def __str__(self):
        return f"{self.name} ({self.province.name})"


class Branch(models.Model):
    """Headquarters, member company, or transaction office."""

    name = models.CharField("Tên đơn vị", max_length=200)
    province = models.ForeignKey(
        Province, on_delete=models.PROTECT, related_name="branches"
    )
    ward = models.ForeignKey(
        Ward, on_delete=models.SET_NULL, null=True, blank=True, related_name="branches"
    )
    address = models.CharField("Địa chỉ", max_length=255)
    phone = models.CharField("Điện thoại", max_length=50)
    hotline = models.CharField("Hotline", max_length=30, default="1900 545517")
    is_headquarters = models.BooleanField("Trụ sở chính", default=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, default=10.788912)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, default=106.696281)

    class Meta:
        ordering = ["-is_headquarters", "province__order", "name"]
        verbose_name = "Chi nhánh / Đơn vị mạng lưới"
        verbose_name_plural = "Chi nhánh / Đơn vị mạng lưới"

    def __str__(self):
        return self.name

