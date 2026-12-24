from rest_framework.permissions import BasePermission, SAFE_METHODS
from projects.models import ProjectMember

ROLE_HIERARCHY = {
    'VIEWER': 1,
    'MEMBER': 2,
    'ADMIN': 3,
    'OWNER': 4
}

class ProjectPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.is_superuser:
            return True

        membership = obj.memberships.filter(user = request.user).first()

        if membership is None:
            return False

        if membership.role in ['OWNER','ADMIN']:
            return True
        elif membership.role == 'MEMBER':
            return request.method != 'DELETE'
        elif membership.role == 'VIEWER':
            return request.method in SAFE_METHODS

        return False #Fallback incase a new role is introduced

class ProjectMembershipPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_superuser:
            return True

        projectID = view.kwargs.get('pk') or view.kwargs.get('project_id')
        membership = ProjectMember.objects.filter(project_id = projectID, user = request.user).first()
        if membership is None:
            return False

        if membership.role in ['ADMIN','OWNER']:
            return True
        else:
            return request.method in SAFE_METHODS

    def has_object_permission(self, request, view, obj):
        if request.user.is_superuser:
            return True

        membership = obj.project.memberships.filter(
            user=request.user
        ).first()

        if membership is None:
            return False

        requesting_rank = ROLE_HIERARCHY[membership.role]
        target_rank = ROLE_HIERARCHY[obj.role]

        if requesting_rank > target_rank:
            return True

        return request.method in SAFE_METHODS