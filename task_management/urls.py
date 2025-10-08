from django.contrib import admin
from django.urls import path
from Tasks.views import home
from Users.views import all_users

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home),
    path('all_users/',all_users)
]
