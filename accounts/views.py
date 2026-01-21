from django.shortcuts import render
from rest_framework import generics, permissions, status
from .serializers import RegisterSerializer
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from .throttles import RegisterThrottle, BurstAnonThrottle

class RegisterView(generics.CreateAPIView):
    """
    API endpoint for user registration.
    Accepts username, email, password, and password confirmation.
    """
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    throttle_classes = [RegisterThrottle, BurstAnonThrottle]

    def create(self, request, *args, **kwargs):
        """Override create to provide custom response"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                "message": "User registered successfully",
                "user": {
                    "username": serializer.data.get('username'),
                    "email": serializer.data.get('email')
                }
            },
            status=status.HTTP_201_CREATED,
            headers=headers
        )

class LogoutView(APIView):
    """
    API endpoint for user logout.
    Blacklists the provided refresh token.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """Blacklist the refresh token to logout the user"""
        try:
            refresh_token = request.data.get("refresh")
            
            # Validate that refresh token is provided
            if not refresh_token:
                return Response(
                    {"error": "Refresh token is required"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Blacklist the token
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            return Response(
                {"message": "Logged out successfully"},
                status=status.HTTP_205_RESET_CONTENT
            )
        except TokenError as e:
            return Response(
                {"error": f"Invalid or expired token: {str(e)}"},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {"error": "An error occurred during logout"},
                status=status.HTTP_400_BAD_REQUEST
            )