from django import forms
from .models import Company


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = [
            'name', 'logo', 'cover_image', 'description', 'short_description',
            'website', 'email', 'phone', 'industry', 'company_size',
            'founded_year', 'headquarters', 'linkedin_url', 'twitter_url', 'facebook_url'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'short_description': forms.Textarea(attrs={'rows': 2}),
        }

    def clean_logo(self):
        logo = self.cleaned_data.get('logo')
        if logo:
            if logo.size > 2 * 1024 * 1024:
                raise forms.ValidationError("Logo must be under 2MB.")
        return logo
