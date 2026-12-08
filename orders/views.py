"""Views for Bao Tam An online purchase portal, fee calculation, and customer auth."""

import json
from datetime import timedelta
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from core.i18n import get_lang, localize_form, pick
from lookup.models import PaymentRecord, PolicyCertificate
from orders.forms import BaoTamAnOrderForm
from orders.models import InsuranceOrder, InsurancePlan


def portal_home(request):
    """Render Bao Tam An landing portal and customer's recent orders if signed in."""
    plans = InsurancePlan.objects.all()
    user_orders = (
        InsuranceOrder.objects.filter(user=request.user)
        if request.user.is_authenticated
        else InsuranceOrder.objects.none()
    )
    return render(
        request,
        "orders/portal_home.html",
        {"plans": plans, "user_orders": user_orders},
    )


def register_order(request):
    """Display and process the Bao Tam An registration & auto-calculation form."""
    lang = get_lang(request)
    plans = InsurancePlan.objects.all()
    plan_pricing = {
        str(p.pk): {"month": p.monthly_fee, "year": p.yearly_fee} for p in plans
    }

    if request.method == "POST":
        form = BaoTamAnOrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.calculated_fee = order.plan.fee_for_cycle(order.billing_cycle)
            order.save()
            messages.success(
                request,
                pick(
                    lang,
                    f"Đã khởi tạo đơn đăng ký {order.order_code}. Vui lòng xác nhận thanh toán.",
                    f"Application {order.order_code} created. Please proceed to confirm payment.",
                ),
            )
            return redirect("orders:order_detail", order_code=order.order_code)
        localize_form(form, lang)
    else:
        initial_plan = plans.first()
        form = localize_form(
            BaoTamAnOrderForm(
                initial={"plan": initial_plan.pk if initial_plan else None, "billing_cycle": "year"}
            ),
            lang,
        )

    return render(
        request,
        "orders/register.html",
        {
            "form": form,
            "plans": plans,
            "plan_pricing_json": json.dumps(plan_pricing),
        },
    )


def order_detail(request, order_code):
    """Display step-2/3 confirmation & mock payment status for an order."""
    order = get_object_or_404(InsuranceOrder, order_code=order_code)
    return render(request, "orders/order_detail.html", {"order": order})


@require_POST
def confirm_payment(request, order_code):
    """Simulate completing online payment and issue lookup certificate & payment records."""
    order = get_object_or_404(InsuranceOrder, order_code=order_code)
    if order.payment_status != "paid":
        order.payment_status = "paid"
        order.save(update_fields=["payment_status"])

        today = timezone.localdate()
        days = 365 if order.billing_cycle == "year" else 30
        PolicyCertificate.objects.get_or_create(
            cert_number=order.order_code,
            defaults={
                "cert_type": "person",
                "holder_name": order.insured_name,
                "id_type": "CCCD/CMND",
                "id_number": order.insured_id_number,
                "product_name": f"Bảo Tâm An — {order.plan.name}",
                "valid_from": today,
                "valid_to": today + timedelta(days=days),
                "status": "Đang hiệu lực",
            },
        )
        PaymentRecord.objects.get_or_create(
            contract_number=order.order_code,
            lookup_code=order.insured_id_number,
            defaults={
                "holder_name": order.buyer_name,
                "amount": order.calculated_fee,
                "paid_at": timezone.now(),
                "status": "Đã thanh toán",
            },
        )
        messages.success(
            request,
            pick(
                get_lang(request),
                f"Thanh toán thành công! Mã GCNBH / Hợp đồng của bạn là {order.order_code}.",
                f"Payment confirmed! Your Policy / e-Certificate code is {order.order_code}.",
            ),
        )
    return redirect("orders:order_detail", order_code=order.order_code)


def customer_login(request):
    """Sign in to view personal Bao Tam An orders."""
    lang = get_lang(request)
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(
                request,
                pick(lang, "Đăng nhập thành công.", "Signed in successfully."),
            )
            return redirect("orders:portal_home")
        localize_form(form, lang)
    else:
        form = localize_form(AuthenticationForm(request), lang)
    return render(request, "orders/login.html", {"form": form})


@require_POST
def customer_logout(request):
    """Sign out customer session."""
    logout(request)
    return redirect("orders:portal_home")

