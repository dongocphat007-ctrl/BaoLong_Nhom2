"""Forms for online claim submission with dynamic validation and anti-bot verification."""

from django import forms
from claims.models import ClaimRequest
from claims.verification import verify_external_token
from core.validators import normalize_vietnam_phone, validate_vietnam_phone


class ClaimRequestForm(forms.ModelForm):
    """Form for submitting a claim resolution request with attachment & anti-bot check."""

    verification_code = forms.CharField(
        label="Mã xác thực chống spam",
        required=False,
        max_length=20,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Nhập kết quả phép tính",
                "inputmode": "numeric",
                "autocomplete": "off",
            }
        ),
    )
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "tabindex": "-1",
                "autocomplete": "off",
                "aria-hidden": "true",
            }
        ),
    )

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
            "attachment": forms.ClearableFileInput(
                attrs={"accept": ".jpg,.jpeg,.png,.pdf,.doc,.docx"}
            ),
        }
        help_texts = {
            "attachment": "Hỗ trợ JPG, PNG, PDF, DOC/DOCX — tối đa 5MB.",
        }
        error_messages = {
            "full_name": {"required": "Vui lòng nhập Họ và tên."},
            "phone": {"required": "Vui lòng nhập Số điện thoại."},
            "email": {
                "required": "Vui lòng nhập Email.",
                "invalid": "Email không hợp lệ.",
            },
            "title": {"required": "Vui lòng nhập Tiêu đề."},
            "content": {"required": "Vui lòng nhập Nội dung."},
        }

    def __init__(
        self,
        *args,
        expected_answer=None,
        verify_provider="smart",
        external_token="",
        remote_ip=None,
        **kwargs,
    ):
        self.expected_answer = expected_answer
        self.verify_provider = verify_provider
        self.external_token = external_token
        self.remote_ip = remote_ip
        super().__init__(*args, **kwargs)

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        validate_vietnam_phone(phone)
        return normalize_vietnam_phone(phone)

    def clean_verification_code(self):
        code = (self.cleaned_data.get("verification_code") or "").strip()
        if self.verify_provider != "smart":
            return code
        if not code:
            raise forms.ValidationError("Vui lòng nhập mã xác thực.")
        if not self.expected_answer or code != str(self.expected_answer).strip():
            raise forms.ValidationError("Mã xác thực không đúng.")
        return code

    def clean(self):
        cleaned = super().clean()
        if (cleaned.get("website") or "").strip():
            raise forms.ValidationError("Yêu cầu không hợp lệ.")
        if self.verify_provider in {"turnstile", "recaptcha"}:
            if not verify_external_token(
                self.verify_provider, self.external_token, remote_ip=self.remote_ip
            ):
                self.add_error(
                    "verification_code",
                    "Xác thực bảo mật không hợp lệ hoặc đã hết hạn. Vui lòng thử lại.",
                )
        return cleaned
