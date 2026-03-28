from django import template
from django.utils.timesince import timesince as dj_timesince
from django.utils import timezone

register = template.Library()


@register.filter
def timesince_short(value):
    """Return short timesince string, e.g. '2d ago'."""
    if not value:
        return ''
    now = timezone.now()
    diff = now - value
    days = diff.days
    if days == 0:
        hours = diff.seconds // 3600
        if hours == 0:
            return 'Just now'
        return f'{hours}h ago'
    if days < 7:
        return f'{days}d ago'
    if days < 30:
        return f'{days // 7}w ago'
    if days < 365:
        return f'{days // 30}mo ago'
    return f'{days // 365}y ago'


@register.filter
def get_status_class(status):
    mapping = {
        'applied': 'primary',
        'under_review': 'warning',
        'shortlisted': 'info',
        'interview': 'success',
        'rejected': 'danger',
        'hired': 'success',
    }
    return mapping.get(status, 'secondary')


@register.simple_tag
def active_url(request, url_name):
    """Return 'active' css class if current path matches url_name."""
    from django.urls import reverse, NoReverseMatch
    try:
        path = reverse(url_name)
        if request.path.startswith(path):
            return 'active'
    except NoReverseMatch:
        pass
    return ''


@register.filter
def salary_format(value):
    """Format salary number with commas."""
    if value is None:
        return ''
    try:
        return f'{int(value):,}'
    except (ValueError, TypeError):
        return value


@register.inclusion_tag('partials/job_card.html', takes_context=True)
def job_card(context, job):
    return {
        'job': job,
        'user': context.get('user'),
        'saved_job_ids': context.get('saved_job_ids', []),
        'request': context.get('request'),
    }
