from rest_framework import serializers


# code here
from .models import School, Classroom, Teacher, Student


class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = [
            'id',
            'name',
            'short_name',
            'address',
        ]


class SchoolDetailSerializer(serializers.ModelSerializer):
    classroom_count = serializers.SerializerMethodField()
    teachers_count = serializers.SerializerMethodField()
    students_count = serializers.SerializerMethodField()

    class Meta:
        model = School
        fields = [
            'id',
            'name',
            'short_name',
            'address',
            'classroom_count',
            'teachers_count',
            'students_count',
        ]

    def get_classroom_count(self, obj):
        return obj.classrooms.count()

    def get_teachers_count(self, obj):
        return Teacher.objects.filter(
            classroom__school=obj
        ).distinct().count()

    def get_students_count(self, obj):
        return Student.objects.filter(
            classroom__school=obj
        ).count()


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = [
            'id',
            'school',
            'grade',
            'section',
        ]


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = [
            'id',
            'first_name',
            'last_name',
            'gender',
            'classroom',
        ]


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            'id',
            'first_name',
            'last_name',
            'gender',
            'classroom',
        ]


class ClassroomDetailSerializer(serializers.ModelSerializer):
    teachers = TeacherSerializer(many=True, read_only=True)
    students = StudentSerializer(many=True, read_only=True)

    class Meta:
        model = Classroom
        fields = [
            'id',
            'school',
            'grade',
            'section',
            'teachers',
            'students',
        ]


class TeacherDetailSerializer(serializers.ModelSerializer):
    classroom = ClassroomSerializer(many=True, read_only=True)

    class Meta:
        model = Teacher
        fields = [
            'id',
            'first_name',
            'last_name',
            'gender',
            'classroom',
        ]


class StudentDetailSerializer(serializers.ModelSerializer):
    classroom = ClassroomSerializer(read_only=True)

    class Meta:
        model = Student
        fields = [
            'id',
            'first_name',
            'last_name',
            'gender',
            'classroom',
        ]
