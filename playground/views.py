from django.shortcuts import render
from django.http import HttpResponse


def calculate():
    x = 1
    y = 2
    
    return x

# Create your views here.
def greetings(request):
    x = calculate()
    return HttpResponse("Hello, world. Im a greeting you")