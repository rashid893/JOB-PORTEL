from django.contrib import admin
from .models import JobApplication, SavedJob


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job', 'status', 'applied_at', 'is_seen')
    list_filter = ('status', 'applied_at')
    search_fields = ('candidate__email', 'job__title')
    list_editable = ('status',)
    date_hierarchy = 'applied_at'


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job', 'saved_at')
