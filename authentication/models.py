from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# Currency choices for all countries
CURRENCY_CHOICES = [
    ("INR", "₹ Indian Rupee (INR)"),
    ("USD", "$ US Dollar (USD)"),
    ("EUR", "€ Euro (EUR)"),
    ("GBP", "£ British Pound (GBP)"),
    ("JPY", "¥ Japanese Yen (JPY)"),
    ("AUD", "$ Australian Dollar (AUD)"),
    ("CAD", "$ Canadian Dollar (CAD)"),
    ("SGD", "$ Singapore Dollar (SGD)"),
    ("HKD", "$ Hong Kong Dollar (HKD)"),
    ("CNY", "¥ Chinese Yuan (CNY)"),
    ("KRW", "₩ South Korean Won (KRW)"),
    ("BRL", "R$ Brazilian Real (BRL)"),
    ("MXN", "$ Mexican Peso (MXN)"),
    ("ZAR", "R South African Rand (ZAR)"),
    ("SEK", "kr Swedish Krona (SEK)"),
    ("NOK", "kr Norwegian Krone (NOK)"),
    ("CHF", "CHF Swiss Franc (CHF)"),
    ("NZD", "$ New Zealand Dollar (NZD)"),
    ("MYR", "RM Malaysian Ringgit (MYR)"),
    ("PHP", "₱ Philippine Peso (PHP)"),
    ("THB", "฿ Thai Baht (THB)"),
    ("IDR", "Rp Indonesian Rupiah (IDR)"),
    ("VND", "₫ Vietnamese Dong (VND)"),
    ("PKR", "₨ Pakistani Rupee (PKR)"),
]


class UserProfile(models.Model):
    """Extended user profile with currency preference"""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    currency = models.CharField(
        max_length=3,
        choices=CURRENCY_CHOICES,
        default="INR",
        help_text="Preferred currency for expense tracking",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "User Profiles"

    def __str__(self):
        return f"{self.user.username}'s Profile"


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create user profile and default categories for new users"""
    if created:
        # Create user profile with default currency (INR)
        UserProfile.objects.create(user=instance, currency="INR")

        # Create default categories
        from expenses.models import Category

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
            Category.objects.create(user=instance, name=cat_name)
