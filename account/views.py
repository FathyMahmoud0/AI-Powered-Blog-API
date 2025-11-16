from django.shortcuts import render

from rest_framework.decorators import api_view ,permission_classes ,authentication_classes
from rest_framework.permissions import AllowAny ,IsAuthenticated ,IsAuthenticatedOrReadOnly ,IsAdminUser

from .serializer import RegistarSerializer
from .models import Account
from django.contrib.auth import authenticate

from rest_framework.response import Response



@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def registar(request):
    if request.method == 'POST':
        serializer = RegistarSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response('created user')
        else:
            return Response('serializer not valid')
    else:
        return Response('error')
    
@api_view(['POST'])
def login(request):
        if request.method == 'POST':
            email = request.data.get('email')
            password = request.data.get('password')
            
            user = Account.objects.get(email = email , password =password)
            
            if user is not None:
                return Response('login successful')
            else :
                return Response('user not found')
        else:
            return Response('method not post')
        
        
@api_view(['POST'])
def forget_password(request):
    if request.method == 'POST':
        email = request.data.get('email')
        new_password = request.data.get('new_password')
        user = Account.objects.get(email = email)
        
        if user is not None:
            user.password = new_password
            user.save()
            return Response('changed sucessfuly')
        else:
            return Response('user not found')
    return Response('error')