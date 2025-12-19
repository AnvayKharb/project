import React, { useState, useEffect } from 'react';
import {
  Container,
  Row,
  Col,
  Table,
  Button,
  Alert,
  Card,
  Form,
} from 'react-bootstrap';
import { useNavigate } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { shoeService, orderService } = from '../services';
import '../styles/Cart.css';

const Cart = () => {
  const navigate = useNavigate();
  const { cart, removeFromCart, updateCartItem, clearCart } = useCart();
  const [shoeDetails, setShoeDetails] = useState({});
  const [loading, setLoading] = useState(true);
  const [customerInfo, setCustomerInfo] = useState({
    address: '',
    phone: '',
  });

  useEffect(() => {
    fetchShoeDetails();
  }, [cart]);

  const fetchShoeDetails = async () => {
    try {
      setLoading(true);
      const details = {};
      for (const item of cart) {
        const response = await shoeService.getShoeById(item.shoeId);
        details[item.shoeId] = response.data;
      }
      setShoeDetails(details);
    } catch (error) {
      console.error('Failed to fetch shoe details:', error);
    } finally {
      setLoading(false);
    }
  };

  const calculateSubtotal = () => {
    return cart.reduce((total, item) => {
      const shoe = shoeDetails[item.shoeId];
      return total + (shoe?.price || 0) * item.quantity;
    }, 0);
  };

  const subtotal = calculateSubtotal();
  const tax = subtotal * 0.08;
  const shipping = subtotal > 100 ? 0 : 10;
  const total = subtotal + tax + shipping;

  const handleCheckout = async () => {
    if (!customerInfo.address || !customerInfo.phone) {
      alert('Please fill in all delivery information');
      return;
    }

    try {
      const orderData = {
        items: cart.map((item) => ({
          shoeId: item.shoeId,
          quantity: item.quantity,
          size: item.size,
        })),
        deliveryAddress: customerInfo.address,
        phone: customerInfo.phone,
        total,
      };

      await orderService.createOrder(orderData);
      alert('Order placed successfully!');
      clearCart();
      navigate('/orders');
    } catch (error) {
      alert('Failed to place order: ' + error.message);
    }
  };

  if (cart.length === 0) {
    return (
      <Container className="py-5">
        <Alert variant="info" className="text-center">
          <h4>🛒 Your cart is empty</h4>
          <p>Continue shopping and add some shoes!</p>
          <Button variant="primary" onClick={() => navigate('/shop')}>
            Go to Shop
          </Button>
        </Alert>
      </Container>
    );
  }

  return (
    <Container className="cart-container py-5">
      <h1 className="mb-4 fw-bold">🛒 Shopping Cart</h1>

      <Row>
        <Col lg={8}>
          {loading ? (
            <Alert>Loading cart items...</Alert>
          ) : (
            <Table responsive hover className="cart-table">
              <thead className="table-dark">
                <tr>
                  <th>Product</th>
                  <th>Price</th>
                  <th>Size</th>
                  <th>Quantity</th>
                  <th>Subtotal</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {cart.map((item) => {
                  const shoe = shoeDetails[item.shoeId];
                  const itemSubtotal = (shoe?.price || 0) * item.quantity;

                  return (
                    <tr key={`${item.shoeId}-${item.size}`}>
                      <td>
                        <div className="d-flex align-items-center">
                          <img
                            src={shoe?.image || 'https://via.placeholder.com/50'}
                            alt={shoe?.name}
                            className="cart-item-img me-3"
                          />
                          <div>
                            <strong>{shoe?.name}</strong>
                            <br />
                            <small className="text-muted">{shoe?.brand}</small>
                          </div>
                        </div>
                      </td>
                      <td>${shoe?.price}</td>
                      <td>{item.size}</td>
                      <td>
                        <Form.Select
                          size="sm"
                          style={{ maxWidth: '80px' }}
                          value={item.quantity}
                          onChange={(e) =>
                            updateCartItem(
                              item.shoeId,
                              item.size,
                              parseInt(e.target.value)
                            )
                          }
                        >
                          {[1, 2, 3, 4, 5].map((num) => (
                            <option key={num} value={num}>
                              {num}
                            </option>
                          ))}
                        </Form.Select>
                      </td>
                      <td className="fw-bold">${itemSubtotal.toFixed(2)}</td>
                      <td>
                        <Button
                          variant="danger"
                          size="sm"
                          onClick={() =>
                            removeFromCart(item.shoeId, item.size)
                          }
                        >
                          Remove
                        </Button>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </Table>
          )}
        </Col>

        <Col lg={4}>
          <Card className="cart-summary">
            <Card.Header className="bg-primary text-white fw-bold">
              Order Summary
            </Card.Header>
            <Card.Body>
              <div className="d-flex justify-content-between mb-2">
                <span>Subtotal:</span>
                <span>${subtotal.toFixed(2)}</span>
              </div>
              <div className="d-flex justify-content-between mb-2">
                <span>Tax (8%):</span>
                <span>${tax.toFixed(2)}</span>
              </div>
              <div className="d-flex justify-content-between mb-3">
                <span>Shipping:</span>
                <span>
                  {shipping === 0 ? (
                    <span className="text-success">FREE</span>
                  ) : (
                    `$${shipping.toFixed(2)}`
                  )}
                </span>
              </div>
              <hr />
              <div className="d-flex justify-content-between fw-bold mb-4">
                <span>Total:</span>
                <span className="text-primary fs-5">${total.toFixed(2)}</span>
              </div>

              <h6 className="fw-bold mb-3">Delivery Information</h6>
              <Form.Group className="mb-3">
                <Form.Label className="small">Address</Form.Label>
                <Form.Control
                  as="textarea"
                  rows={3}
                  placeholder="Enter delivery address"
                  value={customerInfo.address}
                  onChange={(e) =>
                    setCustomerInfo({
                      ...customerInfo,
                      address: e.target.value,
                    })
                  }
                />
              </Form.Group>

              <Form.Group className="mb-4">
                <Form.Label className="small">Phone Number</Form.Label>
                <Form.Control
                  type="tel"
                  placeholder="Enter phone number"
                  value={customerInfo.phone}
                  onChange={(e) =>
                    setCustomerInfo({
                      ...customerInfo,
                      phone: e.target.value,
                    })
                  }
                />
              </Form.Group>

              <Button
                variant="success"
                className="w-100 fw-bold mb-2"
                onClick={handleCheckout}
              >
                Place Order
              </Button>
              <Button
                variant="outline-secondary"
                className="w-100"
                onClick={() => navigate('/shop')}
              >
                Continue Shopping
              </Button>
            </Card.Body>
          </Card>

          {shipping === 0 && (
            <Alert variant="success" className="mt-3 small">
              ✅ Free shipping on orders over $100!
            </Alert>
          )}
        </Col>
      </Row>
    </Container>
  );
};

export default Cart;
