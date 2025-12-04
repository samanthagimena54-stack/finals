from django.contrib import admin
from .models import Course, Quiz, Question, Choice, StudentAnswer, Result


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1


class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]


admin.site.register(Course)
admin.site.register(Quiz)
admin.site.register(Question, QuestionAdmin)
admin.site.register(StudentAnswer)
admin.site.register(Result)
# admin.site.register(Student)
# admin.site.register(Instructor)
# admin.site.register(Exam)
# admin.site.register(ExamResult)
