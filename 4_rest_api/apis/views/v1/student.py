from rest_framework.viewsets import ModelViewSet

from apis.models import Student
from apis.serializers import StudentSerializer, StudentDetailSerializer
from apis.filters import StudentFilter


class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    filterset_class = StudentFilter

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return StudentDetailSerializer
        
        return StudentSerializer