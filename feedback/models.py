from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    category_name=models.CharField(max_length=50)

    def __str__(self):
        return self.category_name

class Feedback(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)

    category=models.ForeignKey(Category, on_delete=models.CASCADE)

    product=models.CharField(max_length=200)
    description=models.TextField()
    rating=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product