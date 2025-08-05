from django.urls import path
from . import views

app_name = 'planner'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('complete/<int:task_id>/', views.mark_complete, name='mark_complete'),
    path('add/', views.add_task, name='add_task'),
]