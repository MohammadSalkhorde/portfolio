from django.urls import path
from .views import *

app_name='blog'
urlpatterns = [
    path('',blogs,name='blog_list')
]
