from rest_framework import serializers
from projects.models import Project, ProjectMember

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'owner', 'created_date']
        read_only_fields = ['id', 'created_date']

class ProjectMemberSerializer(serializers.ModelSerializer):

    def validate(self, attrs):
        project = self.context.get('project')
        user = attrs.get('user')
        if project and user:
            if ProjectMember.objects.filter(project = project, user = user).exists():
                raise serializers.ValidationError({"user":"This user is already a member of this project"})
        return attrs
    class Meta:
        model = ProjectMember
        fields = ['id','user','role','joined_date']
        read_only_fields = ['id','joined_date']