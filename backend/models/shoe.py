from bson import ObjectId
from datetime import datetime
from database import db

class Shoe:
    """Shoe model for product management"""
    
    @staticmethod
    def create(name, brand, category, price, sizes, description, image_url, stock):
        """Create a new shoe product"""
        shoe_data = {
            'name': name,
            'brand': brand,
            'category': category,
            'price': float(price),
            'sizes': sizes,  # List of available sizes
            'description': description,
            'imageUrl': image_url,
            'stock': int(stock),
            'createdAt': datetime.utcnow(),
            'updatedAt': datetime.utcnow()
        }
        
        result = db.shoes.insert_one(shoe_data)
        shoe_data['_id'] = result.inserted_id
        return shoe_data
    
    @staticmethod
    def find_all():
        """Get all shoes"""
        return list(db.shoes.find())
    
    @staticmethod
    def find_by_id(shoe_id):
        """Find shoe by ID"""
        return db.shoes.find_one({'_id': ObjectId(shoe_id)})
    
    @staticmethod
    def find_by_category(category):
        """Find shoes by category"""
        return list(db.shoes.find({'category': category}))
    
    @staticmethod
    def search(query):
        """Search shoes by name or brand"""
        regex_pattern = {'$regex': query, '$options': 'i'}
        return list(db.shoes.find({
            '$or': [
                {'name': regex_pattern},
                {'brand': regex_pattern}
            ]
        }))
    
    @staticmethod
    def update(shoe_id, update_data):
        """Update shoe details"""
        update_data['updatedAt'] = datetime.utcnow()
        result = db.shoes.update_one(
            {'_id': ObjectId(shoe_id)},
            {'$set': update_data}
        )
        return result.modified_count > 0
    
    @staticmethod
    def delete(shoe_id):
        """Delete a shoe"""
        result = db.shoes.delete_one({'_id': ObjectId(shoe_id)})
        return result.deleted_count > 0
    
    @staticmethod
    def to_dict(shoe):
        """Convert shoe document to dictionary"""
        if not shoe:
            return None
        return {
            'id': str(shoe['_id']),
            'name': shoe['name'],
            'brand': shoe['brand'],
            'category': shoe['category'],
            'price': shoe['price'],
            'sizes': shoe['sizes'],
            'description': shoe['description'],
            'imageUrl': shoe['imageUrl'],
            'stock': shoe['stock'],
            'createdAt': shoe['createdAt'].isoformat() if shoe.get('createdAt') else None,
            'updatedAt': shoe['updatedAt'].isoformat() if shoe.get('updatedAt') else None
        }
