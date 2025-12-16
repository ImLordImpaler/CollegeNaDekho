from django.db import models

# Create your models here.
class SiteStat(models.Model):
    name = models.CharField(max_length=50)
    value = models.IntegerField(default=0)