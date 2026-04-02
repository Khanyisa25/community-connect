from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),           # / - home page
    path('about/', views.about, name='about'),   # /about/ - about page
    path('help/', views.help, name='help'),      # /help/ - help page
]