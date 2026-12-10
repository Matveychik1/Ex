from django.core.management.base import BaseCommand
from testhub.models import Test, Question, AnswerOption

DATA = [
    ('Основи Python', 'Базові питання про Python.', 20, [
        ('Який тип даних незмінний?', [('list', False), ('tuple', True), ('dict', False)]),
        ('Як оголосити функцію?', [('def', True), ('func', False), ('function', False)]),
    ]),
    ('Django ORM', 'Запити, зв’язки, оптимізація.', 30, [
        ('Що робить select_related?', [('JOIN у SQL', True), ('Окремий запит', False)]),
        ('Що повертає filter()?', [('QuerySet', True), ('Список', False), ('Об’єкт', False)]),
        ('Як порахувати пов’язані об’єкти?', [('annotate(Count())', True), ('len()', False)]),
    ]),
    ('HTML', 'Розмітка сторінок.', 15, [
        ('Тег для посилання?', [('<a>', True), ('<link>', False), ('<href>', False)]),
    ]),
    ('CSS', 'Стилі.', 15, [('Властивість кольору тексту?', [('color', True), ('font-color', False)])]),
    ('JavaScript', 'Основи JS.', 25, [('Оголошення константи?', [('const', True), ('let', False)])]),
    ('SQL', 'Бази даних.', 30, [('Команда вибірки?', [('SELECT', True), ('GET', False)])]),
    ('Git', 'Контроль версій.', 10, [('Створити гілку?', [('git branch', True), ('git make', False)])]),
]


class Command(BaseCommand):
    help = 'Заповнює базу тестовими даними'

    def handle(self, *args, **options):
        AnswerOption.objects.all().delete()
        Question.objects.all().delete()
        Test.objects.all().delete()
        for title, desc, limit, questions in DATA:
            test = Test.objects.create(title=title, description=desc, time_limit=limit)
            for i, (q_text, options) in enumerate(questions, 1):
                q = Question.objects.create(test=test, text=q_text, order=i)
                for o_text, correct in options:
                    AnswerOption.objects.create(question=q, text=o_text, is_correct=correct)
        self.stdout.write(self.style.SUCCESS(f'Створено {len(DATA)} тестів'))
