from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=200)
    code = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.code} - {self.title}" if self.code else self.title


class Quiz(models.Model):
    title = models.CharField(max_length=200)
    course = models.ForeignKey(Course, related_name='quizzes', on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    time_limit_minutes = models.PositiveIntegerField(null=True, blank=True)
    start_time = models.DateTimeField(null=True, blank=True)
    end_time = models.DateTimeField(null=True, blank=True)
    randomize_questions = models.BooleanField(default=False)
    shuffle_choices = models.BooleanField(default=False)
    password = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.title


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, related_name='questions', on_delete=models.CASCADE)
    text = models.TextField()
    points = models.FloatField(default=1.0)
    QUESTION_TYPE_CHOICES = [
        ('mcq', 'Multiple Choice'),
        ('tf', 'True/False'),
        ('ident', 'Identification'),
        ('essay', 'Essay'),
    ]
    qtype = models.CharField(max_length=10, choices=QUESTION_TYPE_CHOICES, default='mcq')

    def __str__(self):
        return self.text[:80]


class Choice(models.Model):
    question = models.ForeignKey(Question, related_name='choices', on_delete=models.CASCADE)
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text[:60]


class StudentAnswer(models.Model):
    student = models.ForeignKey(User, related_name='answers', on_delete=models.CASCADE)
    question = models.ForeignKey(Question, related_name='student_answers', on_delete=models.CASCADE)
    selected_choice = models.ForeignKey(Choice, null=True, blank=True, on_delete=models.SET_NULL)
    text_answer = models.TextField(blank=True)
    is_correct = models.BooleanField(null=True)
    obtained_points = models.FloatField(default=0.0)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'question')


class Result(models.Model):
    student = models.ForeignKey(User, related_name='results', on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, related_name='results', on_delete=models.CASCADE)
    total_score = models.FloatField(default=0.0)
    max_score = models.FloatField(default=0.0)
    passed = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'quiz')