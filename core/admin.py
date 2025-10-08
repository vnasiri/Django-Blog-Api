from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.contenttypes.admin import GenericTabularInline
from blog.admin import PostAdmin
from blog.models import Post
from tags.models import TaggedItem
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
   add_fieldsets = (
		(
			None,
			{
				'classes': ('wide',),

				'fields': ('id', 'username', 'usable_password', 
				'password1',  'password2', 'email', 'first_name', 
				'last_name'),
			},
		),
	)
   search_fields = ['first_name']


class TagInline(GenericTabularInline):
   autocomplete_fields = ['tag']
   model = TaggedItem
   extra = 0


class CustomPostAdmin(PostAdmin):
   inlines = [TagInline]


admin.site.unregister(Post)
admin.site.register(Post, CustomPostAdmin)