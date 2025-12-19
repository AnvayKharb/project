import React from 'react';
import { Navbar, Nav, Container, Badge } from 'react-bootstrap';
import { Link } from 'react-router-dom';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';
import '../styles/Header.css';

const Header = () => {
  const { cart } = useCart();
  const { user, logout } = useAuth();

  const cartCount = cart.reduce((total, item) => total + item.quantity, 0);

  return (
    <Navbar bg="dark" expand="lg" sticky="top" className="navbar-custom">
      <Container>
        <Navbar.Brand as={Link} to="/" className="fw-bold">
          <span className="brand-icon">👟</span> ShoeKart
        </Navbar.Brand>
        <Navbar.Toggle aria-controls="basic-navbar-nav" />
        <Navbar.Collapse id="basic-navbar-nav">
          <Nav className="ms-auto align-items-center">
            <Nav.Link as={Link} to="/" className="nav-link-custom">
              Home
            </Nav.Link>
            <Nav.Link as={Link} to="/shop" className="nav-link-custom">
              Shop
            </Nav.Link>
            <Nav.Link as={Link} to="/cart" className="nav-link-custom position-relative">
              🛒 Cart
              {cartCount > 0 && (
                <Badge bg="danger" className="cart-badge">
                  {cartCount}
                </Badge>
              )}
            </Nav.Link>
            {user ? (
              <>
                <Nav.Link as={Link} to="/orders" className="nav-link-custom">
                  My Orders
                </Nav.Link>
                <div className="ms-3">
                  <span className="text-light me-2">👤 {user.name}</span>
                  <button
                    className="btn btn-sm btn-outline-light"
                    onClick={logout}
                  >
                    Logout
                  </button>
                </div>
              </>
            ) : (
              <>
                <Nav.Link as={Link} to="/login" className="nav-link-custom">
                  Login
                </Nav.Link>
                <Nav.Link as={Link} to="/signup" className="nav-link-custom">
                  Sign Up
                </Nav.Link>
              </>
            )}
          </Nav>
        </Navbar.Collapse>
      </Container>
    </Navbar>
  );
};

export default Header;
