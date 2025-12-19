import apiClient from './api';

// Shoe Services
export const shoeService = {
  getAllShoes: () => apiClient.get('/shoes'),
  getShoeById: (id) => apiClient.get(`/shoes/${id}`),
  getShoesByCategory: (category) => apiClient.get(`/shoes/category/${category}`),
  searchShoes: (query) => apiClient.get(`/shoes/search?q=${query}`),
};

// Cart Services
export const cartService = {
  getCart: () => apiClient.get('/cart'),
  addToCart: (shoeId, quantity, size) =>
    apiClient.post('/cart/add', { shoeId, quantity, size }),
  removeFromCart: (cartItemId) => apiClient.delete(`/cart/${cartItemId}`),
  updateCartItem: (cartItemId, quantity, size) =>
    apiClient.put(`/cart/${cartItemId}`, { quantity, size }),
  clearCart: () => apiClient.delete('/cart'),
};

// Order Services
export const orderService = {
  createOrder: (orderData) => apiClient.post('/orders', orderData),
  getOrders: () => apiClient.get('/orders'),
  getOrderById: (id) => apiClient.get(`/orders/${id}`),
  cancelOrder: (id) => apiClient.put(`/orders/${id}/cancel`),
};

// Authentication Services
export const authService = {
  signup: (userData) => apiClient.post('/auth/signup', userData),
  login: (credentials) => apiClient.post('/auth/login', credentials),
  logout: () => {
    localStorage.removeItem('authToken');
    localStorage.removeItem('user');
  },
  getCurrentUser: () => JSON.parse(localStorage.getItem('user')),
  isAuthenticated: () => !!localStorage.getItem('authToken'),
};
