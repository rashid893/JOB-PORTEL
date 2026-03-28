from django.contrib import admin
from .models import Company, Industry


@admin.register(Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'industry', 'company_size', 'is_verified', 'is_featured', 'is_active')
    list_filter = ('is_verified', 'is_featured', 'is_active', 'industry')
    search_fields = ('name', 'headquarters')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_verified', 'is_featured', 'is_active')
