from django.urls import path
from Users.views import all_users

urlpatterns =[
    path('',all_users)
]