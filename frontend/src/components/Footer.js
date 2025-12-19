import React from 'react';
import { Container, Row, Col } from 'react-bootstrap';
import '../styles/Footer.css';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="footer-custom bg-dark text-light mt-5 py-5">
      <Container>
        <Row>
          <Col md={4} className="mb-4">
            <h5>👟 ShoeKart</h5>
            <p>Your one-stop online store for premium shoes of all styles.</p>
          </Col>
          <Col md={4} className="mb-4">
            <h5>Quick Links</h5>
            <ul className="list-unstyled">
              <li><a href="/" className="text-decoration-none text-light">Home</a></li>
              <li><a href="/shop" className="text-decoration-none text-light">Shop</a></li>
              <li><a href="/about" className="text-decoration-none text-light">About Us</a></li>
              <li><a href="/contact" className="text-decoration-none text-light">Contact</a></li>
            </ul>
          </Col>
          <Col md={4} className="mb-4">
            <h5>Customer Support</h5>
            <ul className="list-unstyled">
              <li><a href="/faq" className="text-decoration-none text-light">FAQ</a></li>
              <li><a href="/shipping" className="text-decoration-none text-light">Shipping Info</a></li>
              <li><a href="/returns" className="text-decoration-none text-light">Returns</a></li>
              <li><a href="/privacy" className="text-decoration-none text-light">Privacy Policy</a></li>
            </ul>
          </Col>
        </Row>
        <hr className="bg-light" />
        <Row>
          <Col className="text-center">
            <p>&copy; {currentYear} ShoeKart. All rights reserved.</p>
            <p className="small">Designed for Modern Shoe Shopping Experience</p>
          </Col>
        </Row>
      </Container>
    </footer>
  );
};

export default Footer;
