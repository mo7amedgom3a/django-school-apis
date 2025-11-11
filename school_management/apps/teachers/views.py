from rest_framework import viewsets, filters
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Teacher
from .serializers import TeacherSerializer
from school_management.permissions import IsTeacher, IsAdmin, IsOwner
class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all().select_related("department")
    serializer_class = TeacherSerializer
    authentication_classes = [JWTAuthentication]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "specialization"]
    ordering_fields = ["name", "age", "specialization"]
    def get_permissions(self):
        if self.action == "list":
            return [IsAdmin()]
        elif self.action == "retrieve":
            return [IsTeacher(), IsOwner()]
        elif self.action == "create":
            return [IsTeacher()]
        elif self.action == "update":
            return [IsTeacher(), IsOwner()]
        elif self.action == "partial_update":
            return [IsTeacher(), IsOwner()]
