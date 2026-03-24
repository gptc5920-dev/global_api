"""
API layer - Serializers for request/response handling
"""

from rest_framework import serializers


class CreateAgentSerializer(serializers.Serializer):
    """
    Serializer for creating a new agent.
    
    Validates and deserializes the incoming request data.
    """

    name = serializers.CharField(max_length=255, required=True)
    email = serializers.EmailField(required=True)
    password = serializers.CharField(max_length=255, required=True, write_only=True)

    def validate_name(self, value):
        """Validate that name is not empty."""
        if not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")
        return value

    def validate_password(self, value):
        """Validate that password meets minimum requirements."""
        if len(value) < 6:
            raise serializers.ValidationError("Password must be at least 6 characters.")
        return value


class AgentSerializer(serializers.Serializer):
    """
    Serializer for Agent response data.
    
    Converts the Agent model to JSON response format.
    """

    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(read_only=True)
    email = serializers.EmailField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class LoginAgentSerializer(serializers.Serializer):
    """
    Serializer for agent login request.
    
    Validates email and password for authentication.
    """

    email = serializers.EmailField(required=True)
    password = serializers.CharField(max_length=255, required=True, write_only=True)


class LoginResponseSerializer(serializers.Serializer):
    """
    Serializer for login response data.
    
    Returns agent information after successful login.
    """

    id = serializers.IntegerField()
    name = serializers.CharField()
    email = serializers.EmailField()
    is_active = serializers.BooleanField()
    message = serializers.CharField()


class UpdateAgentSerializer(serializers.Serializer):
    """
    Serializer for updating an agent.
    
    All fields are optional for partial updates.
    """

    name = serializers.CharField(max_length=255, required=False, allow_blank=False)
    email = serializers.EmailField(required=False)
    is_active = serializers.BooleanField(required=False)

    def validate_name(self, value):
        """Validate that name is not empty if provided."""
        if value is not None and not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")
        return value
