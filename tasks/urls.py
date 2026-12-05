from django.urls import path
from tasks.views import *

urlpatterns = [
   path('', task_list, name = 'task-list'),
   path('<int:pk>/', task_detail, name = 'task-detail')
]