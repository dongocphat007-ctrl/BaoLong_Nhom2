"""Forms for online claim submission."""

from django import forms
from core.validators import validate_vietnam_phone
from claims.models import ClaimRequest


class ClaimRequestForm(forms.ModelForm):
    """Form for submitting a claim resolution request."""

    class Meta:
        model = ClaimRequest
        fields = [
            "full_name",
            "phone",
            "email",
            "policy_number",
            "title",
            "content",
            "attachment",
        ]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        validate_vietnam_phone(phone)
        return phone

