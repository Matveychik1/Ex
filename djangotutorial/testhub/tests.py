from django.test import TestCase
from django.urls import reverse
from .models import Test, Question, AnswerOption


class TestHubTests(TestCase):
    def setUp(self):
        self.t = Test.objects.create(title='Python', time_limit=10)
        q = Question.objects.create(test=self.t, text='Q1')
        AnswerOption.objects.create(question=q, text='A')

    def test_list(self):
        r = self.client.get(reverse('testhub:list'))
        self.assertContains(r, 'Python')
        self.assertEqual(r.context['page_obj'][0].questions_count, 1)

    def test_detail(self):
        r = self.client.get(reverse('testhub:detail', args=[self.t.id]))
        self.assertContains(r, 'type="radio"')

    def test_404(self):
        r = self.client.get(reverse('testhub:detail', args=[9999]))
        self.assertEqual(r.status_code, 404)

    def test_search(self):
        r = self.client.get(reverse('testhub:list'), {'q': 'pyth'})
        self.assertContains(r, 'Python')
