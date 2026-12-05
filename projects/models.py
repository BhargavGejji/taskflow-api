from django.db import models
from django.contrib.auth.models import User

PROJECT_ROLE_CHOICES = [
    ('OWNER','Owner'),
    ('ADMIN','Admin'),
    ('MEMBER','Member'),
    ('VIEWER','Viewer')
]

class Project(models.Model):
    name = models.CharField(max_length = 50)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null = True, related_name='owned_projects')
    created_date = models.DateTimeField(auto_now_add = True)

class ProjectMember(models.Model):
    project = models.ForeignKey(Project, on_delete= models.CASCADE, related_name='memberships')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='project_memberships')
    role = models.CharField(max_length=10, choices=PROJECT_ROLE_CHOICES, default='MEMBER')
    joined_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields = ['project','user'],
                name = 'unique_project_member'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.project.name} ({self.role})"