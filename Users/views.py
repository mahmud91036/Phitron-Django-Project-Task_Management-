from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def all_users(response):
    return HttpResponse("Welcome to the All userser page form Users")