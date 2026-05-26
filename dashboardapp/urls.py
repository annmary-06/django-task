from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),

    path('home/', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('forgot-password/', views.forgot_password, name='forgot_password'),

    path('logout/', views.logout_view, name='logout'),
]