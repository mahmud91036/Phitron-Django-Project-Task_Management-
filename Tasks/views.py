from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def all_tasks(response):
    return HttpResponse('Welcome to the Home of Task Managemant')
def show_task(response,id):
    print('id-->' ,id)
    print('id type -->',type(id))
    return HttpResponse(f'<h1>Show Task Page The id is {id}</h1>')