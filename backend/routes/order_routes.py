from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.order import Order
from models.cart import Cart
from models.shoe import Shoe
from database import db

bp = Blueprint('orders', __name__)

@bp.route('', methods=['POST'])
@jwt_required()
def create_order():
    """Create a new order from cart"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate required fields
        if 'shippingAddress' not in data:
            return jsonify({'error': 'Shipping address is required'}), 400
        
        # Get user's cart
        cart = Cart.get_cart(user_id)
        
        if not cart.get('items') or len(cart['items']) == 0:
            return jsonify({'error': 'Cart is empty'}), 400
        
        # Prepare order items with shoe details and calculate total
        order_items = []
        total_amount = 0
        
        for cart_item in cart['items']:
            shoe = db.shoes.find_one({'_id': cart_item['shoeId']})
            if not shoe:
                return jsonify({'error': f'Shoe not found: {cart_item["shoeId"]}'}), 404
            
            item_total = shoe['price'] * cart_item['quantity']
            total_amount += item_total
            
            order_items.append({
                'shoeId': cart_item['shoeId'],
                'name': shoe['name'],
                'quantity': cart_item['quantity'],
                'size': cart_item['size'],
                'price': shoe['price']
            })
        
        # Create order
        order = Order.create(
            user_id=user_id,
            items=order_items,
            total_amount=total_amount,
            shipping_address=data['shippingAddress'],
            payment_method=data.get('paymentMethod', 'COD')
        )
        
        # Clear cart after successful order
        Cart.clear_cart(user_id)
        
        return jsonify({
            'message': 'Order placed successfully',
            'data': Order.to_dict(order)
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('', methods=['GET'])
@jwt_required()
def get_user_orders():
    """Get all orders for the logged-in user"""
    try:
        user_id = get_jwt_identity()
        orders = Order.find_by_user(user_id)
        orders_list = [Order.to_dict(order) for order in orders]
        
        return jsonify({
            'data': orders_list,
            'count': len(orders_list)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<order_id>', methods=['GET'])
@jwt_required()
def get_order_by_id(order_id):
    """Get specific order details"""
    try:
        user_id = get_jwt_identity()
        order = Order.find_by_id(order_id)
        
        if not order:
            return jsonify({'error': 'Order not found'}), 404
        
        # Verify order belongs to user
        if str(order['userId']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        return jsonify({
            'data': Order.to_dict(order)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<order_id>/cancel', methods=['PUT'])
@jwt_required()
def cancel_order(order_id):
    """Cancel an order"""
    try:
        user_id = get_jwt_identity()
        order = Order.find_by_id(order_id)
        
        if not order:
            return jsonify({'error': 'Order not found'}), 404
        
        # Verify order belongs to user
        if str(order['userId']) != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        # Check if order can be cancelled
        if order['status'] in ['delivered', 'cancelled']:
            return jsonify({'error': f'Cannot cancel order with status: {order["status"]}'}), 400
        
        success = Order.cancel(order_id)
        
        if success:
            updated_order = Order.find_by_id(order_id)
            return jsonify({
                'message': 'Order cancelled successfully',
                'data': Order.to_dict(updated_order)
            }), 200
        else:
            return jsonify({'error': 'Failed to cancel order'}), 500
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
