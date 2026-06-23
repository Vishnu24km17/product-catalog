from django.db import models

class Product(models.Model):
    CATEGORIES = [
        ('Electronics', 'Electronics'),
        ('Clothing', 'Clothing'),
        ('Books', 'Books'),
        ('Home & Garden', 'Home & Garden'),
        ('Sports', 'Sports'),
        ('Toys', 'Toys'),
        ('Automotive', 'Automotive'),
        ('Health', 'Health'),
        ('Beauty', 'Beauty'),
        ('Food', 'Food'),
    ]
    
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=CATEGORIES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-id']  # Order by ID descending (newest first)
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['-id']),
        ]
    
    def __str__(self):
        return self.name