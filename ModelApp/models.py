from django.db import models
from django.shortcuts import render

# Create your models here.
class UserInfo(models.Model):
    username = models.CharField(max_length=100 , primary_key=True)
    password = models.CharField(max_length=20)
    mobileno = models.BigIntegerField(unique=True)
    Createdat = models.DateField(auto_now=True)

    class Meta:
        db_table = 'userinfo'



