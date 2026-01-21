from django.db import models
from django.contrib.auth.models import AbstractUser
from cities_light.models import Country


class User(AbstractUser):
    class GENDER(models.TextChoices):
        MALE = 'Erkak', 'Erkak'
        FEMALE = 'Ayol', 'Ayol'

    phone_number = models.CharField(max_length=20, blank=True, null=True)
    middle_name = models.CharField(max_length=255, blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=20, choices=GENDER.choices, blank=True, null=True)
    confirmation_code = models.CharField(max_length=6, blank=True, null=True)
    confirmed = models.BooleanField(default=False)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)
    city = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='users/', default='user.png')
