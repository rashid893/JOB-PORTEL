from django.urls import path
from . import views

app_name = 'companies'

urlpatterns = [
    path('', views.company_list, name='company_list'),
    path('create/', views.create_company, name='create_company'),
    path('<slug:slug>/', views.company_detail, name='company_detail'),
    path('<slug:slug>/edit/', views.edit_company, name='edit_company'),
]
