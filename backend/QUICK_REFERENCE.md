# 🚀 Quick Reference - ShoeKart Backend

## Start Server
```bash
cd backend
./start.sh
```

## Test Browse Now
```bash
curl http://localhost:5000/api/shoes
```

## Test Authentication
```bash
# Signup
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@test.com","password":"pass123"}'

# Login (save the token!)
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"john@test.com","password":"pass123"}'
```

## Test Cart (use token from login)
```bash
# Get cart
curl http://localhost:5000/api/cart \
  -H "Authorization: Bearer YOUR_TOKEN"

# Add to cart (replace SHOE_ID with actual ID from /api/shoes)
curl -X POST http://localhost:5000/api/cart/add \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"shoeId":"SHOE_ID","quantity":1,"size":10}'
```

## Browse Categories
```bash
curl http://localhost:5000/api/shoes/category/Sports
curl http://localhost:5000/api/shoes/category/Casual
curl http://localhost:5000/api/shoes/category/Sneakers
```

## Search
```bash
curl "http://localhost:5000/api/shoes/search?q=nike"
```

## MongoDB Commands
```bash
# Start MongoDB
brew services start mongodb-community

# Open MongoDB shell
mongosh

# View database
use shoekart
show collections
db.shoes.find().pretty()
```

## Troubleshooting
```bash
# Check if server is running
curl http://localhost:5000/api/health

# Check MongoDB
brew services list | grep mongo

# Check port
lsof -i :5000

# View logs
tail -f app.log  # if logging to file
```

## File Locations
- **Main app:** `backend/app.py`
- **Routes:** `backend/routes/`
- **Models:** `backend/models/`
- **Config:** `backend/.env`
- **Seed data:** `backend/seed_data.py`

## Documentation
- **Setup:** `SETUP_GUIDE.md`
- **API Docs:** `README.md`
- **Summary:** `IMPLEMENTATION_SUMMARY.md`
- **Postman:** `ShoeKart_API.postman_collection.json`
