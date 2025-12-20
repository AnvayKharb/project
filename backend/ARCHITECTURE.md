# 🏗️ ShoeKart Backend Architecture

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND (React)                        │
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │   Home   │  │   Shop   │  │   Cart   │  │  Orders  │      │
│  │  Page    │  │  Page    │  │  Page    │  │  Page    │      │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘      │
│       │             │              │              │             │
│       └─────────────┴──────────────┴──────────────┘             │
│                            │                                    │
│                      [API Service]                              │
│                      axios client                               │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP/REST API
                             │ JSON + JWT
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND (Flask)                            │
│                   http://localhost:5000                         │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                      app.py                              │  │
│  │                  Flask Application                       │  │
│  │              CORS + JWT Middleware                       │  │
│  └───────────────────┬──────────────────────────────────────┘  │
│                      │                                          │
│         ┌────────────┼────────────┬────────────┬───────────┐   │
│         │            │            │            │           │   │
│         ▼            ▼            ▼            ▼           ▼   │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────┐│
│  │   Auth   │ │  Shoes   │ │   Cart   │ │  Orders  │ │Health││
│  │  Routes  │ │  Routes  │ │  Routes  │ │  Routes  │ │      ││
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘ └──────┘│
│       │            │            │            │                 │
│       │            │            │            │                 │
│       ▼            ▼            ▼            ▼                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐         │
│  │   User   │ │   Shoe   │ │   Cart   │ │  Order   │         │
│  │  Model   │ │  Model   │ │  Model   │ │  Model   │         │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘         │
│       │            │            │            │                 │
│       └────────────┴────────────┴────────────┘                 │
│                            │                                    │
│                      ┌─────▼─────┐                             │
│                      │ database  │                             │
│                      │   .py     │                             │
│                      │ PyMongo   │                             │
│                      └─────┬─────┘                             │
└────────────────────────────┼─────────────────────────────────┘
                             │
                             │ MongoDB Driver
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                     DATABASE (MongoDB)                          │
│                  mongodb://localhost:27017                      │
│                                                                 │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────┐ │
│  │   users    │  │   shoes    │  │   carts    │  │  orders  │ │
│  │ collection │  │ collection │  │ collection │  │collection│ │
│  └────────────┘  └────────────┘  └────────────┘  └──────────┘ │
│                                                                 │
│  Database: shoekart                                             │
└─────────────────────────────────────────────────────────────────┘
```

## API Endpoints Flow

### 1. Browse Now Feature (Main Request)
```
User clicks "Browse Now" button
    ↓
Frontend: navigate('/shop')
    ↓
Shop page loads
    ↓
Frontend: shoeService.getAllShoes()
    ↓
API: GET http://localhost:5000/api/shoes
    ↓
Backend: shoe_routes.get_all_shoes()
    ↓
Model: Shoe.find_all()
    ↓
Database: db.shoes.find()
    ↓
Return: All shoe documents
    ↓
Transform: Shoe.to_dict() for each
    ↓
Response: JSON { data: [...shoes], count: 12 }
    ↓
Frontend: Display in ShoeCard components
```

### 2. Add to Cart Flow
```
User clicks "Add to Cart"
    ↓
Frontend: cartService.addToCart(shoeId, qty, size)
    ↓
API: POST /api/cart/add + JWT token
    ↓
Backend: Verify JWT token
    ↓
Backend: cart_routes.add_to_cart()
    ↓
Model: Cart.add_item(userId, shoeId, qty, size)
    ↓
Database: Find or create cart, add item
    ↓
Response: Updated cart with shoe details
    ↓
Frontend: Update cart state
```

### 3. Place Order Flow
```
User clicks "Place Order"
    ↓
Frontend: orderService.createOrder(orderData)
    ↓
API: POST /api/orders + JWT token
    ↓
Backend: Verify JWT token
    ↓
Backend: Get user's cart
    ↓
Backend: Calculate total, prepare items
    ↓
Model: Order.create(...)
    ↓
Database: Insert order document
    ↓
Model: Cart.clear_cart(userId)
    ↓
Response: Order confirmation
    ↓
Frontend: Navigate to orders page
```

## Data Models

### User Model
```python
{
    _id: ObjectId
    name: str
    email: str
    password: bytes (hashed)
    createdAt: datetime
    updatedAt: datetime
}
```

### Shoe Model
```python
{
    _id: ObjectId
    name: str
    brand: str
    category: str  # Sports|Casual|Formal|Sneakers|Boots
    price: float
    sizes: [int]
    description: str
    imageUrl: str
    stock: int
    createdAt: datetime
    updatedAt: datetime
}
```

### Cart Model
```python
{
    _id: ObjectId
    userId: ObjectId (ref: users)
    items: [
        {
            _id: ObjectId
            shoeId: ObjectId (ref: shoes)
            quantity: int
            size: int
            addedAt: datetime
        }
    ]
    createdAt: datetime
    updatedAt: datetime
}
```

### Order Model
```python
{
    _id: ObjectId
    userId: ObjectId (ref: users)
    items: [
        {
            shoeId: ObjectId
            name: str
            quantity: int
            size: int
            price: float
        }
    ]
    totalAmount: float
    shippingAddress: object
    paymentMethod: str
    status: str  # pending|confirmed|shipped|delivered|cancelled
    createdAt: datetime
    updatedAt: datetime
}
```

## Security Features

1. **Password Hashing** - bcrypt with salt
2. **JWT Authentication** - 24-hour token expiry
3. **Protected Routes** - Cart and Orders require auth
4. **CORS Configuration** - Allow frontend origin
5. **Input Validation** - Required fields checked
6. **Authorization** - Users can only access their own data

## File Structure

```
backend/
├── app.py                    # Flask app + route registration
├── database.py               # MongoDB singleton connection
├── .env                     # Environment configuration
├── requirements.txt         # Dependencies
├── start.sh                 # Startup script
├── seed_data.py            # Sample data generator
│
├── models/                  # Data Layer
│   ├── user.py             # User CRUD + auth
│   ├── shoe.py             # Product CRUD + search
│   ├── cart.py             # Cart operations
│   └── order.py            # Order management
│
└── routes/                  # API Layer
    ├── auth_routes.py      # /api/auth/*
    ├── shoe_routes.py      # /api/shoes/*
    ├── cart_routes.py      # /api/cart/*
    └── order_routes.py     # /api/orders/*
```

## Technology Stack

- **Flask 3.0.0** - Web framework
- **PyMongo 4.6.0** - MongoDB driver
- **Flask-JWT-Extended 4.5.3** - JWT authentication
- **Flask-CORS 4.0.0** - CORS support
- **bcrypt 4.1.1** - Password hashing
- **python-dotenv 1.0.0** - Environment management

## Performance Considerations

1. **Database Indexing** - Consider adding indexes on:
   - `users.email` (unique)
   - `shoes.category`
   - `carts.userId`
   - `orders.userId`

2. **Connection Pooling** - PyMongo handles automatically

3. **Caching** - Could add Redis for frequently accessed shoes

4. **Pagination** - Could add for large shoe collections

## Deployment Checklist

- [ ] Change JWT_SECRET_KEY to strong random value
- [ ] Use MongoDB Atlas for production database
- [ ] Set FLASK_ENV=production
- [ ] Use Gunicorn as WSGI server
- [ ] Enable HTTPS
- [ ] Set up proper logging
- [ ] Add rate limiting
- [ ] Configure CORS for production domain
- [ ] Set up monitoring (e.g., Sentry)
- [ ] Add database backups
