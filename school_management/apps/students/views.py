from rest_framework import viewsets, filters
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Student
from .serializers import StudentSerializer
from .pagination import StudentPagination
from school_management.permissions import IsStudent, IsAdmin, IsOwner
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().select_related("department", "grade")
    serializer_class = StudentSerializer
    authentication_classes = [JWTAuthentication]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["fname", "lname", "address"]
    ordering_fields = ["fname", "lname", "enroll_date", "birth_date"]
    pagination_class = StudentPagination
    def get_permissions(self):
        if self.action in ["list", "create"]:
            return [IsAdmin()]  # only admins manage students list
        elif self.action in ["retrieve", "update", "partial_update"]:
            return [IsStudent(), IsOwner()]  # student only sees their own profile
        return [IsAdmin()]