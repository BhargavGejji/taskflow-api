from rest_framework.decorators import api_view,permission_classes
from rest_framework import status
from rest_framework.response import Response
from tasks.models import Task
from tasks.serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated
from tasks.permissions import TaskPermission
from projects.models import Project
from django.shortcuts import get_object_or_404

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated,TaskPermission])
def task_list(request,project_id):
    if request.method == 'GET':
        tasks = Task.objects.filter(project = project_id)
        serializer = TaskSerializer(instance = tasks, many = True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        project = get_object_or_404(Project, pk=project_id)
        serializer = TaskSerializer(data = request.data, context = {"project":project})
        if serializer.is_valid():
            serializer.save(project=project, created_by = request.user)
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH'])
@permission_classes([IsAuthenticated,TaskPermission])
def task_detail(request, project_id, pk):
    try:
        task = Task.objects.get(pk = pk, project_id = project_id)
    except Task.DoesNotExist:
        return Response({"error":"Task does not exist"}, status = status.HTTP_404_NOT_FOUND)

    request.parser_context['view'].check_object_permissions(request,task)

    if request.method == 'GET':
        serializer = TaskSerializer(instance = task)
        return Response(serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'PUT':
        serializer = TaskSerializer(instance = task, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        serializer = TaskSerializer(instance = task, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
