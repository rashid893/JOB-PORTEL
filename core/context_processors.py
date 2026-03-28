from jobs.models import JobCategory
from .models import NewsletterSubscriber


def site_context(request):
    return {
        'site_name': 'JobPortal',
        'job_categories': JobCategory.objects.filter(is_active=True)[:10],
    }
