from django.db import models

class Account(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    phone = models.CharField(max_length=60)
    address = models.CharField(max_length=60)

    email = models.EmailField(max_length=60)
    password = models.CharField(max_length=30)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.first_name
