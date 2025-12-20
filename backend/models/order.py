from bson import ObjectId
from datetime import datetime
from database import db

class Order:
    """Order model for order management"""
    
    @staticmethod
    def create(user_id, items, total_amount, shipping_address, payment_method='COD'):
        """Create a new order"""
        order_data = {
            'userId': ObjectId(user_id),
            'items': items,  # List of {shoeId, quantity, size, price, name}
            'totalAmount': float(total_amount),
            'shippingAddress': shipping_address,
            'paymentMethod': payment_method,
            'status': 'pending',  # pending, confirmed, shipped, delivered, cancelled
            'createdAt': datetime.utcnow(),
            'updatedAt': datetime.utcnow()
        }
        
        result = db.orders.insert_one(order_data)
        order_data['_id'] = result.inserted_id
        return order_data
    
    @staticmethod
    def find_by_user(user_id):
        """Get all orders for a user"""
        return list(db.orders.find({'userId': ObjectId(user_id)}).sort('createdAt', -1))
    
    @staticmethod
    def find_by_id(order_id):
        """Find order by ID"""
        return db.orders.find_one({'_id': ObjectId(order_id)})
    
    @staticmethod
    def update_status(order_id, status):
        """Update order status"""
        result = db.orders.update_one(
            {'_id': ObjectId(order_id)},
            {
                '$set': {
                    'status': status,
                    'updatedAt': datetime.utcnow()
                }
            }
        )
        return result.modified_count > 0
    
    @staticmethod
    def cancel(order_id):
        """Cancel an order"""
        return Order.update_status(order_id, 'cancelled')
    
    @staticmethod
    def to_dict(order):
        """Convert order document to dictionary"""
        if not order:
            return None
        
        items = []
        for item in order.get('items', []):
            items.append({
                'shoeId': str(item['shoeId']),
                'name': item.get('name', ''),
                'quantity': item['quantity'],
                'size': item['size'],
                'price': item['price']
            })
        
        return {
            'id': str(order['_id']),
            'userId': str(order['userId']),
            'items': items,
            'totalAmount': order['totalAmount'],
            'shippingAddress': order['shippingAddress'],
            'paymentMethod': order['paymentMethod'],
            'status': order['status'],
            'createdAt': order['createdAt'].isoformat() if order.get('createdAt') else None,
            'updatedAt': order['updatedAt'].isoformat() if order.get('updatedAt') else None
        }
