# 🚀 ShoeKart Backend API

Flask-based RESTful API for the ShoeKart e-commerce platform.

## 📋 Prerequisites

- Python 3.8 or higher
- MongoDB (running locally or remote connection)
- pip (Python package manager)

## 🛠️ Installation

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` file with your configuration:
   ```
   MONGODB_URI=mongodb://localhost:27017/shoekart
   JWT_SECRET_KEY=your-super-secret-key-change-this
   FLASK_ENV=development
   PORT=5000
   ```

## 🗄️ Database Setup

1. **Make sure MongoDB is running:**
   ```bash
   # On macOS with Homebrew
   brew services start mongodb-community
   
   # Or start manually
   mongod --config /usr/local/etc/mongod.conf
   ```

2. **Seed the database with sample data:**
   ```bash
   python seed_data.py
   ```

## 🎯 Running the Server

```bash
python app.py
```

The server will start at `http://localhost:5000`

## 📡 API Endpoints

### Authentication (`/api/auth`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/signup` | Register new user | No |
| POST | `/api/auth/login` | Login user | No |
| GET | `/api/auth/me` | Get current user | Yes |

### Shoes (`/api/shoes`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/shoes` | Get all shoes (Browse Now) | No |
| GET | `/api/shoes/:id` | Get shoe by ID | No |
| GET | `/api/shoes/category/:category` | Get shoes by category | No |
| GET | `/api/shoes/search?q=query` | Search shoes | No |
| POST | `/api/shoes` | Create new shoe | No (Should be Admin) |
| PUT | `/api/shoes/:id` | Update shoe | No (Should be Admin) |
| DELETE | `/api/shoes/:id` | Delete shoe | No (Should be Admin) |

### Cart (`/api/cart`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/cart` | Get user's cart | Yes |
| POST | `/api/cart/add` | Add item to cart | Yes |
| PUT | `/api/cart/:itemId` | Update cart item | Yes |
| DELETE | `/api/cart/:itemId` | Remove item from cart | Yes |
| DELETE | `/api/cart` | Clear entire cart | Yes |

### Orders (`/api/orders`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/orders` | Create new order | Yes |
| GET | `/api/orders` | Get user's orders | Yes |
| GET | `/api/orders/:id` | Get specific order | Yes |
| PUT | `/api/orders/:id/cancel` | Cancel order | Yes |

## 📝 API Request Examples

### 1. Register User
```bash
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### 2. Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### 3. Browse All Shoes (Browse Now)
```bash
curl http://localhost:5000/api/shoes
```

### 4. Search Shoes
```bash
curl "http://localhost:5000/api/shoes/search?q=nike"
```

### 5. Add to Cart (requires JWT token)
```bash
curl -X POST http://localhost:5000/api/cart/add \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "shoeId": "SHOE_OBJECT_ID",
    "quantity": 1,
    "size": 10
  }'
```

### 6. Create Order (requires JWT token)
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{
    "shippingAddress": {
      "street": "123 Main St",
      "city": "New York",
      "state": "NY",
      "zipCode": "10001",
      "country": "USA"
    },
    "paymentMethod": "COD"
  }'
```

## 🏗️ Project Structure

```
backend/
├── app.py                 # Main Flask application
├── database.py            # MongoDB connection
├── requirements.txt       # Python dependencies
├── seed_data.py          # Database seeding script
├── .env.example          # Environment variables template
├── models/               # Data models
│   ├── user.py
│   ├── shoe.py
│   ├── cart.py
│   └── order.py
└── routes/               # API routes
    ├── auth_routes.py
    ├── shoe_routes.py
    ├── cart_routes.py
    └── order_routes.py
```

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication. After logging in, include the token in the Authorization header:

```
Authorization: Bearer YOUR_JWT_TOKEN
```

## 🐛 Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB is running: `brew services list` (macOS)
- Check MongoDB URI in `.env` file
- Verify MongoDB is accessible: `mongosh`

### Port Already in Use
- Change the PORT in `.env` file
- Or kill the process using port 5000: `lsof -ti:5000 | xargs kill`

### Module Not Found Errors
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## 📦 Dependencies

- **Flask**: Web framework
- **Flask-CORS**: Cross-origin resource sharing
- **Flask-JWT-Extended**: JWT authentication
- **pymongo**: MongoDB driver
- **bcrypt**: Password hashing
- **python-dotenv**: Environment variables

## 🚀 Deployment

For production deployment:
1. Change `FLASK_ENV` to `production` in `.env`
2. Use a production WSGI server like Gunicorn
3. Set a strong `JWT_SECRET_KEY`
4. Use a remote MongoDB instance (MongoDB Atlas)
5. Enable HTTPS

## 📄 License

This project is for educational purposes.
