"""Forms for /lien-he/."""

from django import forms
from cms.models import ContactMessage
from core.validators import validate_vietnam_phone


class ContactForm(forms.ModelForm):
    """Public contact message form with Vietnamese phone validation."""

    class Meta:
        model = ContactMessage
        fields = ["full_name", "phone", "email", "content"]
        widgets = {"content": forms.Textarea(attrs={"rows": 4})}

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        validate_vietnam_phone(phone)
        return phone

