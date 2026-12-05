from django.urls import path
from projects.views import project_list, project_detail, project_member_detail, project_member_list
urlpatterns = [
    path('', project_list, name = 'project-list'),
    path('<int:pk>/', project_detail, name = 'project-detail'),
    path('<int:pk>/members/', project_member_list, name = 'project-member-list'),
    path('<int:project_id>/members/<int:member_id>/', project_member_detail, name = 'project-member-detail'),
]