import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, Badge, Spinner, Alert } from 'react-bootstrap';
import { orderService } from '../services';
import { useAuth } from '../context/AuthContext';
import '../styles/Orders.css';

const Orders = () => {
  const { user } = useAuth();
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchOrders();
  }, []);

  const fetchOrders = async () => {
    try {
      setLoading(true);
      const response = await orderService.getOrders();
      setOrders(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to load orders');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const getStatusBadge = (status) => {
    const statusConfig = {
      pending: 'warning',
      processing: 'info',
      shipped: 'primary',
      delivered: 'success',
      cancelled: 'danger',
    };
    return statusConfig[status] || 'secondary';
  };

  if (!user) {
    return (
      <Alert variant="warning" className="m-4">
        Please login to view your orders.
      </Alert>
    );
  }

  return (
    <Container className="orders-container py-5">
      <h1 className="mb-4 fw-bold">📦 My Orders</h1>

      {error && <Alert variant="danger">{error}</Alert>}

      {loading ? (
        <div className="text-center py-5">
          <Spinner animation="border" role="status">
            <span className="visually-hidden">Loading...</span>
          </Spinner>
        </div>
      ) : orders.length > 0 ? (
        <Row className="g-4">
          {orders.map((order) => (
            <Col key={order._id} md={6} lg={4}>
              <Card className="order-card h-100 shadow-sm">
                <Card.Header className="bg-light">
                  <div className="d-flex justify-content-between align-items-center">
                    <strong>Order #{order._id.slice(-8)}</strong>
                    <Badge bg={getStatusBadge(order.status)}>
                      {order.status.toUpperCase()}
                    </Badge>
                  </div>
                </Card.Header>
                <Card.Body>
                  <p className="small text-muted mb-3">
                    📅 {new Date(order.createdAt).toLocaleDateString()}
                  </p>

                  <div className="mb-3">
                    <strong className="small">Items: </strong>
                    <p className="small mb-0">{order.items?.length || 0} shoe(s)</p>
                  </div>

                  <div className="mb-3">
                    <strong className="small">Delivery: </strong>
                    <p className="small mb-0">{order.deliveryAddress}</p>
                  </div>

                  <div className="mb-3">
                    <strong className="small">Phone: </strong>
                    <p className="small mb-0">{order.phone}</p>
                  </div>

                  <hr />

                  <div className="d-flex justify-content-between align-items-center">
                    <strong>Total:</strong>
                    <span className="text-primary fw-bold">
                      ${order.total?.toFixed(2) || '0.00'}
                    </span>
                  </div>
                </Card.Body>
                <Card.Footer className="bg-light">
                  <Button variant="outline-primary" size="sm" className="w-100">
                    View Details
                  </Button>
                </Card.Footer>
              </Card>
            </Col>
          ))}
        </Row>
      ) : (
        <Alert variant="info" className="text-center">
          <h5>No orders yet</h5>
          <p>Start shopping to place your first order!</p>
        </Alert>
      )}
    </Container>
  );
};

export default Orders;
