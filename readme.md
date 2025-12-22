# 👟 ShoeKart — Online Shoes Shopping Website

ShoeKart is a full-stack **shoes e-commerce web application** built using **React**, **Flask**, and **MongoDB**.  
The platform allows users to browse shoes, view product details, manage a shopping cart, and place orders through a clean and responsive interface.

This project is developed as an **academic and portfolio project** to demonstrate real-world full-stack web development.

---

## 📌 Project Objectives

- Build a complete shoes e-commerce workflow
- Develop RESTful APIs using Flask
- Store and manage data using MongoDB
- Create a modern frontend using React
- Integrate frontend, backend, and database seamlessly

---

## ⚡ Quick Start

### Prerequisites

- Node.js (v14 or higher)
- Python 3.8+
- MongoDB

### Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # Edit with your config
python seed_data.py   # Seed sample data
python app.py         # Or use: ./start.sh
```

Backend runs at: `http://localhost:5000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs at: `http://localhost:3000`

---

## 🚀 Features

### 🛍️ User Features

- Browse shoes by category (Sports, Casual, Formal, Sneakers, etc.)
- View shoe details (price, size, brand, images)
- Add / remove shoes from cart
- Update quantity and size
- User authentication (signup & login)
- Place orders

### 🧑‍💼 Admin Features (Optional)

- Add, update, and delete shoe products
- Manage inventory
- View customer orders

---

## 🛠️ Tech Stack

### Frontend

- React.js
- JavaScript (ES6+)
- HTML5 & CSS3
- Axios
- Bootstrap / Tailwind CSS (optional)

### Backend

- Python
- Flask
- Flask-RESTful
- Flask-CORS
- JWT Authentication (optional)

### Database

- MongoDB
- PyMongo / Flask-PyMongo

---

## 📂 Project Structure

```bash
shoekart/
│
├── frontend/                 # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── context/        # React context providers
│   │   ├── styles/         # CSS files
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── README.md
│
├── backend/                  # Flask Backend API
│   ├── models/              # Database models
│   │   ├── user.py
│   │   ├── shoe.py
│   │   ├── cart.py
│   │   └── order.py
│   ├── routes/              # API routes
│   │   ├── auth_routes.py
│   │   ├── shoe_routes.py
│   │   ├── cart_routes.py
│   │   └── order_routes.py
│   ├── app.py              # Main Flask app
│   ├── database.py         # MongoDB connection
│   ├── seed_data.py        # Sample data seeder
│   ├── requirements.txt    # Python dependencies
│   ├── start.sh           # Startup script
│   └── README.md
│
└── README.md



```
