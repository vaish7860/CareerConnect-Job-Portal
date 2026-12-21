from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('jobseeker-dashboard/', views.jobseeker_dashboard, name='jobseeker_dashboard'),

    path('employer-dashboard/', views.employer_dashboard, name='employer_dashboard'),

    path('post-job/', views.post_job, name='post_job'),

    path('edit-job/<int:job_id>/', views.edit_job, name='edit_job'),

    path('delete-job/<int:job_id>/', views.delete_job, name='delete_job'),

    path('browse-jobs/', views.browse_jobs, name='browse_jobs'),

    path('job-detail/<int:job_id>/', views.job_detail, name='job_detail'),

    path('apply-job/<int:job_id>/', views.apply_job, name='apply_job'),

    path('my-applications/', views.my_applications, name='my_applications'),

    path('employer-applications/', views.employer_applications, name='employer_applications'),

    path(
    'update-application-status/<int:application_id>/',
    views.update_application_status,
    name='update_application_status'
),

path('jobseeker-profile/', views.jobseeker_profile, name='jobseeker_profile'),

]