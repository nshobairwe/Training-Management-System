from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from .serializer import RegisterSerializer, UserSerializer, LoginSerializer, LogoutSerializer
from .permission import (
    IsAdminRole,
    IsParticipantRole
)

class RegisterView(APIView):

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):

        serializer = RegisterSerializer(
            data = request.data # request.data contains that submitted information
        )

        serializer.is_valid(raise_exception=True) # This executes the validation defined in the  register serializer from Lesson 3.

        user = serializer.save() # This calls the create() method in RegisterSerializer and save the user

        return Response(
            {
                "message": "Registration successful",
                "user": UserSerializer(user).data # Return the response : Converts the newly created User object into API response data.
            },
            status = status.HTTP_201_CREATED
        )


class LoginView(APIView):

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):

        serializer = LoginSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        # Retrieve validated login credentials
        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        # Django checks the credentials through its configured authentication backend.
        user = authenticate(
            request=request,
            username=username,
            password=password
        )

        # Check whether authentication succeeded
        if user is None or not user.is_active:
            return Response(
                {
                    "error": "Invalid username or password"
                },
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Prevents invalid or inactive users from receiving JWT tokens.
        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "message": "Login successful",
                "access": str(refresh.access_token), # Creates a refresh token associated with the authenticated user.
                "refresh": str(refresh),
                "user": UserSerializer(user).data
            },
            status=status.HTTP_200_OK
        )


class MeView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = UserSerializer(request.user)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = LogoutSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        # Retrieve the refresh token
        refresh_token = serializer.validated_data["refresh"]

        try:
            # Validate and construct a token object:
            token = RefreshToken(refresh_token)

            if str(token["user_id"]) != str(request.user.id):   # Ensure the refresh token belongs to the authenticated user
                return Response(
                    {"error": "Token does not belong to you"},
                    status=status.HTTP_200_OK
                )
        # Handle invalid tokens
        except TokenError:

            return Response(
                {"error": "Invalid or expired refresh token"},
                status=status.HTTP_400_BAD_REQUEST
            )


class AdminCheckView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsAdminRole
    ]

    def get(self, request):

        return Response({
            "message": "Welcome administrator",
            "username": request.user.username,
            "role": request.user.role

        })


class ParticipantCheckView(APIView):

    permission_classes = [
        IsAuthenticated,
        IsParticipantRole
    ]

    def get(self, request):

        return Response({
            "message": "Welcome participant",
            "username": request.user.username,
            "role": request.user.role
        })