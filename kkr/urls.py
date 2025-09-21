from django.urls import path
from kkr.views import *
app_name='kkr'
urlpatterns=[path('captain/',captain,name='captain'),
             path('vicecaptain/',vicecaptain,name='vicecaptain'),]