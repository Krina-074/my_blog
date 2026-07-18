# blog/signals.py
import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import BlogPost
from .notifications import send_notification  # Import the notification function

logger = logging.getLogger('blog')
@receiver(post_save, sender=BlogPost)
def blog_post_published(sender, instance, created, **kwargs):
    if created:
        # print(sender,receiver,instance,kwargs)
        logger.info(f'New blog post created: {instance.title}')
        send_notification(instance)