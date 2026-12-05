from django.db import models
from django.contrib.auth.models import User


TASK_STATUS_CHOICES = [
    ('TODO', 'Todo'),
    ('IN_PROGRESS', 'In Progress'),
    ('COMPLETED', 'Complete'),
]


class Task(models.Model):
    name = models.CharField(max_length=50)

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=TASK_STATUS_CHOICES,
        default='TODO'
    )

    project = models.ForeignKey(
        'projects.Project',
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks'
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='created_tasks'
    )

    created_date = models.DateField(auto_now_add=True)