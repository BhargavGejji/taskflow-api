from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from projects.models import Project, ProjectMember
from projects.serializers import ProjectSerializer, ProjectMemberSerializer
from django.contrib.auth.models import User
from django.db import transaction
from projects.permissions import ProjectPermission, ProjectMembershipPermission
from rest_framework.permissions import IsAuthenticated

@api_view(['GET','POST'])
def project_list(request):
    if request.method == 'GET':
        if request.user.is_superuser:
            projects = Project.objects.all()
        else:
            projects = Project.objects.filter(memberships__user = request.user)
        serializer = ProjectSerializer(projects, many = True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = ProjectSerializer(data = request.data)
        if serializer.is_valid():
            with transaction.atomic():
                project = serializer.save(owner = request.user)
                ProjectMember.objects.create(
                    project = project,
                    user = request.user,
                    role = 'OWNER'
                )
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
@permission_classes([IsAuthenticated, ProjectPermission])
def project_detail(request,pk):
    try:
        project = Project.objects.get(pk = pk)
    except Project.DoesNotExist:
        return Response({"error":"This Project is not Available"}, status = status.HTTP_404_NOT_FOUND)

    request.parser_context['view'].check_object_permissions(request,project)

    if request.method == 'GET':
        serializer = ProjectSerializer(project)
        return Response(serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'PUT':
        serializer = ProjectSerializer(instance = project, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        serializer = ProjectSerializer(instance = project, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        project.delete()
        return Response(status = status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated,ProjectMembershipPermission])
def project_member_list(request, pk):

    try:
        project = Project.objects.get(pk=pk)
    except Project.DoesNotExist:
        return Response(
            {"error": "Project does not exist"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        members = ProjectMember.objects.filter(project=project)

        serializer = ProjectMemberSerializer(
            instance=members,
            many=True
        )

        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = ProjectMemberSerializer(data=request.data,context = {"project":project})

        if serializer.is_valid():
            serializer.save(project=project)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['GET','PUT','PATCH','DELETE'])
@permission_classes([IsAuthenticated,ProjectMembershipPermission])
def project_member_detail(request,project_id, member_id):
    try:
        project = Project.objects.get(pk = project_id)
        member = ProjectMember.objects.get(pk = member_id, project = project)
    except Project.DoesNotExist:
        return Response({"error":"This Project is not available"}, status = status.HTTP_404_NOT_FOUND)
    except ProjectMember.DoesNotExist:
        return Response({"error":"This membership does not exist in this project"}, status = status.HTTP_404_NOT_FOUND)
    request.parser_context['view'].check_object_permissions(request,member)

    if request.method == 'GET':
        serializer = ProjectMemberSerializer(member)
        return Response(serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'PUT':
        serializer = ProjectMemberSerializer(instance = member, data = request.data, context = {"project":project})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        serializer = ProjectMemberSerializer(instance = member, data = request.data, partial = True, context = {"project":project})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        member.delete()
        return Response(status = status.HTTP_204_NO_CONTENT)    