from rest_framework.decorators import api_view,permission_classes
from rest_framework import status
from users.serializers import UserRegistrationSerializer
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated, AllowAny

@api_view(['POST'])
@permission_classes([AllowAny])
def user_register(request):
        serializer = UserRegistrationSerializer(data = request.data)
        if serializer.is_valid():
            user = serializer.save()
            token = user.auth_token.key
            data = {
                'user':serializer.data,
                'token':token
            }
            return Response(data, status = status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status = status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def user_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username = username, password = password)
    if user:
        token, created = Token.objects.get_or_create(user = user)
        data = {
            'token':token.key
        }
        return Response(data,status = status.HTTP_200_OK)
    else:
        return Response({'error':"Incorrect user credentials!!"}, status = status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def user_logout(request):
    request.user.auth_token.delete()
    return Response(status = status.HTTP_204_NO_CONTENT)
