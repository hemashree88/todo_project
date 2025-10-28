from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('add_task/', views.add_task, name='add_task'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('timer/', views.timer_view, name='timer'),
    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),
]
