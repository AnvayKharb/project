"""
Seed script to populate the database with sample shoe data
Run this script to add initial shoe products to the database
"""

from database import db
from models.shoe import Shoe
from datetime import datetime

def seed_shoes():
    """Add sample shoes to the database"""
    
    # Clear existing shoes (optional - comment out if you want to keep existing data)
    # db.shoes.delete_many({})
    
    sample_shoes = [
        {
            'name': 'Nike Air Max 270',
            'brand': 'Nike',
            'category': 'Sports',
            'price': 129.99,
            'sizes': [7, 8, 9, 10, 11, 12],
            'description': 'The Nike Air Max 270 delivers visible cushioning under every step. The design is inspired by two icons of big Air: the Air Max 180 and Air Max 93.',
            'imageUrl': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500',
            'stock': 50
        },
        {
            'name': 'Adidas Ultraboost 22',
            'brand': 'Adidas',
            'category': 'Sports',
            'price': 189.99,
            'sizes': [7, 8, 9, 10, 11, 12],
            'description': 'Made with a seamless FORGEDKNIT upper for a foot-hugging fit. BOOST cushioning delivers incredible energy return with every step.',
            'imageUrl': 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=500',
            'stock': 35
        },
        {
            'name': 'Converse Chuck Taylor All Star',
            'brand': 'Converse',
            'category': 'Casual',
            'price': 59.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12, 13],
            'description': 'The iconic Chuck Taylor All Star sneaker with a timeless design that never goes out of style.',
            'imageUrl': 'https://images.unsplash.com/photo-1607522370275-f14206abe5d3?w=500',
            'stock': 100
        },
        {
            'name': 'Vans Old Skool',
            'brand': 'Vans',
            'category': 'Casual',
            'price': 69.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The Vans Old Skool, iconic side stripe. Low top lace-up with durable suede and canvas upper.',
            'imageUrl': 'https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=500',
            'stock': 75
        },
        {
            'name': 'Cole Haan Oxford',
            'brand': 'Cole Haan',
            'category': 'Formal',
            'price': 149.99,
            'sizes': [7, 8, 9, 10, 11, 12],
            'description': 'Premium leather oxford dress shoes perfect for formal occasions and business meetings.',
            'imageUrl': 'https://images.unsplash.com/photo-1533867617858-e7b97e060509?w=500',
            'stock': 40
        },
        {
            'name': 'Johnston & Murphy Derby',
            'brand': 'Johnston & Murphy',
            'category': 'Formal',
            'price': 179.99,
            'sizes': [7, 8, 9, 10, 11, 12],
            'description': 'Handcrafted leather derby shoes with superior comfort and classic styling.',
            'imageUrl': 'https://images.unsplash.com/photo-1614252369475-531eba835eb1?w=500',
            'stock': 30
        },
        {
            'name': 'Jordan 1 Retro High',
            'brand': 'Nike',
            'category': 'Sneakers',
            'price': 169.99,
            'sizes': [7, 8, 9, 10, 11, 12, 13],
            'description': 'The Air Jordan 1 Retro High remakes the classic sneaker, giving you court-ready style.',
            'imageUrl': 'https://images.unsplash.com/photo-1556906781-9a412961c28c?w=500',
            'stock': 25
        },
        {
            'name': 'New Balance 574',
            'brand': 'New Balance',
            'category': 'Sneakers',
            'price': 84.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The 574 is New Balance\'s most iconic sneaker. The 574 is a clean and classic die cut design.',
            'imageUrl': 'https://images.unsplash.com/photo-1539185441755-769473a23570?w=500',
            'stock': 60
        },
        {
            'name': 'Timberland 6-Inch Boot',
            'brand': 'Timberland',
            'category': 'Boots',
            'price': 199.99,
            'sizes': [7, 8, 9, 10, 11, 12, 13],
            'description': 'Premium waterproof leather boots with padded collar for comfort around the ankle.',
            'imageUrl': 'https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=500',
            'stock': 45
        },
        {
            'name': 'Dr. Martens 1460',
            'brand': 'Dr. Martens',
            'category': 'Boots',
            'price': 159.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The 1460 is the original Dr. Martens boot. 8-eye classic with grooved edges and yellow stitching.',
            'imageUrl': 'https://images.unsplash.com/photo-1586525198428-225f6f12cff5?w=500',
            'stock': 55
        },
        {
            'name': 'Puma Suede Classic',
            'brand': 'Puma',
            'category': 'Casual',
            'price': 74.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'The Puma Suede hit the scene in 1968 and has been changing the game ever since.',
            'imageUrl': 'https://images.unsplash.com/photo-1603808033192-082d6919d3e1?w=500',
            'stock': 70
        },
        {
            'name': 'Reebok Club C 85',
            'brand': 'Reebok',
            'category': 'Casual',
            'price': 79.99,
            'sizes': [6, 7, 8, 9, 10, 11, 12],
            'description': 'A classic tennis-inspired sneaker with a clean, minimalist design.',
            'imageUrl': 'https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=500',
            'stock': 65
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
