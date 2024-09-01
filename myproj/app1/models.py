from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Card(models.Model):
    '''
    This model has three fields (or columns): color, price, created_at.
    The created_at field store the current date and time when a new card is created.
    Django also adds a hidden id field as a primary key for this model.
    '''
    color = models.CharField(max_length=15)
    price = models.FloatField(default=10.0)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)