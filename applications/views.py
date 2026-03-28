from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import JobApplication, SavedJob
from .forms import JobApplicationForm, ApplicationStatusForm
from jobs.models import Job


@login_required
def apply_job(request, slug):
    job = get_object_or_404(Job, slug=slug, status='published')

    if not request.user.is_candidate:
        messages.error(request, "Only candidates can apply for jobs.")
        return redirect('jobs:job_detail', slug=slug)

    if job.is_expired:
        messages.error(request, "This job posting has expired.")
        return redirect('jobs:job_detail', slug=slug)

    if JobApplication.objects.filter(candidate=request.user, job=job).exists():
        messages.warning(request, "You have already applied for this job.")
        return redirect('jobs:job_detail', slug=slug)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.candidate = request.user
            application.job = job
            # Use existing resume if no new one uploaded
            if not application.resume:
                try:
                    application.resume = request.user.candidate_profile.resume
                except Exception:
                    pass
            application.save()

            # Update job application count
            job.applications_count += 1
            job.save(update_fields=['applications_count'])

            # Email notification to candidate
            try:
                send_mail(
                    f'Application Submitted – {job.title}',
                    f'Hi {request.user.first_name},\n\nYour application for {job.title} at {job.company.name} has been submitted.\n\nGood luck!',
                    settings.DEFAULT_FROM_EMAIL,
                    [request.user.email],
                    fail_silently=True,
                )
                # Email notification to employer
                send_mail(
                    f'New Application – {job.title}',
                    f'Hi,\n\nA new candidate {request.user.get_full_name()} has applied for {job.title}.\n\nLog in to review.',
                    settings.DEFAULT_FROM_EMAIL,
                    [job.employer.email],
                    fail_silently=True,
                )
            except Exception:
                pass

            messages.success(request, "Application submitted successfully!")
            return redirect('dashboard:candidate_dashboard')
    else:
        form = JobApplicationForm()

    return render(request, 'applications/apply.html', {'form': form, 'job': job})


@login_required
def toggle_save_job(request, slug):
    job = get_object_or_404(Job, slug=slug)
    if not request.user.is_candidate:
        messages.error(request, "Only candidates can save jobs.")
        return redirect('jobs:job_detail', slug=slug)

    saved, created = SavedJob.objects.get_or_create(candidate=request.user, job=job)
    if not created:
        saved.delete()
        messages.info(request, "Job removed from saved list.")
    else:
        messages.success(request, "Job saved to your list!")

    next_url = request.GET.get('next', 'jobs:job_detail')
    return redirect('jobs:job_detail', slug=slug)


@login_required
def saved_jobs(request):
    if not request.user.is_candidate:
        return redirect('dashboard:index')
    saves = SavedJob.objects.filter(candidate=request.user).select_related('job__company', 'job__location')
    return render(request, 'applications/saved_jobs.html', {'saves': saves})


@login_required
def my_applications(request):
    if not request.user.is_candidate:
        return redirect('dashboard:index')
    applications = JobApplication.objects.filter(candidate=request.user).select_related('job__company')
    return render(request, 'applications/my_applications.html', {'applications': applications})


@login_required
def job_applicants(request, slug):
    """Employer views applicants for a job"""
    job = get_object_or_404(Job, slug=slug, employer=request.user)
    applications = JobApplication.objects.filter(job=job).select_related('candidate', 'candidate__candidate_profile')
    status_filter = request.GET.get('status', '')
    if status_filter:
        applications = applications.filter(status=status_filter)
    return render(request, 'applications/job_applicants.html', {
        'job': job,
        'applications': applications,
        'status_filter': status_filter,
        'status_choices': JobApplication.STATUS_CHOICES,
    })


@login_required
def update_application_status(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, job__employer=request.user)
    if request.method == 'POST':
        form = ApplicationStatusForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            # Notify candidate
            try:
                send_mail(
                    f'Application Update – {application.job.title}',
                    f'Hi {application.candidate.first_name},\n\nYour application status for {application.job.title} has been updated to: {application.get_status_display()}.',
                    settings.DEFAULT_FROM_EMAIL,
                    [application.candidate.email],
                    fail_silently=True,
                )
            except Exception:
                pass
            messages.success(request, "Status updated!")
    return redirect('applications:job_applicants', slug=application.job.slug)
