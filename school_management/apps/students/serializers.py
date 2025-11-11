from rest_framework import serializers
from .models import Student
from apps.departments.models import Department
from apps.departments.serializers import DepartmentSerializer
from apps.grades.models import Grade
from apps.grades.serializers import GradeSerializer

class StudentSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="department",
        write_only=True
    )
    grade = GradeSerializer(read_only=True)
    grade_id = serializers.PrimaryKeyRelatedField(
        queryset=Grade.objects.all(),
        source="grade",
        write_only=True,
        required=False,
        allow_null=True
    )

    class Meta:
        model = Student
        fields = [
            "id", "fname", "lname", "gender",
            "birth_date", "enroll_date", "address", "img_url",
            "grade", "grade_id", "department", "department_id"
        ]
