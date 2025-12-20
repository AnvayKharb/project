from flask import Blueprint, request, jsonify
from models.shoe import Shoe

bp = Blueprint('shoes', __name__)

@bp.route('', methods=['GET'])
def get_all_shoes():
    """Get all shoes - Browse Now endpoint"""
    try:
        shoes = Shoe.find_all()
        shoes_list = [Shoe.to_dict(shoe) for shoe in shoes]
        
        return jsonify({
            'data': shoes_list,
            'count': len(shoes_list)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<shoe_id>', methods=['GET'])
def get_shoe_by_id(shoe_id):
    """Get shoe details by ID"""
    try:
        shoe = Shoe.find_by_id(shoe_id)
        
        if not shoe:
            return jsonify({'error': 'Shoe not found'}), 404
        
        return jsonify({
            'data': Shoe.to_dict(shoe)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/category/<category>', methods=['GET'])
def get_shoes_by_category(category):
    """Get shoes by category"""
    try:
        shoes = Shoe.find_by_category(category)
        shoes_list = [Shoe.to_dict(shoe) for shoe in shoes]
        
        return jsonify({
            'data': shoes_list,
            'count': len(shoes_list),
            'category': category
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/search', methods=['GET'])
def search_shoes():
    """Search shoes by name or brand"""
    try:
        query = request.args.get('q', '')
        
        if not query:
            return jsonify({'error': 'Search query is required'}), 400
        
        shoes = Shoe.search(query)
        shoes_list = [Shoe.to_dict(shoe) for shoe in shoes]
        
        return jsonify({
            'data': shoes_list,
            'count': len(shoes_list),
            'query': query
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('', methods=['POST'])
def create_shoe():
    """Create a new shoe (Admin functionality)"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'brand', 'category', 'price', 'sizes', 'description', 'imageUrl', 'stock']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400
        
        shoe = Shoe.create(
            name=data['name'],
            brand=data['brand'],
            category=data['category'],
            price=data['price'],
            sizes=data['sizes'],
            description=data['description'],
            image_url=data['imageUrl'],
            stock=data['stock']
        )
        
        return jsonify({
            'message': 'Shoe created successfully',
            'data': Shoe.to_dict(shoe)
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<shoe_id>', methods=['PUT'])
def update_shoe(shoe_id):
    """Update shoe details (Admin functionality)"""
    try:
        data = request.get_json()
        
        # Check if shoe exists
        shoe = Shoe.find_by_id(shoe_id)
        if not shoe:
            return jsonify({'error': 'Shoe not found'}), 404
        
        # Update shoe
        success = Shoe.update(shoe_id, data)
        
        if success:
            updated_shoe = Shoe.find_by_id(shoe_id)
            return jsonify({
                'message': 'Shoe updated successfully',
                'data': Shoe.to_dict(updated_shoe)
            }), 200
        else:
            return jsonify({'error': 'Failed to update shoe'}), 500
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<shoe_id>', methods=['DELETE'])
def delete_shoe(shoe_id):
    """Delete a shoe (Admin functionality)"""
    try:
        success = Shoe.delete(shoe_id)
        
        if success:
            return jsonify({
                'message': 'Shoe deleted successfully'
            }), 200
        else:
            return jsonify({'error': 'Shoe not found'}), 404
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
