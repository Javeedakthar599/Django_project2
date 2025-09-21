from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse("gambhir is the captain of Kkr")
def vicecaptain(request):
    return HttpResponse("rinku singh is the vice-captain of Kkr")