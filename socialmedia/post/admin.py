from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['author', 'slug','createdAt']
    search_fields = ('slug','body')
    list_filter = ('updatedAt',)
    prepopulated_fields = {'slug':["body"]}
    # raw_id_fields = ['user']