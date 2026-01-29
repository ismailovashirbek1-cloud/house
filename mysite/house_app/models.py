from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):

     RoleChoices = (
         ('admin', 'admin'),
         ('seller', 'seller'),
         ('buyer', 'buyer'))

     phone_number = PhoneNumberField(max_length=40, null=True, blank=True)
     role = models.CharField(max_length=30, choices=RoleChoices, default='buyer')
     LanguageChoices = (
         ('ru', 'ru'),
         ('en', 'en'),
         ('ky', 'ky')
     )
     preferred_language = models.CharField(max_length=50,
                                           choices=LanguageChoices, default='ru')

     def __str__(self):
         return f'{self.role}, {self.preferred_language}'


class Property(models.Model):
    PropertyTypeChoices = (
    ('house', 'Дом'),
    ('apartment', 'Квартира'),
    ('land', 'Участок')
    )

    tittle = models.CharField(max_length=50)
    description = models.TextField(null=True, blank=True)
    property_type = models.CharField(max_length=40, choices=PropertyTypeChoices)
    region = models.CharField(max_length=90)
    city = models.CharField(max_length=50)
    district = models.CharField(max_length=60)
    address = models.CharField(max_length=100)
    area = models.TextField()
    price = models.PositiveSmallIntegerField()
    rooms = models.PositiveIntegerField()
    floor = models.PositiveIntegerField()
    total_floors = models.PositiveIntegerField()
    created_date = models.DateTimeField(auto_now_add=True)

    ConditionChoices = (
        ('new', 'Новый'),
        ('good', 'хорошая'),
        ('needs_repair', 'Требует ремонта')
    )

    condition = models.CharField(max_length=70, choices=ConditionChoices)
    images = models.ImageField(upload_to='property_images', null=True, blank=True)
    documents = models.FileField(upload_to='property_images', null=True, blank=True)
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.tittle}, {self.property_type}, {self.region}, {self.city}, {self.district}, {self.address}'


class Review(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='written_reviews')
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='received_reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment
