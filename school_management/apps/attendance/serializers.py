from rest_framework import serializers
from .models import Attendance
from apps.students.models import Student
from apps.students.serializers import StudentSerializer
from apps.courses.models import Course
from apps.courses.serializers import CourseSerializer

class AttendanceSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(),
        source="student",
        write_only=True
    )
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source="course",
        write_only=True
    )

    class Meta:
        model = Attendance
        fields = [
            "id", "date", "status",
            "student", "student_id", "course", "course_id"
        ]
