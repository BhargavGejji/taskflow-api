from django.urls import path
from projects.views import *
urlpatterns = [
    path('', project_list, name = 'project-list'),
    path('<int:pk>/', project_detail, name = 'project-detail')
]