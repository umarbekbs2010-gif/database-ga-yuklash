from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def salom(request):
    return HttpResponse(" O'zbekiston Respublikasi Surxondaryo viloyati Termiz shahar")



def oquvchilr(request):
    context = {}
    return render(request, 'ari.html', context)




def odamiylik(request):
    context = {}
    return render(request, 'personal.html', context)



def ii(request):
    context = {}
    return render(request,'qwer.html', context )
