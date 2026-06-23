from django.core.management.base import BaseCommand
from products.models import Product
import random
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Seed 200,000 products into the database'

    def handle(self, *args, **kwargs):
        self.stdout.write('🚀 Starting product generation...')
        
        categories = ['Electronics', 'Clothing', 'Books', 'Home & Garden', 
                     'Sports', 'Toys', 'Automotive', 'Health', 'Beauty', 'Food']
        
        total = 200000
        batch_size = 5000
        products = []
        
        self.stdout.write(f'📦 Generating {total} products...')
        
        for i in range(total):
            name = f"Product {i + 1}"
            category = random.choice(categories)
            price = round(random.uniform(0.99, 1000.99), 2)
            
            products.append(
                Product(
                    name=name,  
                    category=category,
                    price=price
                )
            )
            
            # Bulk insert in batches
            if len(products) >= batch_size:
                Product.objects.bulk_create(products)
                self.stdout.write(f'✅ Created {i + 1} products...')
                products = []
        
        # Insert remaining products
        if products:
            Product.objects.bulk_create(products)
            self.stdout.write(f'✅ Created {total} products...')
        
        self.stdout.write(self.style.SUCCESS(f'✨ Successfully created {total} products!'))