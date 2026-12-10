from django.db import models


class Test(models.Model):
    title = models.CharField('Назва', max_length=200)
    description = models.TextField('Опис', blank=True)
    time_limit = models.PositiveIntegerField('Ліміт часу (хв)', default=30)

    class Meta:
        ordering = ['title']
        verbose_name = 'Тест'
        verbose_name_plural = 'Тести'

    def __str__(self):
        return self.title


class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField('Текст питання')
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Питання'
        verbose_name_plural = 'Питання'

    def __str__(self):
        return self.text[:50]


class AnswerOption(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField('Варіант відповіді', max_length=300)
    is_correct = models.BooleanField('Правильний', default=False)

    class Meta:
        verbose_name = 'Варіант відповіді'
        verbose_name_plural = 'Варіанти відповідей'

    def __str__(self):
        return self.text
