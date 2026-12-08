"""Views for certificate lookup, payment lookup, and claim progress lookup."""

from django.shortcuts import render
from claims.models import ClaimRequest
from core.i18n import get_lang, pick
from core.validators import normalize_vietnam_phone
from lookup.models import PaymentRecord, PolicyCertificate


def certificate_lookup(request):
    """Look up insurance certificate for Vehicle or Person types."""
    cert_type = request.GET.get("cert_type", "vehicle")
    if cert_type not in {"vehicle", "person"}:
        cert_type = "vehicle"

    cert_number = request.GET.get("cert_number", "").strip()
    holder_name = request.GET.get("holder_name", "").strip()
    license_plate = request.GET.get("license_plate", "").strip()
    chassis_number = request.GET.get("chassis_number", "").strip()
    engine_number = request.GET.get("engine_number", "").strip()
    id_type = request.GET.get("id_type", "").strip()
    id_number = request.GET.get("id_number", "").strip()

    submitted = "submit" in request.GET or "cert_number" in request.GET
    lang = get_lang(request)
    error = ""
    result = None

    if submitted:
        if not cert_number:
            error = pick(lang, "Vui lòng nhập Số GCNBH bắt buộc (*).", "Please enter the required Certificate Number (*).")
        else:
            qs = PolicyCertificate.objects.filter(
                cert_number__iexact=cert_number, cert_type=cert_type
            )
            if holder_name:
                qs = qs.filter(holder_name__icontains=holder_name)
            if cert_type == "vehicle":
                if license_plate:
                    qs = qs.filter(license_plate__iexact=license_plate)
                if chassis_number:
                    qs = qs.filter(chassis_number__iexact=chassis_number)
                if engine_number:
                    qs = qs.filter(engine_number__iexact=engine_number)
            else:
                if id_type:
                    qs = qs.filter(id_type__iexact=id_type)
                if id_number:
                    qs = qs.filter(id_number__iexact=id_number)
            result = qs.first()
            if not result:
                error = pick(lang, "Không tìm thấy giấy chứng nhận bảo hiểm phù hợp.", "No matching insurance certificate was found.")

    return render(
        request,
        "lookup/certificate_lookup.html",
        {
            "cert_type": cert_type,
            "cert_number": cert_number,
            "holder_name": holder_name,
            "license_plate": license_plate,
            "chassis_number": chassis_number,
            "engine_number": engine_number,
            "id_type": id_type,
            "id_number": id_number,
            "submitted": submitted,
            "error": error,
            "result": result,
        },
    )


def payment_lookup(request):
    """Look up contract payment history by contract number and lookup code."""
    contract_number = request.GET.get("contract_number", "").strip()
    lookup_code = request.GET.get("lookup_code", "").strip()
    submitted = "contract_number" in request.GET or "lookup_code" in request.GET
    lang = get_lang(request)
    error = ""
    result = None

    if submitted:
        if not contract_number or not lookup_code:
            error = pick(lang, "Vui lòng nhập đầy đủ Số hợp đồng (*) và Mã số tra cứu (*).", "Please enter both Policy / Contract No. (*) and Lookup Code (*).")
        else:
            result = PaymentRecord.objects.filter(
                contract_number__iexact=contract_number,
                lookup_code__iexact=lookup_code,
            ).first()
            if not result:
                error = pick(lang, "Không tìm thấy thông tin thanh toán hợp đồng phù hợp.", "No matching policy payment record was found.")

    return render(
        request,
        "lookup/payment_lookup.html",
        {
            "contract_number": contract_number,
            "lookup_code": lookup_code,
            "submitted": submitted,
            "error": error,
            "result": result,
        },
    )


def _phone_variants(raw_phone):
    """Return equivalent domestic/international phone forms for reliable claim lookup."""
    norm = normalize_vietnam_phone(raw_phone)
    variants = {norm}
    if norm.startswith("+84"):
        variants.add("0" + norm[3:])
        variants.add(norm[1:])
    elif norm.startswith("84") and len(norm) >= 10:
        variants.add("0" + norm[2:])
        variants.add("+" + norm)
    elif norm.startswith("0"):
        variants.add("+84" + norm[1:])
        variants.add("84" + norm[1:])
    return {v for v in variants if v}


def claim_status_lookup(request):
    """Look up online claim progress by claim_code and phone number."""
    claim_code = request.GET.get("claim_code", "").strip()
    phone = request.GET.get("phone", "").strip()
    submitted = "claim_code" in request.GET or "phone" in request.GET
    lang = get_lang(request)
    error = ""
    result = None

    if submitted:
        if not claim_code or not phone:
            error = pick(lang, "Vui lòng nhập Mã hồ sơ bồi thường (*) và Số điện thoại (*).", "Please enter both Claim Reference Code (*) and Phone Number (*).")
        else:
            candidate = ClaimRequest.objects.filter(claim_code__iexact=claim_code).first()
            if candidate and (
                normalize_vietnam_phone(candidate.phone) in _phone_variants(phone)
            ):
                result = candidate
            if not result:
                error = pick(lang, "Không tìm thấy hồ sơ bồi thường phù hợp.", "No matching claim record was found.")

    return render(
        request,
        "lookup/claim_status_lookup.html",
        {
            "claim_code": claim_code,
            "phone": phone,
            "submitted": submitted,
            "error": error,
            "result": result,
        },
    )

