# from django.contrib import admin
# from .models import BlogCategory, BlogPost, Testimonial, NewsletterSubscriber, ContactInquiry, FAQ


# @admin.register(BlogCategory)
# class BlogCategoryAdmin(admin.ModelAdmin):
#     prepopulated_fields = {'slug': ('name',)}


# @admin.register(BlogPost)
# class BlogPostAdmin(admin.ModelAdmin):
#     list_display = ('title', 'author', 'category', 'is_published', 'created_at')
#     list_filter = ('is_published', 'category')
#     search_fields = ('title', 'content')
#     prepopulated_fields = {'slug': ('title',)}
#     list_editable = ('is_published',)


# @admin.register(Testimonial)
# class TestimonialAdmin(admin.ModelAdmin):
#     list_display = ('name', 'role', 'company', 'rating', 'is_active')
#     list_editable = ('is_active',)


# @admin.register(NewsletterSubscriber)
# class NewsletterSubscriberAdmin(admin.ModelAdmin):
#     list_display = ('email', 'is_active', 'subscribed_at')
#     list_editable = ('is_active',)


# @admin.register(ContactInquiry)
# class ContactInquiryAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'subject', 'is_resolved', 'created_at')
#     list_filter = ('is_resolved',)
#     list_editable = ('is_resolved',)


# @admin.register(FAQ)
# class FAQAdmin(admin.ModelAdmin):
#     list_display = ('question', 'category', 'order', 'is_active')
#     list_editable = ('order', 'is_active')
