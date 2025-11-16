from rest_framework import serializers
from .models import Account


class RegistarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = '__all__'
        
    def create(self, validated_data):
        user = Account.objects.create(
            first_name = validated_data['first_name'],
            last_name =validated_data['last_name'],
            phone = validated_data['phone'],
            address = validated_data['address'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user

        