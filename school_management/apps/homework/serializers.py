from rest_framework import serializers
from .models import Homework
from apps.courses.models import Course
from apps.courses.serializers import CourseSerializer
from apps.teachers.models import Teacher
from apps.teachers.serializers import TeacherSerializer

class HomeworkSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)
    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.all(),
        source="teacher",
        write_only=True
    )
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source="course",
        write_only=True
    )

    class Meta:
        model = Homework
        fields = [
            "id", "title", "description", "due_date", "file_url",
            "teacher", "teacher_id", "course", "course_id"
        ]
