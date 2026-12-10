from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tests/', include('testhub.urls')),   # пункт 1: include() за адресою /tests/
]
