from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse("Virat Kohli is the captain of RCB")
def vice_captain(request):
    return HttpResponse("AB de Villiers is the vice-captain of RCB")