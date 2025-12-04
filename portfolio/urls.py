from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
    path('project/<int:pk>/rate/', views.rate_project, name='rate_project'),
    
    # Admin Dashboard URLs
    path('login', views.admin_login, name="login"),
    path('logout', views.logout_view, name="logout"),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/projects/', views.admin_projects, name='admin_projects'),
    path('dashboard/skills/', views.admin_skills, name='admin_skills'),
    path('dashboard/inquiries/', views.admin_inquiries, name='admin_inquiries'),
    
    # Project CRUD
    path('dashboard/project/create/', views.create_project, name='create_project'),
    path('dashboard/project/edit/<int:pk>/', views.edit_project, name='edit_project'),
    path('dashboard/project/delete/<int:pk>/', views.delete_project, name='delete_project'),
    
    # Skill CRUD
    path('dashboard/skill/create/', views.create_skill, name='create_skill'),
    path('dashboard/skill/edit/<int:pk>/', views.edit_skill, name='edit_skill'),
    path('dashboard/skill/delete/<int:pk>/', views.delete_skill, name='delete_skill'),
    
    # Inquiry Delete
    path('dashboard/inquiry/delete/<int:pk>/', views.delete_inquiry, name='delete_inquiry'),
]
