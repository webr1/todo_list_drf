from pyexpat import model
from rest_framework import serializers
from .models import ToDoList

class ToDoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ToDoList
        fields = ["id","title","description","is_complated","created_at","updated_at"]
        read_only_fields = ["id","created_at","updated_at"]
        
