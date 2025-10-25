from django.shortcuts import render
from .models import *

def blogs(request):
    blogs=Blog.objects.all()
    return render(request,'blogs/blog_list.html',{'blogs':blogs})