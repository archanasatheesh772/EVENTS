from django.urls import path
from . import views

app_name = 'eventss'

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('event/<int:pk>/', views.event_detail, name='event_detail'),
    path('event/<int:pk>/register/', views.register, name='register'),
    path('event/<int:pk>/success/', views.registration_success, name='registration_success'),
]
