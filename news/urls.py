from django.urls import path
from . import views

urlpatterns = [
    path('', views.asosiy, name='asosiy'),
    path('cars/', views.cars_view, name='cars'),
    path('kitoblar/', views.kitoblar_view, name='kitoblar'),
]