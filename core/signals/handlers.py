from django.db.models.signals import post_save, post_delete
from django.db.models import F
from django.dispatch import receiver
from likes.models import LikedItem
from blog.models import Post

@receiver(post_save, sender=LikedItem)
def update_like_count_on_create(sender, instance, created, **kwargs):
    if created:
        Post.objects.filter(id=instance.content_object.id).update(like_count=F('like_count') + 1)

@receiver(post_delete, sender=LikedItem)
def update_like_count_on_delete(sender, instance, **kwargs):
    Post.objects.filter(id=instance.content_object.id).update(like_count=F('like_count') - 1)