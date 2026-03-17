from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('job/<int:id>/', views.job_detail, name="job_detail"),
    path('apply/<int:id>/', views.apply_job, name="apply_job"),
    path('post-job/',views.post_job,name='post_job'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('contact/', views.contact, name='contact'),

    
]