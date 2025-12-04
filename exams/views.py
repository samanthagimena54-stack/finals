from rest_framework import viewsets, generics
from .models import Course, Quiz
from .serializers import CourseSerializer, ExamSerializer, QuestionSerializer


class ExamListCreateAPIView(generics.ListCreateAPIView):
    queryset = Quiz.objects.all()
    serializer_class = ExamSerializer

class ExamRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Quiz.objects.all()
    serializer_class = ExamSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
