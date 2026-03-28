from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count
from jobs.models import Job, JobCategory
from companies.models import Company
from .models import Testimonial, FAQ, BlogPost
from .forms import ContactForm, NewsletterForm


def home(request):
    featured_jobs = Job.objects.filter(status='published', is_featured=True).select_related('company', 'location')[:6]
    latest_jobs = Job.objects.filter(status='published').select_related('company', 'location').order_by('-created_at')[:8]
    categories = JobCategory.objects.filter(is_active=True).annotate(job_count=Count('jobs'))[:8]
    featured_companies = Company.objects.filter(is_active=True, is_featured=True)[:6]
    testimonials = Testimonial.objects.filter(is_active=True)[:4]
    total_jobs = Job.objects.filter(status='published').count()
    total_companies = Company.objects.filter(is_active=True).count()

    newsletter_form = NewsletterForm()
    if request.method == 'POST' and 'newsletter' in request.POST:
        newsletter_form = NewsletterForm(request.POST)
        if newsletter_form.is_valid():
            newsletter_form.save()
            messages.success(request, "You're subscribed to our newsletter!")
            return redirect('core:home')

    return render(request, 'core/home.html', {
        'featured_jobs': featured_jobs,
        'latest_jobs': latest_jobs,
        'categories': categories,
        'featured_companies': featured_companies,
        'testimonials': testimonials,
        'total_jobs': total_jobs,
        'total_companies': total_companies,
        'newsletter_form': newsletter_form,
    })


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent! We'll get back to you soon.")
            return redirect('core:contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})


def faq(request):
    faqs = FAQ.objects.filter(is_active=True)
    return render(request, 'core/faq.html', {'faqs': faqs})


def terms(request):
    return render(request, 'core/terms.html')


def privacy(request):
    return render(request, 'core/privacy.html')


def error_404(request, exception):
    return render(request, 'errors/404.html', status=404)


def error_500(request):
    return render(request, 'errors/500.html', status=500)
