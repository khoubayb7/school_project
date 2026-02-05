from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny


class LoginAPIView(APIView):
    def post(self,request):
        username=request.data.get("username")
        password=request.data.get("password")
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return Response({"message":"Login successful"},status=200)
        return Response({"error":"Invalid credentials"},status=400)


class SignupAPIView(APIView):
    permission_classes = [AllowAny]  # Allow anyone to access this view
    authentication_classes = []  # Disable authentication for this endpoint
    def post(self,request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")
        first_name = request.data.get("first_name", "")
        last_name = request.data.get("last_name", "")
        
        # Validate required fields
        if not username or not email or not password:
            return Response({"error":"Username, email and password are required"}, status=400)
        
        # Check if user already exists
        if User.objects.filter(username=username).exists():
            return Response({"error":"Username already exists"}, status=400)
        
        if User.objects.filter(email=email).exists():
            return Response({"error":"Email already exists"}, status=400)
        
        # Create new user
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            login(request, user)
            return Response({
                "message":"Account created successfully",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                }
            }, status=201)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
