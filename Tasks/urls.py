from django.urls import path
from Tasks.views import all_tasks,show_task
urlpatterns=[
    path('',all_tasks),
    path('show_task/<int:id>',show_task)
]