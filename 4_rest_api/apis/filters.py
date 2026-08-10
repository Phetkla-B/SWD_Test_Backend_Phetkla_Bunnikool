from django_filters import FilterSet, filters


# code here
from .models import School, Classroom, Teacher, Student


class SchoolFilter(FilterSet):
    name = filters.CharFilter(
        field_name='name',
        lookup_expr='icontains'
    )

    class Meta:
        model = School
        fields = ['name']


class ClassroomFilter(FilterSet):
    school = filters.NumberFilter(
        field_name='school'
    )

    class Meta:
        model = Classroom
        fields = []


class TeacherFilter(FilterSet):
    school = filters.NumberFilter(
        field_name='classroom__school'
    )
    classroom = filters.NumberFilter(
        field_name='classroom'
    )
    first_name = filters.CharFilter(
        field_name='first_name',
        lookup_expr='icontains'
    )
    last_name = filters.CharFilter(
        field_name='last_name',
        lookup_expr='icontains'
    )
    gender = filters.ChoiceFilter(
        field_name='gender',
        choices=Teacher.GENDER_CHOICES
    )

    class Meta:
        model = Teacher
        fields = []


class StudentFilter(FilterSet):
    school = filters.NumberFilter(
        field_name='classroom__school'
    )
    classroom = filters.NumberFilter(
        field_name='classroom'
    )
    first_name = filters.CharFilter(
        field_name='first_name',
        lookup_expr='icontains'
    )
    last_name = filters.CharFilter(
        field_name='last_name',
        lookup_expr='icontains'
    )
    gender = filters.ChoiceFilter(
        field_name='gender',
        choices=Student.GENDER_CHOICES
    )

    class Meta:
        model = Student
        fields = []
    