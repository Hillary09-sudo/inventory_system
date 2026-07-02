"""
Unit tests for Flask API endpoints.
Tests CRUD operations and external API integration.
"""

import pytest
import json
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from mock_database import MOCK_INVENTORY, reset_database


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app.config["TESTING"] = True
    
    with app.test_client() as client:
        # Reset database before each test
        reset_database()
        yield client


@pytest.fixture
def sample_item():
    """Sample inventory item for testing."""
    return {
        "product_name": "Test Product",
        "brands": "Test Brand",
        "price": 9.99,
        "quantity_in_stock": 10,
        "barcode": "0123456789",
        "categories": "Test Category",
        "ingredients_text": "Test ingredients"
    }


class TestHealthCheck:
    """Tests for health check endpoint."""
    
    def test_health_check(self, client):
        """Test GET /health endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["status"] == "healthy"


class TestGetAllItems:
    """Tests for GET /inventory endpoint."""
    
    def test_get_all_items(self, client):
        """Test retrieving all inventory items."""
        response = client.get("/inventory")
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["status"] == "success"
        assert isinstance(data["data"], list)
        assert data["count"] > 0
    
    def test_get_all_items_structure(self, client):
        """Test that returned items have correct structure."""
        response = client.get("/inventory")
        data = json.loads(response.data)
        
        items = data["data"]
        assert len(items) > 0
        
        # Check first item structure
        item = items[0]
        required_fields = ["id", "product_name", "brands", "price", "quantity_in_stock"]
        for field in required_fields:
            assert field in item


class TestGetSingleItem:
    """Tests for GET /inventory/<id> endpoint."""
    
    def test_get_existing_item(self, client):
        """Test retrieving an existing item."""
        response = client.get("/inventory/1")
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["status"] == "success"
        assert data["data"]["id"] == 1
    
    def test_get_nonexistent_item(self, client):
        """Test retrieving a non-existent item."""
        response = client.get("/inventory/99999")
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert data["status"] == "error"


class TestAddItem:
    """Tests for POST /inventory endpoint."""
    
    def test_add_valid_item(self, client, sample_item):
        """Test adding a valid item."""
        initial_count = len(MOCK_INVENTORY)
        
        response = client.post(
            "/inventory",
            data=json.dumps(sample_item),
            content_type="application/json"
        )
        assert response.status_code == 201
        
        data = json.loads(response.data)
        assert data["status"] == "success"
        assert data["data"]["product_name"] == sample_item["product_name"]
        assert len(MOCK_INVENTORY) == initial_count + 1
    
    def test_add_item_missing_required_field(self, client):
        """Test adding item with missing required field."""
        incomplete_item = {
            "product_name": "Test",
            "brands": "Test Brand"
            # Missing price and quantity_in_stock
        }
        
        response = client.post(
            "/inventory",
            data=json.dumps(incomplete_item),
            content_type="application/json"
        )
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert data["status"] == "error"
    
    def test_add_item_invalid_price(self, client, sample_item):
        """Test adding item with invalid price."""
        sample_item["price"] = "invalid"
        
        response = client.post(
            "/inventory",
            data=json.dumps(sample_item),
            content_type="application/json"
        )
        assert response.status_code == 400
    
    def test_add_item_negative_price(self, client, sample_item):
        """Test adding item with negative price."""
        sample_item["price"] = -5.0
        
        response = client.post(
            "/inventory",
            data=json.dumps(sample_item),
            content_type="application/json"
        )
        assert response.status_code == 400
    
    def test_add_item_empty_body(self, client):
        """Test adding item with empty body."""
        response = client.post(
            "/inventory",
            data=json.dumps({}),
            content_type="application/json"
        )
        assert response.status_code == 400


class TestUpdateItem:
    """Tests for PATCH /inventory/<id> endpoint."""
    
    def test_update_existing_item(self, client):
        """Test updating an existing item."""
        update_data = {
            "price": 19.99,
            "quantity_in_stock": 25
        }
        
        response = client.patch(
            "/inventory/1",
            data=json.dumps(update_data),
            content_type="application/json"
        )
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["status"] == "success"
        assert data["data"]["price"] == 19.99
        assert data["data"]["quantity_in_stock"] == 25
    
    def test_update_nonexistent_item(self, client):
        """Test updating a non-existent item."""
        response = client.patch(
            "/inventory/99999",
            data=json.dumps({"price": 10.0}),
            content_type="application/json"
        )
        assert response.status_code == 404
    
    def test_update_invalid_price(self, client):
        """Test updating item with invalid price."""
        response = client.patch(
            "/inventory/1",
            data=json.dumps({"price": "invalid"}),
            content_type="application/json"
        )
        assert response.status_code == 400
    
    def test_update_multiple_fields(self, client):
        """Test updating multiple fields."""
        update_data = {
            "product_name": "Updated Name",
            "brands": "Updated Brand",
            "price": 15.99
        }
        
        response = client.patch(
            "/inventory/1",
            data=json.dumps(update_data),
            content_type="application/json"
        )
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["data"]["product_name"] == "Updated Name"
        assert data["data"]["brands"] == "Updated Brand"


class TestDeleteItem:
    """Tests for DELETE /inventory/<id> endpoint."""
    
    def test_delete_existing_item(self, client):
        """Test deleting an existing item."""
        initial_count = len(MOCK_INVENTORY)
        
        response = client.delete("/inventory/1")
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["status"] == "success"
        assert len(MOCK_INVENTORY) == initial_count - 1
    
    def test_delete_nonexistent_item(self, client):
        """Test deleting a non-existent item."""
        response = client.delete("/inventory/99999")
        assert response.status_code == 404
    
    def test_delete_and_verify_removal(self, client):
        """Test that deleted item is no longer retrievable."""
        # Delete item
        response = client.delete("/inventory/1")
        assert response.status_code == 200
        
        # Try to retrieve deleted item
        response = client.get("/inventory/1")
        assert response.status_code == 404


class TestExternalAPIIntegration:
    """Tests for external API integration endpoints."""
    
    @patch("external_api.OpenFoodFactsAPI.fetch_by_barcode")
    def test_search_by_barcode_success(self, mock_fetch, client):
        """Test searching by barcode with successful API response."""
        mock_product = {
            "product_name": "Mock Product",
            "brands": "Mock Brand",
            "code": "0123456789",
            "categories": "Test",
            "ingredients_text": "Mock ingredients",
            "nutriments": {
                "energy-kcal": 100,
                "proteins": 5,
                "fat": 3,
                "carbohydrates": 10
            }
        }
        mock_fetch.return_value = mock_product
        
        response = client.get("/inventory/search/barcode/0123456789")
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["status"] == "success"
        assert data["data"]["product_name"] == "Mock Product"
    
    @patch("external_api.OpenFoodFactsAPI.fetch_by_barcode")
    def test_search_by_barcode_not_found(self, mock_fetch, client):
        """Test searching by barcode when product not found."""
        mock_fetch.return_value = None
        
        response = client.get("/inventory/search/barcode/0000000000")
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert data["status"] == "error"
    
    @patch("external_api.OpenFoodFactsAPI.fetch_by_name")
    def test_search_by_name_success(self, mock_fetch, client):
        """Test searching by name with successful API response."""
        mock_product = {
            "product_name": "Mock Product",
            "brands": "Mock Brand",
            "code": "0123456789",
            "categories": "Test",
            "ingredients_text": "Mock ingredients"
        }
        mock_fetch.return_value = mock_product
        
        response = client.post(
            "/inventory/search/name",
            data=json.dumps({"product_name": "Test Product"}),
            content_type="application/json"
        )
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data["status"] == "success"
    
    def test_search_by_name_missing_product_name(self, client):
        """Test searching by name without product_name."""
        response = client.post(
            "/inventory/search/name",
            data=json.dumps({}),
            content_type="application/json"
        )
        assert response.status_code == 400


class TestErrorHandling:
    """Tests for error handling."""
    
    def test_404_error(self, client):
        """Test 404 error handling."""
        response = client.get("/nonexistent-endpoint")
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert data["status"] == "error"
    
    def test_invalid_json(self, client):
        """Test handling of invalid JSON."""
        response = client.post(
            "/inventory",
            data="invalid json",
            content_type="application/json"
        )
        assert response.status_code >= 400


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
