# blog/notifications.py
import logging
from django.core.mail import send_mail
from django.conf import settings

# Create a logger for the blog app
logger = logging.getLogger('blog')

def send_notification(blog_post):
    subject = f'New Blog Post Published: {blog_post.title}'
    message = f'A new blog post has been published:\n\n{blog_post.content}'
    recipient_list = [' ']  # Replace with your recipient list

    # Send the email
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, recipient_list)

    # Log the notification to the console
    logger.info(f'Notification sent for new blog post: {blog_post.title}')