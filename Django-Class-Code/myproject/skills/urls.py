from django.urls import path
from . import views


app_name = 'skills'

urlpatterns = [
    path('', views.profile_list, name='list'),
    path('profile/<int:id>/', views.profile_detail, name='detail'),
]
