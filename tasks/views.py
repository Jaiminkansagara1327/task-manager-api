from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwner

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        """
        Filter tasks to only show tasks belonging to the authenticated user.
        Supports filtering by completion status.
        """
        queryset = Task.objects.filter(user=self.request.user)

        completed = self.request.query_params.get('completed')
        if completed is not None:
            queryset = queryset.filter(completed=completed.lower() == 'true')

        return queryset

    def perform_create(self, serializer):
        """Automatically set the user when creating a task"""
        serializer.save(user=self.request.user)
