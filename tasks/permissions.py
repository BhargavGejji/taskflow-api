from rest_framework.permissions import BasePermission, SAFE_METHODS
from projects.models import ProjectMember

class TaskPermission(BasePermission):
    def has_permission(self, request, view):
        projectID = view.kwargs.get('project_id')
        membership = ProjectMember.objects.filter(project_id = projectID, user = request.user).first()

        if request.user.is_superuser:
            return True
        
        if membership is None:
            return False
        else:
            if membership.role == 'VIEWER':
                return request.method in SAFE_METHODS
            elif membership.role in ['OWNER','ADMIN','MEMBER']:
                return True

        return False

    def has_object_permission(self, request, view, obj):
        projectID = view.kwargs.get('project_id')
        membership = ProjectMember.objects.filter(project_id = projectID, user = request.user).first()

        if request.user.is_superuser:
            return True
        
        if membership is None:
            return False
        else:
            if membership.role in ['OWNER','ADMIN']:
                return request.method in SAFE_METHODS or request.method in ['PUT','PATCH']
            elif membership.role in ['VIEWER']:
                return request.method in SAFE_METHODS
            elif membership.role in ['MEMBER']:
                if obj.assigned_to == request.user:
                    return request.method in SAFE_METHODS or request.method in ['PUT','PATCH']
                return request.method in SAFE_METHODS

        return False
