
from django.db import models
from django.contrib.auth.models import User


class Clothing(models.Model):

    CATEGORY_CHOICES = [
        ('Top', 'Top'),
        ('Bottom', 'Bottom'),
        ('Dress', 'Dress'),
        ('Footwear', 'Footwear'),
        ('Accessories', 'Accessories'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='clothes'
    )

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    color = models.CharField(max_length=50)

    occasion = models.CharField(max_length=100)

    image = models.ImageField(
        upload_to='clothes/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Favourite(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favourites'
    )

    clothing = models.ForeignKey(
        Clothing,
        on_delete=models.CASCADE,
        related_name='favourites'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'clothing'],
                name='unique_user_clothing_favourite'
            )
        ]

    def __str__(self):
        return self.clothing.name
