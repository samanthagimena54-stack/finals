from rest_framework import serializers
from django.contrib.auth.models import User
from .models import StudentAnswer, Course, Quiz, Question, Choice, Result
from django.contrib.auth import get_user_model
# from .models import Exam

class ExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quiz
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = User
        fields = ['id', 'user', 'student_id', 'enrolled_courses']


class InstructorSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = User
        fields = ['id', 'user', 'instructor_id', 'department', 'assigned_subjects']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'code']


class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'text', 'is_correct']


class QuestionSerializer(serializers.ModelSerializer):
    choices = ChoiceSerializer(many=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'points', 'qtype', 'choices']


class ExamSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True)
    choices = ChoiceSerializer(many=True)
    # instructor = InstructorSerializer(read_only=True)
    class Meta:
        model = Quiz
        fields = [
            "id", "title", "course", "description", "time_limit_minutes",
            "start_time", "end_time", "randomize_questions",
            "shuffle_choices", "password", "questions", "choices"
        ]
        
    def create(self, validated_data):
        questions_data = validated_data.pop("questions", [])
        exam = Quiz.objects.create(**validated_data)
        
        for q_data in questions_data:
            choices_data = q_data.pop("choices", [])
            question = Question.objects.create(quiz=exam, **q_data)

            for c_data in choices_data:
                Choice.objects.create(question=question, **c_data)

        return exam

class ExamResultSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    exam = ExamSerializer(read_only=True)

    class Meta:
        model = Result
        fields = ['id', 'student', 'exam', 'score', 'submitted_at', 'status']
        
        
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')
        
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user
