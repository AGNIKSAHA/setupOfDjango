from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Django setup successful")


# Create your views here.
def say_hello(request):
    return HttpResponse('hello World')