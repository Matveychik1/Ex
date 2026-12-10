from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import get_object_or_404, render

from .models import Test


def test_list(request):
    # пункт 2: кількість питань через annotate(Count('questions'))
    tests = Test.objects.annotate(questions_count=Count('questions'))

    # додатково: пошук за назвою ?q=
    q = request.GET.get('q', '').strip()
    if q:
        tests = tests.filter(title__icontains=q)

    # додатково: пагінація по 5 тестів
    paginator = Paginator(tests, 5)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'testhub/test_list.html', {'page_obj': page_obj, 'q': q})


def test_detail(request, pk):
    # пункт 3 + 4: 404 для неіснуючого id, prefetch_related питань і варіантів
    test = get_object_or_404(
        Test.objects.prefetch_related('questions__options'), pk=pk
    )
    return render(request, 'testhub/test_detail.html', {'test': test})
