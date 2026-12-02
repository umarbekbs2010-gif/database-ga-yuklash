from django.urls import path
from .views import asosiy, cars_view, kitoblar_view

urlpatterns = [
    path('', asosiy, name='asosiy'),
    path('cars/', cars_view, name='cars'),
    path('kitoblar/', kitoblar_view, name='kitoblar'),
]