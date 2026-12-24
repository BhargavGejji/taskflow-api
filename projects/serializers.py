from rest_framework import serializers
from projects.models import Project, ProjectMember

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'owner', 'created_date']
        read_only_fields = ['id', 'created_date','owner']

class ProjectMemberSerializer(serializers.ModelSerializer):

    def validate(self,attrs):

        if self.instance and 'user' in attrs:
            raise serializers.ValidationError({"user":"You cannot change the user of an existing membership"})
        project = self.context.get('project')
        user = attrs.get('user')
        if project and user:
            if ProjectMember.objects.filter(project = project, user = user).exists():
                raise serializers.ValidationError({"user":"This membership already exists"})
        return attrs
            
    class Meta:
        model = ProjectMember
        fields = ['id','user','role','joined_date']
        read_only_fields = ['id','joined_date']