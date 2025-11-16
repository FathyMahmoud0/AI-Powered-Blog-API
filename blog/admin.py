from django.contrib import admin
from .models import Post,Comment
# Register your models here.


class PostAdmin(admin.ModelAdmin):
    list_display = ('author','title' , 'content' , 'created_at')
    list_display_links = ('author' , 'title')
    # filter_horizontal = ['title' , 'created_at']
    search_fields = ('title',)
    list_filter = ('author', 'created_at') 
    
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user','post' , 'content' , 'created_at')
    list_display_links = ('user' , 'content')
    search_fields = ('user',)
    list_filter = ('user', 'created_at') 


admin.site.register(Post ,PostAdmin)
admin.site.register(Comment ,CommentAdmin )