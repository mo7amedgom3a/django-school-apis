from rest_framework import serializers
from .models import Teacher
from apps.departments.models import Department
from apps.departments.serializers import DepartmentSerializer

class TeacherSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="department",
        write_only=True,
        required=False,
        allow_null=True
    )

    class Meta:
        model = Teacher
        fields = [
            "id", "name", "specialization", "age",
            "department", "department_id"
        ]
