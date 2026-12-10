from django.contrib import admin
from .models import Test, Question, AnswerOption


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


class AnswerOptionInline(admin.TabularInline):
    model = AnswerOption
    extra = 2


@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ('title', 'time_limit')
    search_fields = ('title',)
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'test', 'order')
    list_filter = ('test',)
    inlines = [AnswerOptionInline]
