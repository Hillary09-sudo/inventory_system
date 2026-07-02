# Changelog - Inventory Management System

## [1.0.0] - 2026-07-03

### Added - Flask API Module
- RESTful API endpoints for CRUD operations
  - GET /inventory - Retrieve all items
  - GET /inventory/<id> - Retrieve single item
  - POST /inventory - Create new item
  - PATCH /inventory/<id> - Update item
  - DELETE /inventory/<id> - Delete item
- Request validation and error handling
- CORS support for cross-origin requests
- Health check endpoint

### Added - External API Integration
- OpenFoodFacts API integration
  - Search products by barcode
  - Search products by name
- API response formatting
- Error handling and timeout management

### Added - CLI Interface
- Interactive command-line interface
  - View all items with formatted tables
  - CRUD operations via menu
  - Search products from OpenFoodFacts
  - Add fetched products to inventory
- Error handling and user feedback

### Added - Testing Suite
- Unit tests for Flask API (30+ tests)
  - CRUD operation validation
  - Error handling and edge cases
  - External API integration mocking
- Unit tests for external API (12+ tests)
- Mock API responses with unittest.mock
- Test coverage for all features
