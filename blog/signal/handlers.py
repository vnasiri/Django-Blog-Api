from django.conf import settings
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from ..models import Author, Post
from ..tasks import send_post_created_email

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile_for_new_user(sender, **kwargs):
    if kwargs['created']:
        Author.objects.create(user=kwargs['instance'])


@receiver(post_save, sender=Post)
def notify_post_created(sender, instance, **kwargs):
    if kwargs['created']:
        send_post_created_email.delay_on_commit(
            username=instance.author.user.username,
            email=instance.author.user.email,
            post_title=instance.title
        )
