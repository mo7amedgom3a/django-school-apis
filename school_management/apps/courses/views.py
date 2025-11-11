from rest_framework import viewsets, filters
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Course
from .serializers import CourseSerializer
from school_management.permissions import IsAdmin, IsOwner
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().select_related("dept")
    serializer_class = CourseSerializer
    authentication_classes = [JWTAuthentication]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name"]
    ordering_fields = ["name"]
    def get_permissions(self):
        if self.action == "list":
            return [IsAdmin()]
        elif self.action == "retrieve":
            return [IsOwner()]
        elif self.action == "create":
            return [IsAdmin()]
        elif self.action == "update":
            return [IsAdmin(), IsOwner()]
