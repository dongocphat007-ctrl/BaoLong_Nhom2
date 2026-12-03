"""Views for job listings, CV application, and agent registration."""

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from network.models import Province
from recruitment.forms import AgentRegistrationForm, JobApplicationForm
from recruitment.models import JobPosting


def job_list(request):
    """Display open job postings with location and year filters."""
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

    return render(
        request,
        "recruitment/job_list.html",
        {
            "jobs": jobs,
            "locations": all_locations,
            "years": all_years,
            "selected_location": location,
            "selected_year": year,
        },
    )


def job_detail(request, pk):
    """Display job requirements/description and handle CV submission."""
    job = get_object_or_404(JobPosting, pk=pk, is_active=True)
    if request.method == "POST":
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            messages.success(
                request,
                f"Đã nộp hồ sơ ứng tuyển vị trí '{job.title}' thành công!",
            )
            return redirect("recruitment:job_detail", pk=job.pk)
    else:
        form = JobApplicationForm()

    return render(request, "recruitment/job_detail.html", {"job": job, "form": form})


def agent_page(request):
    """Display agent benefits, FAQ, and 2-tier Province/Ward registration form."""
    if request.method == "POST":
        form = AgentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Đã gửi thông tin đăng ký làm đại lý Bảo Long thành công!",
            )
            return redirect("recruitment:agent_page")
    else:
        form = AgentRegistrationForm()

    return render(
        request,
        "recruitment/agent_page.html",
        {"form": form, "provinces": Province.objects.all()},
    )

