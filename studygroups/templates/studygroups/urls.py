from django.urls import path
from . import views

app_name = 'studygroups'

urlpatterns = [
    path('', views.group_list, name='group_list'),
    path('join/<int:group_id>/', views.join_group, name='join_group'),
    path('create/', views.create_group, name='create_group'),
]