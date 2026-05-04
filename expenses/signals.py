from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Category


@receiver(post_save, sender=User)
def create_default_categories(sender, instance, created, **kwargs):
    """Create default categories for new users only if they don't exist"""
    if created:
        default_categories = [
            "Food",
            "Transportation",
            "Shopping",
            "Bills",
            "Entertainment",
            "Healthcare",
            "Education",
            "Other",
        ]
        for cat_name in default_categories:
            # Use get_or_create to avoid duplicates
            Category.objects.get_or_create(
                user=instance, name=cat_name, defaults={"name": cat_name}
            )
