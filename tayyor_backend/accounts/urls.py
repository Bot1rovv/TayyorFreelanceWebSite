from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page_view, name='main_page'),
    path('pricing/', views.pricing_view, name='pricing'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]