from django.shortcuts import render
from django.http import HttpResponse

def home(response):
    return HttpResponse('<h1>Welcome to the Home page of Task Management!</h1>')