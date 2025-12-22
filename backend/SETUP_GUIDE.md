# 🎯 ShoeKart Backend - Complete Setup Guide

## ✅ Step-by-Step Setup

### Step 1: Install MongoDB

#### On macOS:

```bash
# Install MongoDB via Homebrew
brew tap mongodb/brew
brew install mongodb-community@7.0

# Start MongoDB
brew services start mongodb-community@7.0

# Verify it's running
mongosh
```

#### On Ubuntu/Debian:

```bash
# Import MongoDB public GPG key
wget -qO - https://www.mongodb.org/static/pgp/server-7.0.asc | sudo apt-key add -

# Add MongoDB repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list

# Install MongoDB
sudo apt-get update
sudo apt-get install -y mongodb-org

# Start MongoDB
sudo systemctl start mongod
sudo systemctl enable mongod
```

#### On Windows:

1. Download MongoDB Community Server from https://www.mongodb.com/try/download/community
2. Run the installer
3. MongoDB will start automatically as a Windows service

### Step 2: Setup Python Environment

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Configure Environment

```bash
# The .env file is already created with default settings
# Edit if you need custom configuration:
nano .env
```

Default configuration:

```
MONGODB_URI=mongodb://localhost:27017/shoekart
JWT_SECRET_KEY=shoekart-secret-key-change-in-production-2024
FLASK_ENV=development
PORT=5000
```

### Step 4: Seed Sample Data

```bash
python seed_data.py
```

This will add 12 sample shoes to your database:

- Nike Air Max 270
- Adidas Ultraboost 22
- Converse Chuck Taylor All Star
- Vans Old Skool
- Cole Haan Oxford
- Johnston & Murphy Derby
- Jordan 1 Retro High
- New Balance 574
- Timberland 6-Inch Boot
- Dr. Martens 1460
- Puma Suede Classic
- Reebok Club C 85

### Step 5: Start the Server

#### Option 1: Using the startup script (Recommended)

```bash
./start.sh
```

#### Option 2: Manual start

```bash
python app.py
```

The server will start at: **http://localhost:5000**

---

## 🧪 Testing the API

### Using cURL

1. **Check server health:**

```bash
curl http://localhost:5000/api/health
```

2. **Browse all shoes:**

```bash
curl http://localhost:5000/api/shoes
```

3. **Register a user:**

```bash
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123"
  }'
```

4. **Login:**

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

### Using Postman

Import the Postman collection:

1. Open Postman
2. Click "Import"
3. Select `ShoeKart_API.postman_collection.json`
4. All endpoints will be available for testing

---

## 🔧 Common Issues & Solutions

### Issue 1: MongoDB Connection Error

**Error:** `Connection refused to MongoDB`

**Solution:**

```bash
# Check if MongoDB is running
brew services list  # On macOS
sudo systemctl status mongod  # On Linux

# Start MongoDB if not running
brew services start mongodb-community  # macOS
sudo systemctl start mongod  # Linux
```

### Issue 2: Port Already in Use

**Error:** `Address already in use: 5000`

**Solution:**

```bash
# Find and kill process using port 5000
lsof -ti:5000 | xargs kill -9

# Or change PORT in .env file to different port
```

### Issue 3: Module Import Errors

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue 4: JWT Token Issues

**Error:** `Missing Authorization Header`

**Solution:**

- Ensure you're including the Authorization header in requests
- Format: `Authorization: Bearer YOUR_JWT_TOKEN`
- Get token from login/signup response

---

## 📊 Database Collections

The application uses 4 main collections:

### 1. users

```javascript
{
  _id: ObjectId,
  name: String,
  email: String,
  password: String (hashed),
  createdAt: DateTime,
  updatedAt: DateTime
}
```

### 2. shoes

```javascript
{
  _id: ObjectId,
  name: String,
  brand: String,
  category: String,  // Sports, Casual, Formal, Sneakers, Boots
  price: Number,
  sizes: [Number],
  description: String,
  imageUrl: String,
  stock: Number,
  createdAt: DateTime,
  updatedAt: DateTime
}
```

### 3. carts

```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: users),
  items: [
    {
      _id: ObjectId,
      shoeId: ObjectId (ref: shoes),
      quantity: Number,
      size: Number,
      addedAt: DateTime
    }
  ],
  createdAt: DateTime,
  updatedAt: DateTime
}
```

### 4. orders

```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: users),
  items: [
    {
      shoeId: ObjectId,
      name: String,
      quantity: Number,
      size: Number,
      price: Number
    }
  ],
  totalAmount: Number,
  shippingAddress: Object,
  paymentMethod: String,
  status: String,  // pending, confirmed, shipped, delivered, cancelled
  createdAt: DateTime,
  updatedAt: DateTime
}
```

---

## 🚀 Next Steps

1. **Frontend Integration:**

   - Update frontend API URL to `http://localhost:5000`
   - Test all endpoints with the React app

2. **Add More Features:**

   - Admin dashboard
   - Payment gateway integration
   - Email notifications
   - Product reviews and ratings

3. **Production Deployment:**
   - Use MongoDB Atlas for database
   - Deploy backend on Heroku/AWS/DigitalOcean
   - Set up proper environment variables
   - Enable HTTPS

---

## 📝 API Quick Reference

| Endpoint                    | Method | Auth | Description          |
| --------------------------- | ------ | ---- | -------------------- |
| `/api/health`               | GET    | No   | Health check         |
| `/api/auth/signup`          | POST   | No   | Register user        |
| `/api/auth/login`           | POST   | No   | Login user           |
| `/api/auth/me`              | GET    | Yes  | Get current user     |
| `/api/shoes`                | GET    | No   | **Browse all shoes** |
| `/api/shoes/:id`            | GET    | No   | Get shoe details     |
| `/api/shoes/category/:cat`  | GET    | No   | Filter by category   |
| `/api/shoes/search?q=query` | GET    | No   | Search shoes         |
| `/api/cart`                 | GET    | Yes  | Get cart             |
| `/api/cart/add`             | POST   | Yes  | Add to cart          |
| `/api/cart/:itemId`         | PUT    | Yes  | Update cart item     |
| `/api/cart/:itemId`         | DELETE | Yes  | Remove from cart     |
| `/api/orders`               | POST   | Yes  | Create order         |
| `/api/orders`               | GET    | Yes  | Get user orders      |
| `/api/orders/:id`           | GET    | Yes  | Get order details    |
| `/api/orders/:id/cancel`    | PUT    | Yes  | Cancel order         |

---

## 🎉 You're All Set!

Your ShoeKart backend is now running and ready to serve the "Browse Now" functionality and all other e-commerce features!

For questions or issues, check the main README.md or backend documentation.
