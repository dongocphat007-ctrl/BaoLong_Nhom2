"""Views for job listings, CV application, and agent registration."""

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from cms.models import Article
from core.i18n import get_lang, localize_form, pick, translate_text
from network.models import Province
from recruitment.forms import AgentRegistrationForm, JobApplicationForm
from recruitment.models import JobPosting


def job_list(request):
    """Display open job postings with location/year filters, inline CV form, and HR news."""
    lang = get_lang(request)
    jobs = JobPosting.objects.filter(is_active=True)
    location = request.GET.get("location", "").strip()
    year = request.GET.get("year", "").strip()

    all_locations = sorted(
        set(JobPosting.objects.filter(is_active=True).values_list("location", flat=True))
    )
    all_years = sorted(
        set(JobPosting.objects.filter(is_active=True).values_list("year", flat=True)),
        reverse=True,
    )

    if location:
        jobs = jobs.filter(location=location)
    if year.isdigit():
        jobs = jobs.filter(year=int(year))

    apply_form = localize_form(JobApplicationForm(), lang)
    hr_news = Article.objects.select_related("category").all()[:6]

    return render(
        request,
        "recruitment/job_list.html",
        {
            "jobs": jobs,
            "locations": all_locations,
            "years": all_years,
            "selected_location": location,
            "selected_year": year,
            "apply_form": apply_form,
            "hr_news": hr_news,
        },
    )


def job_detail(request, pk):
    """Display job requirements/description and handle CV submission."""
    lang = get_lang(request)
    job = get_object_or_404(JobPosting, pk=pk, is_active=True)
    if request.method == "POST":
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            messages.success(
                request,
                pick(
                    lang,
                    f"Đã nộp hồ sơ ứng tuyển vị trí '{job.title}' thành công!",
                    f"Application submitted successfully for '{translate_text(job.title, lang)}'!",
                ),
            )
            if request.POST.get("from_list") == "1":
                return redirect("recruitment:job_list")
            return redirect("recruitment:job_detail", pk=job.pk)
        localize_form(form, lang)
    else:
        form = localize_form(JobApplicationForm(), lang)

    return render(request, "recruitment/job_detail.html", {"job": job, "form": form})


def agent_page(request):
    """Display agent benefits, FAQ, and 2-tier Province/Ward registration form."""
    lang = get_lang(request)
    if request.method == "POST":
        form = AgentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                pick(
                    lang,
                    "Đã gửi thông tin đăng ký làm đại lý Bảo Long thành công!",
                    "Your Bao Long insurance agent registration has been submitted successfully!",
                ),
            )
            return redirect("recruitment:agent_page")
        localize_form(form, lang)
    else:
        form = localize_form(AgentRegistrationForm(), lang)

    return render(
        request,
        "recruitment/agent_page.html",
        {"form": form, "provinces": Province.objects.all()},
    )

