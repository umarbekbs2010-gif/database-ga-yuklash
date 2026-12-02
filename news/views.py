from django.shortcuts import render
from .models import Car, Kitob

def asosiy(request):
    return render(request, 'asosiy.html')

def cars_view(request):
    cars = Car.objects.all()
    return render(request, 'cars.html', {'cars': cars})

def kitoblar_view(request):
    kitoblar = Kitob.objects.all()
    return render(request, 'kitoblar.html', {'kitoblar': kitoblar})