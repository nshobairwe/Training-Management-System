from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .models import User, RoleChoices

# Display user information
class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "role"
        ]
        read_only_fields = fields


# Validate and register participants
class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True, # The client can submit the password, but the serializer will not include it in the response.
        trim_whitespace=False
    )

    confirm_password = serializers.CharField(
        write_only=True, # The client can submit the password, but the serializer will not include it in the response.
        trim_whitespace=False # preserves spaces in passwords instead of silently removing them.
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",  # The client can submit the username, and the serializer will include it in the response.
            "email",  # The client can submit the username, and the serializer will include it in the response.
            "first_name",  # The client can submit the username, and the serializer will include it in the response.
            "last_name",  # The client can submit the username, and the serializer will include it in the response.
            "password",
            "confirm_password",
            "role"
        ]

        read_only_fields = ["id", "role"] # The client can not submit the field, but the serializer will  include it in the response.

    def validate(self, data):

        if data["password"] != data["confirm_password"]:
            raise serializers.ValidationError({
                "confirm_password": "Passwords do not match."
            })

        proposed_user = User(
            username=data["username"],
            email=data["email"],
            first_name=data.get("first_name", ""),
            last_name=data.get("last_name", "")
        )

        try:
            validate_password(
                data["password"],
                user=proposed_user
            )
        except ValidationError as error:
            raise serializers.ValidationError({
                "password": error.messages
            })

        return data

    def create(self, validated_data):

        validated_data.pop("confirm_password") # Removes the confirmation password because it is not a database field.

        user = User.objects.create_user(
            **validated_data, # It unpacks a Python dictionary into keyword arguments.
            role=RoleChoices.PARTICIPANT
        )

        return user

# This serializer validates that the user has submitted the required login fields.
class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()

    password = serializers.CharField(
        write_only=True,
        trim_whitespace=False
    )

class LogoutSerializer(serializers.Serializer):

    refresh = serializers.CharField(
        write_only=True
    )
