from rest_framework import viewsets, filters
from .models import Exam
from .serializers import ExamSerializer

class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all().select_related("course", "teacher")
    serializer_class = ExamSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "status"]
    ordering_fields = ["date", "name", "max_mark"]
