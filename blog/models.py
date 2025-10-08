from django.db import models
from django.conf import settings
from django.contrib import admin
from .validators import validate_file_size

class Category(models.Model):
    name = models.CharField(max_length=101, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Post(models.Model):
    class PostStatus(models.TextChoices):
        DRAFT = 'D', 'Draft'
        PUBLISHED = 'P', 'Published'
        FAILED = 'F', 'Failed'

    author = models.ForeignKey('Author', related_name='posts', on_delete=models.PROTECT)
    title = models.TextField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    category = models.ForeignKey(Category, related_name='posts', on_delete=models.CASCADE)
    published_date = models.DateTimeField(auto_now_add=True,blank=True, null=True)
    last_modified = models.DateTimeField(auto_now=True)
    status = models.CharField(choices=PostStatus.choices, max_length=1, default=PostStatus.DRAFT)
    summary = models.TextField(max_length=500)
    like_count = models.PositiveIntegerField(default=0)
    content = models.TextField()
    image = models.ImageField(upload_to='blog/images/', null=True, blank=True, validators=[validate_file_size])

    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'

    def __str__(self):
        return f"{self.title} Created by '{self.author.user.username}' On ({self.published_date})"
    
class Author(models.Model):
    class Membership(models.TextChoices):
        GOLD = 'G', 'Gold'
        SILVER = 'S', 'Silver'
        BRONZE = 'B', 'Bronze'

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    membership = models.CharField(choices=Membership.choices, max_length=1, default=Membership.BRONZE)
    
    class Meta:
        ordering = ['user__first_name']
        verbose_name = "Author"
        verbose_name_plural = "Authors"

    def __str__(self):
        return f"{self.user.username}"
    
    @admin.display(ordering=['user__username'])
    def username(self):
        return self.user.username

class Comment(models.Model):
    user = models.ForeignKey(Author, related_name='comments' , on_delete=models.CASCADE)
    post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    parent = models.ForeignKey('self', related_name='replies', on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'

    def __str__(self):
        return f'Comment by {self.user.user.username} {self.content}'

