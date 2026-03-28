from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('post/', views.post_job, name='post_job'),
    path('category/<slug:slug>/', views.job_category, name='job_category'),
    path('<slug:slug>/', views.job_detail, name='job_detail'),
    path('<slug:slug>/edit/', views.edit_job, name='edit_job'),
    path('<slug:slug>/close/', views.close_job, name='close_job'),
    path('<slug:slug>/delete/', views.delete_job, name='delete_job'),
]
