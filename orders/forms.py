"""Forms for Bao Tam An online registration."""

import re
from django import forms
from core.validators import validate_vietnam_phone
from orders.models import InsuranceOrder


class BaoTamAnOrderForm(forms.ModelForm):
    """Step-1 registration form for Bao Tam An online insurance."""

    insured_dob = forms.DateField(
        label="Ngày sinh (DD/MM/YYYY)",
        input_formats=["%d/%m/%Y", "%Y-%m-%d"],
        widget=forms.TextInput(attrs={"placeholder": "DD/MM/YYYY"}),
    )

    class Meta:
        model = InsuranceOrder
        fields = [
            "buyer_name",
            "buyer_email",
            "buyer_phone",
            "plan",
            "billing_cycle",
            "insured_name",
            "insured_dob",
            "insured_gender",
            "relationship",
            "insured_id_number",
            "agreed_terms",
        ]

    def clean_buyer_phone(self):
        phone = self.cleaned_data["buyer_phone"]
        validate_vietnam_phone(phone)
        return phone

    def clean_insured_id_number(self):
        id_num = (self.cleaned_data.get("insured_id_number") or "").strip()
        if not re.match(r"^[0-9]{9,12}$", id_num):
            raise forms.ValidationError("Số CMND/CCCD phải gồm 9 đến 12 chữ số.")
        return id_num

    def clean_agreed_terms(self):
        agreed = self.cleaned_data.get("agreed_terms")
        if not agreed:
            raise forms.ValidationError(
                "Vui lòng đồng ý với quy tắc và điều khoản bảo hiểm Bảo Tâm An."
            )
        return agreed

