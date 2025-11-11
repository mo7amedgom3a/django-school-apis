from rest_framework import viewsets, filters
from .models import Homework
from .serializers import HomeworkSerializer

class HomeworkViewSet(viewsets.ModelViewSet):
    queryset = Homework.objects.all().select_related("teacher", "course")
    serializer_class = HomeworkSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description"]
    ordering_fields = ["due_date", "title"]
