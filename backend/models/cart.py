from bson import ObjectId
from datetime import datetime
from database import db

class Cart:
    """Cart model for shopping cart management"""
    
    @staticmethod
    def get_cart(user_id):
        """Get user's cart"""
        cart = db.carts.find_one({'userId': ObjectId(user_id)})
        if not cart:
            # Create new cart if doesn't exist
            cart = Cart.create(user_id)
        return cart
    
    @staticmethod
    def create(user_id):
        """Create a new cart for user"""
        cart_data = {
            'userId': ObjectId(user_id),
            'items': [],
            'createdAt': datetime.utcnow(),
            'updatedAt': datetime.utcnow()
        }
        result = db.carts.insert_one(cart_data)
        cart_data['_id'] = result.inserted_id
        return cart_data
    
    @staticmethod
    def add_item(user_id, shoe_id, quantity, size):
        """Add item to cart"""
        cart = Cart.get_cart(user_id)
        
        # Check if item already exists
        item_exists = False
        for item in cart['items']:
            if str(item['shoeId']) == str(shoe_id) and item['size'] == size:
                item['quantity'] += quantity
                item_exists = True
                break
        
        if not item_exists:
            new_item = {
                '_id': ObjectId(),
                'shoeId': ObjectId(shoe_id),
                'quantity': quantity,
                'size': size,
                'addedAt': datetime.utcnow()
            }
            cart['items'].append(new_item)
        
        # Update cart
        db.carts.update_one(
            {'_id': cart['_id']},
            {
                '$set': {
                    'items': cart['items'],
                    'updatedAt': datetime.utcnow()
                }
            }
        )
        return Cart.get_cart(user_id)
    
    @staticmethod
    def update_item(user_id, cart_item_id, quantity=None, size=None):
        """Update cart item quantity or size"""
        cart = Cart.get_cart(user_id)
        
        for item in cart['items']:
            if str(item['_id']) == str(cart_item_id):
                if quantity is not None:
                    item['quantity'] = quantity
                if size is not None:
                    item['size'] = size
                break
        
        db.carts.update_one(
            {'_id': cart['_id']},
            {
                '$set': {
                    'items': cart['items'],
                    'updatedAt': datetime.utcnow()
                }
            }
        )
        return Cart.get_cart(user_id)
    
    @staticmethod
    def remove_item(user_id, cart_item_id):
        """Remove item from cart"""
        result = db.carts.update_one(
            {'userId': ObjectId(user_id)},
            {
                '$pull': {
                    'items': {'_id': ObjectId(cart_item_id)}
                },
                '$set': {
                    'updatedAt': datetime.utcnow()
                }
            }
        )
        return result.modified_count > 0
    
    @staticmethod
    def clear_cart(user_id):
        """Clear all items from cart"""
        result = db.carts.update_one(
            {'userId': ObjectId(user_id)},
            {
                '$set': {
                    'items': [],
                    'updatedAt': datetime.utcnow()
                }
            }
        )
        return result.modified_count > 0
    
    @staticmethod
    def to_dict(cart, include_shoe_details=True):
        """Convert cart document to dictionary"""
        if not cart:
            return None
        
        items = []
        for item in cart.get('items', []):
            item_dict = {
                'id': str(item['_id']),
                'shoeId': str(item['shoeId']),
                'quantity': item['quantity'],
                'size': item['size'],
                'addedAt': item['addedAt'].isoformat() if item.get('addedAt') else None
            }
            
            # Optionally include shoe details
            if include_shoe_details:
                from models.shoe import Shoe
                shoe = db.shoes.find_one({'_id': item['shoeId']})
                if shoe:
                    item_dict['shoe'] = Shoe.to_dict(shoe)
            
            items.append(item_dict)
        
        return {
            'id': str(cart['_id']),
            'userId': str(cart['userId']),
            'items': items,
            'createdAt': cart['createdAt'].isoformat() if cart.get('createdAt') else None,
            'updatedAt': cart['updatedAt'].isoformat() if cart.get('updatedAt') else None
        }
