from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-this')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 86400  # 24 hours

# Initialize extensions
CORS(app)
jwt = JWTManager(app)

# Import routes
from routes import auth_routes, shoe_routes, cart_routes, order_routes

# Register blueprints
app.register_blueprint(auth_routes.bp, url_prefix='/api/auth')
app.register_blueprint(shoe_routes.bp, url_prefix='/api/shoes')
app.register_blueprint(cart_routes.bp, url_prefix='/api/cart')
app.register_blueprint(order_routes.bp, url_prefix='/api/orders')

@app.route('/')
def index():
    return {
        'message': 'ShoeKart API',
        'version': '1.0.0',
        'status': 'running'
    }

@app.route('/api/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
