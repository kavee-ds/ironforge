from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('workout/', views.workout_log, name='workout_log'),
    path('calorie-water/', views.calorie_water_tracker, name='calorie_water_tracker'),
    path('profile/', views.profile_edit, name='profile_edit'),
]
