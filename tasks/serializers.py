from rest_framework import serializers
from tasks.models import Task
from tasks.models import TASK_STATUS_CHOICES
from projects.models import Project
from django.contrib.auth.models import User
class TaskSerializer(serializers.Serializer):
    name = serializers.CharField(max_length = 50)
    description = serializers.CharField(required = False, allow_blank = True)
    status = serializers.ChoiceField(choices=TASK_STATUS_CHOICES)
    project = serializers.PrimaryKeyRelatedField(queryset = Project.objects.all())
    assigned_to = serializers.PrimaryKeyRelatedField(queryset = User.objects.all(), required = False, allow_null = True)
    created_by = serializers.PrimaryKeyRelatedField(queryset = User.objects.all())


    def create(self,validated_data):
        return Task.objects.create(**validated_data)


    def update(self,instance,validated_data):
        instance.name = validated_data.get("name",instance.name)
        instance.description = validated_data.get("description",instance.description)
        instance.status = validated_data.get("status",instance.status)
        instance.project = validated_data.get("project",instance.project)
        instance.assigned_to = validated_data.get("assigned_to",instance.assigned_to)
        instance.created_by = validated_data.get("created_by",instance.created_by)

        instance.save()

        return instance