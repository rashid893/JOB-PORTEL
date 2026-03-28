from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('apply/<slug:slug>/', views.apply_job, name='apply_job'),
    path('save/<slug:slug>/', views.toggle_save_job, name='toggle_save_job'),
    path('saved/', views.saved_jobs, name='saved_jobs'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('job/<slug:slug>/applicants/', views.job_applicants, name='job_applicants'),
    path('update/<int:pk>/', views.update_application_status, name='update_status'),
]
