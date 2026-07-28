from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from rest_framework import status
from .serializers import UserSerializer , SignUpSerializer
from  rest_framework.permissions import IsAuthenticated , IsAdminUser , AllowAny
# Create your views here.


@api_view(['POST'])
def register(request):
    data = request.data
    user = SignUpSerializer(data=data)

    if user.is_valid:
        if not User.objects.filter(username=data['email']).exists():
            user = User.objects.create(
                first_name = data['first_name'],
                last_name = data['last_name'],
                email = data['email'],
                username = data['email'],
                password = make_password(data['password'])
            )
            return Response(
                {'CONFIRMED':'UR ACCOUNT HAS BEEN ADDED !!'} , 
                status=status.HTTP_201_CREATED
                )
        else:
            return Response(
                            {'attention':'UR ACCOUNT HAS ALREDY EXISTS !!'} , 
                            status=status.HTTP_226_IM_USED
                            )
    else:
        return Response(user.errors)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    user = UserSerializer(request.user)
    return Response(user.data)


@api_view(['PUT'])
@permission_classes([IsAdminUser])
def update_user(request):
    serializer = UserSerializer(user=request.user , data=request.data , partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)