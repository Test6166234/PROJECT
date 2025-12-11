from django.urls import path
from . import views

urlpatterns = [
    path('', views.tasks_list, name='tasks_list'),
    path('completed/', views.completed_tasks, name='completed_tasks'),
    path('task/<int:task_id>/', views.task_detail, name='task_detail'),
    path('about/', views.about, name='about'),
    path('settings/', views.settings, name='settings'),

]
