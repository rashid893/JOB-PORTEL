from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Job, JobCategory, JobLocation
from .forms import JobPostForm, JobSearchForm
from applications.models import SavedJob, JobApplication


def job_list(request):
    jobs = Job.objects.filter(status='published').select_related('company', 'category', 'location')
    form = JobSearchForm(request.GET)

    if form.is_valid():
        q = form.cleaned_data.get('q')
        location = form.cleaned_data.get('location')
        category = form.cleaned_data.get('category')
        job_type = form.cleaned_data.get('job_type')
        work_mode = form.cleaned_data.get('work_mode')
        experience = form.cleaned_data.get('experience')
        salary_min = form.cleaned_data.get('salary_min')
        salary_max = form.cleaned_data.get('salary_max')
        sort = form.cleaned_data.get('sort', 'newest')

        if q:
            jobs = jobs.filter(
                Q(title__icontains=q) |
                Q(company__name__icontains=q) |
                Q(description__icontains=q)
            )
        if location:
            jobs = jobs.filter(
                Q(location__city__icontains=location) |
                Q(location_text__icontains=location)
            )
        if category:
            jobs = jobs.filter(category=category)
        if job_type:
            jobs = jobs.filter(job_type=job_type)
        if work_mode:
            jobs = jobs.filter(work_mode=work_mode)
        if experience:
            jobs = jobs.filter(experience_level=experience)
        if salary_min:
            jobs = jobs.filter(salary_min__gte=salary_min)
        if salary_max:
            jobs = jobs.filter(salary_max__lte=salary_max)

        if sort == 'oldest':
            jobs = jobs.order_by('created_at')
        elif sort == 'salary_high':
            jobs = jobs.order_by('-salary_max')
        elif sort == 'salary_low':
            jobs = jobs.order_by('salary_min')
        else:
            jobs = jobs.order_by('-created_at')

    # Featured first
    featured = jobs.filter(is_featured=True)[:3]
    paginator = Paginator(jobs, 10)
    page = paginator.get_page(request.GET.get('page'))
    categories = JobCategory.objects.filter(is_active=True)

    saved_job_ids = []
    if request.user.is_authenticated and request.user.is_candidate:
        saved_job_ids = list(SavedJob.objects.filter(candidate=request.user).values_list('job_id', flat=True))

    return render(request, 'jobs/job_list.html', {
        'jobs': page,
        'form': form,
        'categories': categories,
        'featured': featured,
        'saved_job_ids': saved_job_ids,
        'total_jobs': jobs.count(),
    })


def job_detail(request, slug):
    job = get_object_or_404(Job, slug=slug, status='published')
    job.views_count += 1
    job.save(update_fields=['views_count'])

    related_jobs = Job.objects.filter(
        status='published', category=job.category
    ).exclude(pk=job.pk)[:4]

    is_saved = False
    has_applied = False
    if request.user.is_authenticated and request.user.is_candidate:
        is_saved = SavedJob.objects.filter(candidate=request.user, job=job).exists()
        has_applied = JobApplication.objects.filter(candidate=request.user, job=job).exists()

    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'related_jobs': related_jobs,
        'is_saved': is_saved,
        'has_applied': has_applied,
    })


@login_required
def post_job(request):
    if not request.user.is_employer:
        messages.error(request, "Only employers can post jobs.")
        return redirect('jobs:job_list')

    employer_profile = getattr(request.user, 'employer_profile', None)
    if not employer_profile or not employer_profile.company:
        messages.warning(request, "Please create a company profile first.")
        return redirect('companies:create_company')

    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.company = employer_profile.company
            job.save()
            form.save_m2m()
            messages.success(request, "Job posted successfully!")
            return redirect('dashboard:employer_dashboard')
    else:
        form = JobPostForm()
    return render(request, 'jobs/job_form.html', {'form': form, 'action': 'Post'})


@login_required
def edit_job(request, slug):
    job = get_object_or_404(Job, slug=slug, employer=request.user)
    if request.method == 'POST':
        form = JobPostForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, "Job updated!")
            return redirect('dashboard:employer_dashboard')
    else:
        form = JobPostForm(instance=job)
    return render(request, 'jobs/job_form.html', {'form': form, 'action': 'Edit', 'job': job})


@login_required
def close_job(request, slug):
    job = get_object_or_404(Job, slug=slug, employer=request.user)
    job.status = 'closed'
    job.save()
    messages.success(request, "Job closed.")
    return redirect('dashboard:employer_dashboard')


@login_required
def delete_job(request, slug):
    job = get_object_or_404(Job, slug=slug, employer=request.user)
    job.delete()
    messages.success(request, "Job deleted.")
    return redirect('dashboard:employer_dashboard')


def job_category(request, slug):
    category = get_object_or_404(JobCategory, slug=slug)
    jobs = Job.objects.filter(status='published', category=category).select_related('company', 'location')
    paginator = Paginator(jobs, 10)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'jobs/job_category.html', {
        'category': category, 'jobs': page
    })
