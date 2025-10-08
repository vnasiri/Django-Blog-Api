from django.contrib import admin
from django.utils.html import format_html
from .models import Post, Author, Comment, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'author_id', 'title', 'published_date']
    prepopulated_fields = {
        'slug': ['title']
    }

    class Media:
        css = {
            'all': ['blog/styles.css']
        }
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id', 'user_id', 'username', 'phone_number', 'birth_date', 'membership']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'post_id', 'created_at']
