from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('candidate/', views.candidate_dashboard, name='candidate_dashboard'),
    path('employer/', views.employer_dashboard, name='employer_dashboard'),
]
