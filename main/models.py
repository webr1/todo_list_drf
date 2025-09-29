import re
from turtle import mode, update
from django.db import models

# Create your models here.

class ToDoList(models.Model):

    title = models.CharField(max_length=150,blank=True,null=True)
    description = models.CharField(max_length=500,blank=True, null=True)
    is_complated = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at"]
    
    def __str__(self):
        return self.title
    
    