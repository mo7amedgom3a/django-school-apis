from rest_framework import serializers
from .models import Course
from apps.departments.models import Department
from apps.departments.serializers import DepartmentSerializer

class CourseSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True, source="dept")
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="dept",
        write_only=True
    )

    class Meta:
        model = Course
        fields = [
            "id", "name", "department", "department_id"
        ]
