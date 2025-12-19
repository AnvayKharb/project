import React, { useState } from 'react';
import { Card, Button, Form } from 'react-bootstrap';
import { useCart } from '../context/CartContext';
import '../styles/ShoeCard.css';

const ShoeCard = ({ shoe }) => {
  const { addToCart } = useCart();
  const [quantity, setQuantity] = useState(1);
  const [selectedSize, setSelectedSize] = useState(shoe.sizes?.[0] || '');
  const [showSizeError, setShowSizeError] = useState(false);

  const handleAddToCart = () => {
    if (!selectedSize) {
      setShowSizeError(true);
      return;
    }
    addToCart(shoe._id, quantity, selectedSize);
    alert(`Added ${quantity} pair(s) to cart!`);
  };

  return (
    <Card className="shoe-card h-100 shadow-sm">
      <Card.Img
        variant="top"
        src={shoe.image || 'https://via.placeholder.com/250'}
        alt={shoe.name}
        className="shoe-image"
      />
      <Card.Body>
        <Card.Title className="fw-bold">{shoe.name}</Card.Title>
        <p className="text-muted small">{shoe.brand}</p>
        <p className="shoe-category badge bg-info mb-2">{shoe.category}</p>

        <div className="shoe-price mb-3">
          <h5 className="text-success fw-bold">${shoe.price}</h5>
          {shoe.originalPrice && shoe.originalPrice > shoe.price && (
            <p className="text-muted">
              <s>${shoe.originalPrice}</s>
            </p>
          )}
        </div>

        <Form.Group className="mb-2">
          <Form.Label className="small fw-bold">Select Size</Form.Label>
          <Form.Select
            size="sm"
            value={selectedSize}
            onChange={(e) => {
              setSelectedSize(e.target.value);
              setShowSizeError(false);
            }}
            isInvalid={showSizeError}
          >
            <option value="">Choose size...</option>
            {shoe.sizes?.map((size) => (
              <option key={size} value={size}>
                Size {size}
              </option>
            ))}
          </Form.Select>
          {showSizeError && (
            <Form.Control.Feedback type="invalid">
              Please select a size
            </Form.Control.Feedback>
          )}
        </Form.Group>

        <Form.Group className="mb-3">
          <Form.Label className="small fw-bold">Quantity</Form.Label>
          <Form.Select
            size="sm"
            value={quantity}
            onChange={(e) => setQuantity(parseInt(e.target.value))}
          >
            {[1, 2, 3, 4, 5].map((num) => (
              <option key={num} value={num}>
                {num}
              </option>
            ))}
          </Form.Select>
        </Form.Group>

        <Button
          variant="primary"
          className="w-100 fw-bold"
          onClick={handleAddToCart}
        >
          Add to Cart
        </Button>
      </Card.Body>
      <Card.Footer className="bg-light text-center small">
        ⭐ {shoe.rating || 'N/A'} | Stock: {shoe.stock || 'Available'}
      </Card.Footer>
    </Card>
  );
};

export default ShoeCard;
