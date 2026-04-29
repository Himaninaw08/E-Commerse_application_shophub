import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.products.models import Category, Product
from apps.users.models import User

def create_sample_data():
    print("Creating sample data...")
    
    # Create categories
    electronics = Category.objects.create(name='Electronics', description='Electronic devices and gadgets')
    clothing = Category.objects.create(name='Clothing', description='Fashion and apparel')
    books = Category.objects.create(name='Books', description='Books and educational materials')
    
    print("Categories created successfully!")
    
    # Create sample products
    products = [
        {
            'name': 'Laptop Pro 15"',
            'description': 'High-performance laptop with 16GB RAM and 512GB SSD',
            'price': 1299.99,
            'stock': 50,
            'category': electronics,
            'image': 'https://example.com/laptop.jpg'
        },
        {
            'name': 'Wireless Headphones',
            'description': 'Premium noise-cancelling wireless headphones',
            'price': 199.99,
            'stock': 100,
            'category': electronics,
            'image': 'https://example.com/headphones.jpg'
        },
        {
            'name': 'Smart Watch',
            'description': 'Fitness tracker with heart rate monitor',
            'price': 299.99,
            'stock': 75,
            'category': electronics,
            'image': 'https://example.com/watch.jpg'
        },
        {
            'name': 'Cotton T-Shirt',
            'description': 'Comfortable 100% cotton t-shirt',
            'price': 19.99,
            'stock': 200,
            'category': clothing,
            'image': 'https://example.com/tshirt.jpg'
        },
        {
            'name': 'Denim Jeans',
            'description': 'Classic fit denim jeans',
            'price': 49.99,
            'stock': 150,
            'category': clothing,
            'image': 'https://example.com/jeans.jpg'
        },
        {
            'name': 'Programming Book',
            'description': 'Learn Python programming from scratch',
            'price': 39.99,
            'stock': 80,
            'category': books,
            'image': 'https://example.com/book.jpg'
        },
        {
            'name': 'Science Fiction Novel',
            'description': 'Best-selling science fiction adventure',
            'price': 14.99,
            'stock': 120,
            'category': books,
            'image': 'https://example.com/novel.jpg'
        },
        {
            'name': 'Smartphone',
            'description': 'Latest smartphone with 5G connectivity',
            'price': 899.99,
            'stock': 60,
            'category': electronics,
            'image': 'https://example.com/phone.jpg'
        },
    ]
    
    for product_data in products:
        Product.objects.create(**product_data)
    
    print(f"Created {len(products)} products successfully!")
    
    # Create a sample regular user
    try:
        user = User.objects.create_user(
            email='user@example.com',
            first_name='John',
            last_name='Doe',
            password='user123'
        )
        print("Sample user created: user@example.com / user123")
    except Exception as e:
        print(f"User already exists or error: {e}")
    
    print("\nSample data creation completed!")
    print("\nLogin credentials:")
    print("Admin: admin@ecommerce.com / admin123")
    print("User:  user@example.com / user123")

if __name__ == '__main__':
    create_sample_data()
