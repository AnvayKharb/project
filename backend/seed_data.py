"""
Seed script to populate the database with sample shoe data
Run this script to add initial shoe products to the database
"""

from database import db
from models.shoe import Shoe
from datetime import datetime

def seed_shoes():
    """Add sample shoes to the database"""
    
    # Clear existing shoes
    db.shoes.delete_many({})
    
    sample_shoes = [
        {
            'name': 'Nike Air Zoom Pegasus 40',
            'brand': 'Nike',
            'category': 'Running Shoes',
            'price': 89.99,
            'sizes': [7, 8, 9, 10, 11],
            'description': 'Lightweight running shoes with responsive cushioning for your daily runs.',
            'imageUrl': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500',
            'stock': 25
        },
        {
            'name': 'Adidas Ultraboost 22',
            'brand': 'Adidas',
            'category': 'Sports Shoes',
            'price': 135.99,
            'sizes': [5, 6, 7, 8, 9],
            'description': 'Premium comfort with energy-return boost midsole for women athletes.',
            'imageUrl': 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=500',
            'stock': 18
        },
        {
            'name': 'Puma Smash v2',
            'brand': 'Puma',
            'category': 'Casual Shoes',
            'price': 27.99,
            'sizes': [6, 7, 8, 9, 10],
            'description': 'Classic casual sneakers for everyday wear. Unisex design.',
            'imageUrl': 'https://images.unsplash.com/photo-1603808033192-082d6919d3e1?w=500',
            'stock': 40
        },
        {
            'name': 'Woodland Leather Boots',
            'brand': 'Woodland',
            'category': 'Boots',
            'price': 71.24,
            'sizes': [7, 8, 9, 10],
            'description': 'Durable leather boots for rugged outdoor use.',
            'imageUrl': 'https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=500',
            'stock': 12
        },
        {
            'name': 'Skechers Go Walk 6',
            'brand': 'Skechers',
            'category': 'Walking Shoes',
            'price': 52.79,
            'sizes': [5, 6, 7, 8],
            'description': 'Comfortable walking shoes with breathable mesh for women.',
            'imageUrl': 'https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=500',
            'stock': 22
        },
        {
            'name': 'Nike Air Max 270',
            'brand': 'Nike',
            'category': 'Sports',
            'price': 129.99,
            'sizes': [7, 8, 9, 10, 11, 12],
            'description': 'The Nike Air Max 270 delivers visible cushioning under every step.',
            'imageUrl': 'https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=500',
            'stock': 50
        },
        {
            'name': 'Converse Chuck Taylor All Star',
            'brand': 'Converse',
            'category': 'Casual',
            'price': 59.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12, 13],
            'description': 'The iconic Chuck Taylor All Star sneaker with a timeless design.',
            'imageUrl': 'https://images.unsplash.com/photo-1607522370275-f14206abe5d3?w=500',
            'stock': 100
        },
        {
            'name': 'Vans Old Skool',
            'brand': 'Vans',
            'category': 'Casual',
            'price': 69.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The Vans Old Skool with iconic side stripe.',
            'imageUrl': 'https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=500',
            'stock': 75
        },
        {
            'name': 'Jordan 1 Retro High',
            'brand': 'Nike',
            'category': 'Sneakers',
            'price': 169.99,
            'sizes': [7, 8, 9, 10, 11, 12, 13],
            'description': 'The Air Jordan 1 Retro High remakes the classic sneaker.',
            'imageUrl': 'https://images.unsplash.com/photo-1556906781-9a412961c28c?w=500',
            'stock': 25
        },
        {
            'name': 'New Balance 574',
            'brand': 'New Balance',
            'category': 'Sneakers',
            'price': 84.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The 574 is New Balance\'s most iconic sneaker.',
            'imageUrl': 'https://images.unsplash.com/photo-1539185441755-769473a23570?w=500',
            'stock': 60
        },
        {
            'name': 'Timberland 6-Inch Boot',
            'brand': 'Timberland',
            'category': 'Boots',
            'price': 199.99,
            'sizes': [7, 8, 9, 10, 11, 12, 13],
            'description': 'Premium waterproof leather boots with padded collar.',
            'imageUrl': 'https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=500',
            'stock': 45
        },
        {
            'name': 'Dr. Martens 1460',
            'brand': 'Dr. Martens',
            'category': 'Boots',
            'price': 159.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The 1460 is the original Dr. Martens boot.',
            'imageUrl': 'https://images.unsplash.com/photo-1586525198428-225f6f12cff5?w=500',
            'stock': 55
        }
    ]
    
    print("🌱 Seeding database with sample shoes...")
    
    inserted_count = 0
    for shoe_data in sample_shoes:
        try:
            shoe = Shoe.create(
                name=shoe_data['name'],
                brand=shoe_data['brand'],
                category=shoe_data['category'],
                price=shoe_data['price'],
                sizes=shoe_data['sizes'],
                description=shoe_data['description'],
                image_url=shoe_data['imageUrl'],
                stock=shoe_data['stock']
            )
            print(f"✅ Added: {shoe_data['name']} ({shoe_data['brand']})")
            inserted_count += 1
        except Exception as e:
            print(f"❌ Error adding {shoe_data['name']}: {str(e)}")
    
    print(f"\n🎉 Successfully added {inserted_count} shoes to the database!")

if __name__ == '__main__':
    seed_shoes()
