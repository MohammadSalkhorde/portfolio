from django.contrib import admin
from .models import *

@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display=['title','link']
    
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display=['author','title','slug','created_at','updated_at','published','views']
    
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display=['first_name','last_name','slug','email','website']