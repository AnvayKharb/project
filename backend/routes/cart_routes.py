from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.cart import Cart

bp = Blueprint('cart', __name__)

@bp.route('', methods=['GET'])
@jwt_required()
def get_cart():
    """Get user's cart with shoe details"""
    try:
        user_id = get_jwt_identity()
        cart = Cart.get_cart(user_id)
        
        return jsonify({
            'data': Cart.to_dict(cart, include_shoe_details=True)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/add', methods=['POST'])
@jwt_required()
def add_to_cart():
    """Add item to cart"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['shoeId', 'quantity', 'size']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400
        
        # Validate quantity
        if data['quantity'] < 1:
            return jsonify({'error': 'Quantity must be at least 1'}), 400
        
        cart = Cart.add_item(
            user_id=user_id,
            shoe_id=data['shoeId'],
            quantity=data['quantity'],
            size=data['size']
        )
        
        return jsonify({
            'message': 'Item added to cart',
            'data': Cart.to_dict(cart, include_shoe_details=True)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<cart_item_id>', methods=['PUT'])
@jwt_required()
def update_cart_item(cart_item_id):
    """Update cart item quantity or size"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        quantity = data.get('quantity')
        size = data.get('size')
        
        if quantity is not None and quantity < 1:
            return jsonify({'error': 'Quantity must be at least 1'}), 400
        
        cart = Cart.update_item(
            user_id=user_id,
            cart_item_id=cart_item_id,
            quantity=quantity,
            size=size
        )
        
        return jsonify({
            'message': 'Cart item updated',
            'data': Cart.to_dict(cart, include_shoe_details=True)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<cart_item_id>', methods=['DELETE'])
@jwt_required()
def remove_from_cart(cart_item_id):
    """Remove item from cart"""
    try:
        user_id = get_jwt_identity()
        
        success = Cart.remove_item(user_id, cart_item_id)
        
        if success:
            cart = Cart.get_cart(user_id)
            return jsonify({
                'message': 'Item removed from cart',
                'data': Cart.to_dict(cart, include_shoe_details=True)
            }), 200
        else:
            return jsonify({'error': 'Item not found in cart'}), 404
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('', methods=['DELETE'])
@jwt_required()
def clear_cart():
    """Clear all items from cart"""
    try:
        user_id = get_jwt_identity()
        
        success = Cart.clear_cart(user_id)
        
        if success:
            return jsonify({
                'message': 'Cart cleared successfully'
            }), 200
        else:
            return jsonify({'error': 'Failed to clear cart'}), 500
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
