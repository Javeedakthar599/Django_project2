from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse("msd is the captain of csk")
def vicecaptain(request):
    return HttpResponse("suresh raina is the vice captain of csk")
