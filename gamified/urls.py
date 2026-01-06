# gamified/urls.py

from django.contrib import admin
from django.urls import path
from gamify import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard, name='dashboard'),  # home page
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]



