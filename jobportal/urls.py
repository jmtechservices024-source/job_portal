from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from jobs.views import home, dashboard, search_jobs
from users.views import register, profile

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('profile/', profile, name='profile'),
    path('post-job/', include('jobs.urls')),  # For job posting
    path('search/', search_jobs, name='search_jobs'),
]