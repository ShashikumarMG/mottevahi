# serializers.py
from rest_framework import serializers
from .models import TableData

class TableDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = TableData
        fields = '__all__'
