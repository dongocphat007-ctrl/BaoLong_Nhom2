"""Forms for job CV applications and agent registration."""

import re
from django import forms
from core.validators import validate_vietnam_phone
from recruitment.models import AgentRegistration, JobApplication


class JobApplicationForm(forms.ModelForm):
    """Candidate application form requiring privacy consent and valid CV file."""

    class Meta:
        model = JobApplication
        fields = ["full_name", "phone", "email", "message", "cv_file", "agreed_privacy"]
        widgets = {"message": forms.Textarea(attrs={"rows": 3})}

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        validate_vietnam_phone(phone)
        return phone

    def clean_agreed_privacy(self):
        agreed = self.cleaned_data.get("agreed_privacy")
        if not agreed:
            raise forms.ValidationError(
                "Bạn phải đồng ý với Chính sách bảo vệ và xử lý dữ liệu cá nhân."
            )
        return agreed


class AgentRegistrationForm(forms.ModelForm):
    """Insurance agent registration form with 2-tier Province/Ward validation."""

    issue_date = forms.DateField(
        label="Ngày cấp",
        input_formats=["%d/%m/%Y", "%Y-%m-%d"],
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = AgentRegistration
        fields = [
            "full_name",
            "phone",
            "email",
            "province",
            "ward",
            "id_number",
            "issue_date",
            "issue_place",
            "gender",
            "purpose",
        ]
        widgets = {
            "gender": forms.RadioSelect,
            "purpose": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["province"].widget.attrs.update(
            {
                "data-wards-api": "/tuyen-dung/api/wards/",
                "data-ward-target": "id_ward",
            }
        )

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        validate_vietnam_phone(phone)
        return phone

    def clean_id_number(self):
        id_num = (self.cleaned_data.get("id_number") or "").strip()
        if not re.match(r"^[0-9]{9,12}$", id_num):
            raise forms.ValidationError("Số CMND/CCCD phải gồm 9 đến 12 chữ số.")
        return id_num

    def clean(self):
        cleaned = super().clean()
        province = cleaned.get("province")
        ward = cleaned.get("ward")
        if ward and province and ward.province_id != province.id:
            self.add_error("ward", "Phường/Xã không thuộc Tỉnh/Thành đã chọn.")
        return cleaned
