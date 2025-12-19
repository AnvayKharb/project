import React from 'react';
import { Container, Row, Col, Button } from 'react-bootstrap';
import { useNavigate } from 'react-router-dom';
import '../styles/Home.css';

const Home = () => {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      {/* Hero Section */}
      <section className="hero-section bg-gradient text-white py-5">
        <Container>
          <Row className="align-items-center">
            <Col md={6} className="text-center text-md-start">
              <h1 className="display-4 fw-bold mb-3">
                👟 Welcome to ShoeKart
              </h1>
              <p className="lead mb-4">
                Discover the finest collection of shoes for every style and
                occasion. From sports to formal wear, find your perfect fit.
              </p>
              <Button
                size="lg"
                variant="light"
                onClick={() => navigate('/shop')}
                className="me-3 fw-bold"
              >
                Start Shopping
              </Button>
              <Button
                size="lg"
                variant="outline-light"
                onClick={() => navigate('/shop')}
                className="fw-bold"
              >
                Browse Collection
              </Button>
            </Col>
            <Col md={6} className="text-center">
              <div className="hero-image">
                <h2 className="display-1">👟👟👟</h2>
              </div>
            </Col>
          </Row>
        </Container>
      </section>

      {/* Features Section */}
      <section className="features-section py-5">
        <Container>
          <h2 className="text-center fw-bold mb-5">Why Choose ShoeKart?</h2>
          <Row className="g-4">
            <Col md={4} className="text-center">
              <div className="feature-card p-4">
                <h3 className="mb-3">🎯 Wide Selection</h3>
                <p>
                  Browse thousands of shoes from top brands across all
                  categories and styles.
                </p>
              </div>
            </Col>
            <Col md={4} className="text-center">
              <div className="feature-card p-4">
                <h3 className="mb-3">💰 Best Prices</h3>
                <p>
                  Enjoy competitive pricing and regular discounts on all shoe
                  collections.
                </p>
              </div>
            </Col>
            <Col md={4} className="text-center">
              <div className="feature-card p-4">
                <h3 className="mb-3">🚚 Fast Shipping</h3>
                <p>
                  Get free shipping on orders over $100 with quick delivery to
                  your door.
                </p>
              </div>
            </Col>
          </Row>
        </Container>
      </section>

      {/* Categories Section */}
      <section className="categories-section py-5 bg-light">
        <Container>
          <h2 className="text-center fw-bold mb-5">Shop by Category</h2>
          <Row className="g-4">
            {['Sports', 'Casual', 'Formal', 'Sneakers'].map((cat) => (
              <Col key={cat} md={3} className="text-center">
                <div
                  className="category-card p-4 bg-white rounded shadow-sm cursor-pointer"
                  onClick={() => navigate('/shop')}
                  style={{ cursor: 'pointer' }}
                >
                  <h4 className="mb-3">{cat}</h4>
                  <p className="text-muted">Explore {cat} Collection</p>
                  <Button variant="outline-primary" size="sm">
                    View
                  </Button>
                </div>
              </Col>
            ))}
          </Row>
        </Container>
      </section>

      {/* CTA Section */}
      <section className="cta-section bg-primary text-white py-5">
        <Container className="text-center">
          <h2 className="fw-bold mb-3">Ready to Find Your Perfect Shoes?</h2>
          <p className="lead mb-4">
            Sign up now and get exclusive deals on your first purchase!
          </p>
          <Button size="lg" variant="light" className="fw-bold me-3">
            Create Account
          </Button>
          <Button
            size="lg"
            variant="outline-light"
            className="fw-bold"
            onClick={() => navigate('/shop')}
          >
            Browse Now
          </Button>
        </Container>
      </section>
    </div>
  );
};

export default Home;
