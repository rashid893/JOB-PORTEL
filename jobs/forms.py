from django import forms
from .models import Job, JobCategory, JobLocation
from accounts.models import Skill


class JobPostForm(forms.ModelForm):
    skills_required = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Job
        fields = [
            'title', 'category', 'industry', 'job_type', 'work_mode',
            'experience_level', 'education_required', 'skills_required',
            'location', 'location_text', 'salary_min', 'salary_max',
            'currency', 'salary_negotiable', 'description', 'responsibilities',
            'requirements', 'benefits', 'vacancy_count', 'application_deadline',
            'status', 'is_featured', 'is_urgent', 'meta_title', 'meta_description'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'responsibilities': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 5}),
            'benefits': forms.Textarea(attrs={'rows': 4}),
            'application_deadline': forms.DateInput(attrs={'type': 'date'}),
        }


class JobSearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Job title, keyword, or company'}))
    location = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Location'}))
    category = forms.ModelChoiceField(queryset=JobCategory.objects.filter(is_active=True), required=False, empty_label='All Categories')
    job_type = forms.ChoiceField(choices=[('', 'All Types')] + Job.JOB_TYPE_CHOICES, required=False)
    work_mode = forms.ChoiceField(choices=[('', 'Any Mode')] + Job.WORK_MODE_CHOICES, required=False)
    experience = forms.ChoiceField(choices=[('', 'Any Level')] + Job.EXPERIENCE_CHOICES, required=False)
    salary_min = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={'placeholder': 'Min Salary'}))
    salary_max = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={'placeholder': 'Max Salary'}))
    sort = forms.ChoiceField(choices=[('newest', 'Newest'), ('oldest', 'Oldest'), ('salary_high', 'Salary High-Low'), ('salary_low', 'Salary Low-High')], required=False)
