from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    # Explicitly define fields for better control
    title = serializers.CharField(
        max_length=255,
        required=True,
        allow_blank=False,
        error_messages={
            'blank': 'Title cannot be blank.',
            'required': 'Title is required.',
            'max_length': 'Title cannot exceed 255 characters.'
        }
    )
    description = serializers.CharField(
        max_length=1000,
        required=False,
        allow_blank=True,
        error_messages={
            'max_length': 'Description cannot exceed 1000 characters.'
        }
    )
    completed = serializers.BooleanField(default=False)
    created_at = serializers.DateTimeField(read_only=True)
    
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'completed', 'created_at']
        read_only_fields = ['user', 'created_at']

    def validate_title(self, value):
        """Validate task title"""
        # Strip whitespace
        value = value.strip()
        
        if not value:
            raise serializers.ValidationError(
                "Title cannot be empty or contain only whitespace."
            )
        
        if len(value) < 3:
            raise serializers.ValidationError(
                "Title must be at least 3 characters long."
            )
        
        return value

    def validate_description(self, value):
        """Validate task description"""
        if value:
            # Strip whitespace
            value = value.strip()
        return value
