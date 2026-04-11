from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=30)
    
    def __str__(self):
        return self.name
    
class Tags(models.Model):
    name = models.CharField(max_length=15)
    
    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=45)
    price = models.IntegerField()
    stock = models.IntegerField()
    category = models.ForeignKey(Category,on_delete=models.SET_NULL, null=True, blank=True) # 1 a muchos
    tags = models.ManyToManyField(Tags, blank=True) #muchos a muchos
    
    def __str__(self):
        return self.name
