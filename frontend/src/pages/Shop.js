import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Button, Spinner, Alert, InputGroup, Form } from 'react-bootstrap';
import ShoeCard from '../components/ShoeCard';
import { shoeService } from '../services';
import '../styles/Shop.css';

const Shop = () => {
  const [shoes, setShoes] = useState([]);
  const [filteredShoes, setFilteredShoes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [searchQuery, setSearchQuery] = useState('');

  const categories = ['All', 'Sports', 'Casual', 'Formal', 'Sneakers', 'Boots'];

  useEffect(() => {
    fetchShoes();
  }, []);

  useEffect(() => {
    filterShoes();
  }, [shoes, selectedCategory, searchQuery]);

  const fetchShoes = async () => {
    try {
      setLoading(true);
      const response = await shoeService.getAllShoes();
      setShoes(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to load shoes. Please try again later.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const filterShoes = () => {
    let filtered = shoes;

    if (selectedCategory !== 'All') {
      filtered = filtered.filter(
        (shoe) => shoe.category === selectedCategory
      );
    }

    if (searchQuery.trim()) {
      filtered = filtered.filter(
        (shoe) =>
          shoe.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
          shoe.brand.toLowerCase().includes(searchQuery.toLowerCase())
      );
    }

    setFilteredShoes(filtered);
  };

  return (
    <Container className="shop-container py-5">
      <h1 className="mb-4 text-center fw-bold">👟 Shop Shoes</h1>

      {error && <Alert variant="danger">{error}</Alert>}

      {/* Search Bar */}
      <Row className="mb-4">
        <Col md={8} className="mx-auto">
          <InputGroup>
            <InputGroup.Text>🔍</InputGroup.Text>
            <Form.Control
              placeholder="Search by name or brand..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </InputGroup>
        </Col>
      </Row>

      {/* Category Filter */}
      <Row className="mb-4 justify-content-center">
        <Col md={10}>
          <div className="category-filter d-flex gap-2 flex-wrap justify-content-center">
            {categories.map((cat) => (
              <Button
                key={cat}
                variant={selectedCategory === cat ? 'primary' : 'outline-primary'}
                onClick={() => setSelectedCategory(cat)}
                size="sm"
              >
                {cat}
              </Button>
            ))}
          </div>
        </Col>
      </Row>

      {/* Shoes Grid */}
      {loading ? (
        <div className="text-center py-5">
          <Spinner animation="border" role="status">
            <span className="visually-hidden">Loading...</span>
          </Spinner>
        </div>
      ) : filteredShoes.length > 0 ? (
        <Row xs={1} sm={2} md={3} lg={4} className="g-4">
          {filteredShoes.map((shoe) => (
            <Col key={shoe._id}>
              <ShoeCard shoe={shoe} />
            </Col>
          ))}
        </Row>
      ) : (
        <Alert variant="info" className="text-center">
          No shoes found. Try adjusting your filters.
        </Alert>
      )}

      <p className="text-center text-muted mt-4">
        Showing {filteredShoes.length} of {shoes.length} shoes
      </p>
    </Container>
  );
};

export default Shop;
