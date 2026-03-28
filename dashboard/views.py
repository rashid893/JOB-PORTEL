from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from applications.models import JobApplication, SavedJob
from jobs.models import Job


@login_required
def index(request):
    if request.user.is_employer:
        return redirect('dashboard:employer_dashboard')
    elif request.user.is_candidate:
        return redirect('dashboard:candidate_dashboard')
    return redirect('core:home')


@login_required
def candidate_dashboard(request):
    if not request.user.is_candidate:
        messages.error(request, "Access denied.")
        return redirect('core:home')
    user = request.user
    applications = JobApplication.objects.filter(candidate=user).select_related('job__company').order_by('-applied_at')[:5]
    saves = SavedJob.objects.filter(candidate=user).select_related('job__company')[:5]
    total_applied = JobApplication.objects.filter(candidate=user).count()
    total_saved = SavedJob.objects.filter(candidate=user).count()
    shortlisted = JobApplication.objects.filter(candidate=user, status='shortlisted').count()
    try:
        profile = user.candidate_profile
        completion = profile.get_completion_percentage()
    except Exception:
        profile = None
        completion = 0
    recent_jobs = Job.objects.filter(status='published').order_by('-created_at')[:4]
    return render(request, 'dashboard/candidate_dashboard.html', {
        'applications': applications,
        'saves': saves,
        'total_applied': total_applied,
        'total_saved': total_saved,
        'shortlisted': shortlisted,
        'profile': profile,
        'completion': completion,
        'recent_jobs': recent_jobs,
    })


@login_required
def employer_dashboard(request):
    if not request.user.is_employer:
        messages.error(request, "Access denied.")
        return redirect('core:home')
    user = request.user
    jobs = Job.objects.filter(employer=user).order_by('-created_at')
    total_jobs = jobs.count()
    active_jobs = jobs.filter(status='published').count()
    closed_jobs = jobs.filter(status='closed').count()
    draft_jobs = jobs.filter(status='draft').count()
    job_ids = list(jobs.values_list('id', flat=True))
    recent_applications = JobApplication.objects.filter(job_id__in=job_ids).select_related('candidate', 'job').order_by('-applied_at')[:8]
    total_applicants = JobApplication.objects.filter(job_id__in=job_ids).count()
    shortlisted_count = JobApplication.objects.filter(job_id__in=job_ids, status='shortlisted').count()
    try:
        company = user.employer_profile.company
    except Exception:
        company = None
    return render(request, 'dashboard/employer_dashboard.html', {
        'jobs': jobs[:10],
        'total_jobs': total_jobs,
        'active_jobs': active_jobs,
        'closed_jobs': closed_jobs,
        'draft_jobs': draft_jobs,
        'recent_applications': recent_applications,
        'total_applicants': total_applicants,
        'shortlisted_count': shortlisted_count,
        'company': company,
    })
