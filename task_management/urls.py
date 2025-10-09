from django.contrib import admin
from django.urls import path,include
from task_management.views import home

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('',home),
    path('Tasks/',include('Tasks.urls')),
    path('Users/',include('Users.urls'))
]
