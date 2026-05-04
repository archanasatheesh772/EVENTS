from django.urls import path
from . import views

app_name = 'index'

urlpatterns = [
    path('', views.home, name='home'),
     
    path('signup/', views.signup, name='signup'),
    path('logout/', views.signout, name='logout'),
]
