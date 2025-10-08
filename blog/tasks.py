from celery import shared_task
from django.core.mail import BadHeaderError, send_mail


@shared_task
def send_post_created_email(username, email, post_title):

    try:
        subject = 'New Post Created!'
        message = f'Hi {username}, your post "{post_title}" has been published!'
        from_email = 'no-reply@blog.com'
        recipient_list = [email]

        send_mail(subject=subject, message=message, from_email=from_email, recipient_list=recipient_list, fail_silently=False)

    except BadHeaderError as error:
        print(error)

