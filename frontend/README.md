# ShoeKart Frontend

Modern, responsive React-based frontend for the ShoeKart e-commerce platform.

## Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── Header.js          # Navigation header with cart badge
│   │   ├── Footer.js          # Footer with links
│   │   └── ShoeCard.js        # Reusable shoe product card
│   ├── context/
│   │   ├── CartContext.js     # Cart state management
│   │   └── AuthContext.js     # Authentication state management
│   ├── pages/
│   │   ├── Home.js            # Landing page
│   │   ├── Shop.js            # Product listing with filters
│   │   ├── Cart.js            # Shopping cart with checkout
│   │   ├── Login.js           # User login page
│   │   ├── Signup.js          # User registration page
│   │   └── Orders.js          # Order history page
│   ├── services/
│   │   ├── api.js             # Axios API client configuration
│   │   └── index.js           # API service methods
│   ├── styles/
│   │   ├── Header.css
│   │   ├── Footer.css
│   │   ├── ShoeCard.css
│   │   ├── Shop.css
│   │   ├── Cart.css
│   │   ├── Auth.css
│   │   ├── Orders.css
│   │   └── Home.css
│   ├── App.js                 # Main app component with routing
│   ├── App.css
│   ├── index.js               # Entry point
│   └── index.css
└── package.json
```

## Features

### User Features

- ✅ Browse shoes by category
- ✅ Search and filter products
- ✅ View product details with size and quantity selection
- ✅ Add/remove items from shopping cart
- ✅ User authentication (signup & login)
- ✅ Place and track orders
- ✅ Responsive design for all devices

### Technical Features

- ✅ React Router for navigation
- ✅ Context API for state management
- ✅ Bootstrap 5 for responsive UI
- ✅ Axios for API communication
- ✅ JWT authentication support
- ✅ Local storage for cart persistence

## Installation

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn

### Setup Steps

1. **Install dependencies:**

```bash
npm install
```

2. **Configure environment variables:**
   Create a `.env` file in the frontend directory:

```
REACT_APP_API_URL=http://localhost:5000/api
```

3. **Start development server:**

```bash
npm start
```

The application will open at `http://localhost:3000`

## Available Scripts

### Development

```bash
npm start          # Start development server
npm test           # Run tests
```

### Production

```bash
npm run build      # Build optimized production bundle
```

## API Integration

The frontend communicates with the Flask backend via REST APIs:

### Authentication Endpoints

- `POST /api/auth/signup` - User registration
- `POST /api/auth/login` - User login

### Product Endpoints

- `GET /api/shoes` - Get all shoes
- `GET /api/shoes/:id` - Get shoe details
- `GET /api/shoes/category/:category` - Get shoes by category
- `GET /api/shoes/search?q=query` - Search shoes

### Cart Endpoints

- `GET /api/cart` - Get cart items
- `POST /api/cart/add` - Add item to cart
- `DELETE /api/cart/:id` - Remove from cart
- `PUT /api/cart/:id` - Update cart item

### Order Endpoints

- `POST /api/orders` - Create order
- `GET /api/orders` - Get user orders
- `GET /api/orders/:id` - Get order details

## Component Documentation

### Header Component

- Displays navigation menu
- Shows cart item count badge
- Displays user info and logout button when authenticated
- Fully responsive mobile menu

### ShoeCard Component

- Displays product information
- Size and quantity selection
- Add to cart functionality
- Shows rating and stock status

### Shop Page

- Displays all products in a grid
- Category filter buttons
- Search functionality
- Loading and error states

### Cart Page

- Displays cart items in a table
- Quantity adjustment
- Order summary with calculations
- Delivery information form
- Checkout functionality

### Authentication Pages

- Clean, modern form design
- Form validation
- Error handling
- Links between login and signup

### Orders Page

- Displays user's order history
- Shows order status with color-coded badges
- Order details including delivery info
- Responsive card layout

## State Management

### Cart Context

- Global cart state
- Add/remove/update items
- LocalStorage persistence
- Quantity management

### Auth Context

- User authentication state
- Login/signup methods
- Logout functionality
- Error handling

## Styling

The application uses:

- **Bootstrap 5** for responsive grid and components
- **Custom CSS** for page-specific styling
- **CSS Flexbox** for layouts
- **CSS Animations** for hover effects and transitions
- **Gradient backgrounds** for visual appeal

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance Optimizations

- Code splitting with React Router
- Lazy component loading
- Optimized images
- Efficient re-renders with Context API
- LocalStorage caching

## Security Features

- JWT token storage in localStorage
- API request interceptors for token injection
- Protected routes for authenticated users
- Form validation and sanitization

## Troubleshooting

### API Connection Issues

- Ensure backend server is running on `http://localhost:5000`
- Check `.env` configuration
- Verify CORS settings on backend

### Cart Not Persisting

- Check browser localStorage settings
- Ensure JavaScript is enabled
- Clear browser cache if needed

### Authentication Issues

- Verify backend authentication endpoints
- Check token format in localStorage
- Ensure cookies/token settings match backend

## Future Enhancements

- Product reviews and ratings
- Wishlist functionality
- Payment gateway integration
- Admin dashboard
- Order tracking with real-time updates
- Product recommendations
- User profile management

## License

This project is part of ShoeKart e-commerce platform.
