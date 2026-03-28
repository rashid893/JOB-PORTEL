from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Company, Industry
from .forms import CompanyForm
from jobs.models import Job


def company_list(request):
    companies = Company.objects.filter(is_active=True).select_related('industry')
    industry_filter = request.GET.get('industry')
    size_filter = request.GET.get('size')
    q = request.GET.get('q', '')

    if q:
        companies = companies.filter(name__icontains=q)
    if industry_filter:
        companies = companies.filter(industry__slug=industry_filter)
    if size_filter:
        companies = companies.filter(company_size=size_filter)

    paginator = Paginator(companies, 12)
    page = paginator.get_page(request.GET.get('page'))
    industries = Industry.objects.all()

    return render(request, 'companies/company_list.html', {
        'companies': page,
        'industries': industries,
        'q': q,
        'industry_filter': industry_filter,
    })


def company_detail(request, slug):
    company = get_object_or_404(Company, slug=slug, is_active=True)
    active_jobs = Job.objects.filter(company=company, status='published').select_related('category', 'location')[:10]
    return render(request, 'companies/company_detail.html', {
        'company': company,
        'active_jobs': active_jobs,
    })


@login_required
def create_company(request):
    if not request.user.is_employer:
        messages.error(request, "Only employers can create company profiles.")
        return redirect('core:home')
    if request.method == 'POST':
        form = CompanyForm(request.POST, request.FILES)
        if form.is_valid():
            company = form.save()
            profile = request.user.employer_profile
            profile.company = company
            profile.save()
            messages.success(request, "Company profile created!")
            return redirect('dashboard:employer_dashboard')
    else:
        form = CompanyForm()
    return render(request, 'companies/company_form.html', {'form': form, 'action': 'Create'})


@login_required
def edit_company(request, slug):
    company = get_object_or_404(Company, slug=slug)
    if request.user.employer_profile.company != company:
        messages.error(request, "You don't have permission to edit this company.")
        return redirect('companies:company_list')
    if request.method == 'POST':
        form = CompanyForm(request.POST, request.FILES, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, "Company updated!")
            return redirect('companies:company_detail', slug=company.slug)
    else:
        form = CompanyForm(instance=company)
    return render(request, 'companies/company_form.html', {'form': form, 'action': 'Edit', 'company': company})
