from rest_framework import serializers
from .models import Exam
from apps.courses.models import Course
from apps.courses.serializers import CourseSerializer
from apps.teachers.models import Teacher
from apps.teachers.serializers import TeacherSerializer

class ExamSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source="course",
        write_only=True
    )
    teacher = TeacherSerializer(read_only=True)
    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.all(),
        source="teacher",
        write_only=True
    )

    class Meta:
        model = Exam
        fields = [
            "id", "name", "status", "max_mark", "date",
            "course", "course_id", "teacher", "teacher_id"
        ]
