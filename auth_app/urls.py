
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('profile/', views.user_profile, name='user_profile'),
    path('management/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('management/user/edit/<int:user_id>/', views.admin_user_edit, name='admin_user_edit'),
    path('management/user/delete/<int:user_id>/', views.admin_user_delete, name='admin_user_delete'),
]