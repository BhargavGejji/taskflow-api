from rest_framework import serializers
from tasks.models import Task
from tasks.models import TASK_STATUS_CHOICES
from projects.models import Project,ProjectMember
from django.contrib.auth.models import User

class TaskSerializer(serializers.Serializer):
    name = serializers.CharField(max_length = 50)
    description = serializers.CharField(required = False, allow_blank = True)
    status = serializers.ChoiceField(choices=TASK_STATUS_CHOICES)
    project = serializers.PrimaryKeyRelatedField(read_only = True)
    assigned_to = serializers.PrimaryKeyRelatedField(queryset = User.objects.all(), required = False, allow_null = True)
    created_by = serializers.PrimaryKeyRelatedField(read_only = True)

    def validate_assigned_to(self,value):

        if value is None:
            return value
        
        project = self.context.get('project')
        if project is None:
            project = self.instance.project

        if project.memberships.filter(user = value).exists():
            return value
        else:
            raise serializers.ValidationError("The assigned user must be a member of this project")
    def create(self,validated_data):
        return Task.objects.create(**validated_data)


    def update(self,instance,validated_data):
        instance.name = validated_data.get("name",instance.name)
        instance.description = validated_data.get("description",instance.description)
        instance.status = validated_data.get("status",instance.status)
        instance.assigned_to = validated_data.get("assigned_to",instance.assigned_to)

        instance.save()

        return instance