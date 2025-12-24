from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.student_dashboard, name='dashboard'),
    path('logout/', views.custom_logout, name='logout'),
]
