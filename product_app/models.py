from django.db import models

# Create your models here.
class Product(models.Model):
    CATEGORY_CHOICES = [('ELECTRONICS', 'Electronics'),
                        ('GROCERIES', 'Groceries'),
                        ('CLOTHING', 'Clothing'),
                        ('STATIONERY', 'Stationery'),
                        ('FURNITURE', 'Furniture'), ]
    product_name=models.CharField(max_length=100)
    sku=models.CharField(max_length=100,unique=True)
    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    description=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    quality=models.PositiveIntegerField()
    supplier_name=models.CharField(max_length=50)
    is_valid=models.BooleanField(default=True)
    create_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.product_name