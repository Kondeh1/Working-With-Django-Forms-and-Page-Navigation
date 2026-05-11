from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='About'),
    path('contact/', views.contact_view, name='Contact'),
    path('contact/success', views.contact_success_view, name='contact-success'),
    path('authentication/', views.authentication, name='authentication'),
    path('login/', views.login_view, name='login'),
    path('registration/', views.register_view, name='registration'),
    path('dashboard/', views.dashboard_view, name="dashboard"),
    path('login/', views.logout_view, name='logout')
]