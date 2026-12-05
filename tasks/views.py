from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from tasks.models import Task
from tasks.serializers import TaskSerializer

@api_view(['GET','POST'])
def task_list(request):
    if request.method == 'GET':
        tasks = Task.objects.all()
        serializer = TaskSerializer(instance = tasks, many = True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = TaskSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['PUT','PATCH','DELETE','GET'])
def task_detail(request, pk):
    try:
        task = Task.objects.get(pk = pk)
    except Task.DoesNotExist:
        return Response({"error":"Task does not exist"}, status = status.HTTP_404_NOT_FOUND)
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
    elif request.method == 'DELETE':
        task.delete()
        return Response(status = status.HTTP_204_NO_CONTENT)
