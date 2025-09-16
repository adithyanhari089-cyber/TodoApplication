from django.db import models
from django.contrib.auth.models import User


class Task (models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    Title=models.CharField(max_length=200)
    Description=models.TextField(blank=True,null=True)
    Completed=models.BooleanField(default=False)
    Created=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.Title



# Create your models here.
