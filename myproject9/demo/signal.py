from django.db.models.signals import pre_save , post_save 

from django.dispatch import receiver

from .models import Blog

@receiver(pre_save , sender=Blog)
def before_blog_save(sender , instance , **kwargs):
    print("Before saving the blog: ", instance.title)

@receiver(post_save , sender=Blog)
def after_blog_save(sender , instance , created , **kwargs):
    if created:
        print("A new blog has been created: ", instance.title)
    else:
        print("The blog has been updated: ", instance.title)