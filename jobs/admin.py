from django.contrib import admin
from .models import Job, JobCategory, JobLocation, JobAlert


@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_active',)


@admin.register(JobLocation)
class JobLocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'state', 'country')
    search_fields = ('city', 'country')


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'job_type', 'status', 'is_featured', 'created_at', 'application_deadline')
    list_filter = ('status', 'job_type', 'work_mode', 'is_featured', 'is_urgent')
    search_fields = ('title', 'company__name', 'description')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('status', 'is_featured')
    date_hierarchy = 'created_at'
    filter_horizontal = ('skills_required',)


@admin.register(JobAlert)
class JobAlertAdmin(admin.ModelAdmin):
    list_display = ('user', 'keyword', 'category', 'is_active')
