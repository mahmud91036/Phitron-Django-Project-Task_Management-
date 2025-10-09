from django.urls import path
from Tasks.views import all_tasks
urlpatterns=[
    path('',all_tasks)
]