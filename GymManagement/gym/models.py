
from django.db import models

class Person(models.Model):

    MEMBERSHIP_CHOICES = [
        ('With Trainer', 'With Trainer'),
        ('Without Trainer', 'Without Trainer'),
        ('Cardio', 'Cardio'),
    ]

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    city = models.CharField(max_length=100)

    membership = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES
    )

    def __str__(self):
        return self.name
