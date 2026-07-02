"""
Unit tests for external API integration module.
Tests OpenFoodFacts API interactions and data formatting.
"""

import pytest
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from external_api import OpenFoodFactsAPI, format_api_response


class TestOpenFoodFactsAPIBarcode:
    """Tests for barcode search functionality."""
    
    @patch("external_api.requests.get")
    def test_fetch_by_barcode_success(self, mock_get):
        """Test successful barcode lookup."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "status": 1,
            "product": {
                "product_name": "Test Product",
                "brands": "Test Brand"
            }
        }
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_by_barcode("0123456789")
        
        assert result is not None
        assert result["product_name"] == "Test Product"
    
    @patch("external_api.requests.get")
    def test_fetch_by_barcode_not_found(self, mock_get):
        """Test barcode lookup when product not found."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"status": 0}
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_by_barcode("0000000000")
        
        assert result is None
    
    @patch("external_api.requests.get")
    def test_fetch_by_barcode_api_error(self, mock_get):
        """Test barcode lookup with API error."""
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_by_barcode("0123456789")
        
        assert result is None
    
    @patch("external_api.requests.get")
    def test_fetch_by_barcode_connection_error(self, mock_get):
        """Test barcode lookup with connection error."""
        mock_get.side_effect = Exception("Connection error")
        
        result = OpenFoodFactsAPI.fetch_by_barcode("0123456789")
        
        assert result is None


class TestOpenFoodFactsAPIName:
    """Tests for product name search functionality."""
    
    @patch("external_api.requests.get")
    def test_fetch_by_name_success(self, mock_get):
        """Test successful name search."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "products": [
                {
                    "product_name": "Test Product",
                    "brands": "Test Brand"
                }
            ]
        }
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_by_name("Test Product")
        
        assert result is not None
        assert result["product_name"] == "Test Product"
    
    @patch("external_api.requests.get")
    def test_fetch_by_name_multiple_results(self, mock_get):
        """Test name search returning multiple products."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "products": [
                {"product_name": "Product 1", "brands": "Brand 1"},
                {"product_name": "Product 2", "brands": "Brand 2"}
            ]
        }
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_by_name("Test")
        
        # Should return first result
        assert result is not None
        assert result["product_name"] == "Product 1"
    
    @patch("external_api.requests.get")
    def test_fetch_by_name_no_results(self, mock_get):
        """Test name search with no results."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"products": []}
        mock_get.return_value = mock_response
        
        result = OpenFoodFactsAPI.fetch_by_name("Nonexistent Product")
        
        assert result is None


class TestFormatAPIResponse:
    """Tests for API response formatting."""
    
    def test_format_valid_response(self):
        """Test formatting valid API response."""
        api_data = {
            "product_name": "Test Product",
            "brands": "Test Brand",
            "code": "0123456789",
            "categories": "Test Category",
            "ingredients_text": "Test ingredients",
            "nutriments": {
                "energy-kcal": 100,
                "proteins": 5,
                "fat": 3,
                "carbohydrates": 10
            }
        }
        
        result = format_api_response(api_data)
        
        assert result["product_name"] == "Test Product"
        assert result["brands"] == "Test Brand"
        assert result["barcode"] == "0123456789"
        assert result["nutritional_info"]["energy_kcal"] == 100
    
    def test_format_partial_response(self):
        """Test formatting partial API response."""
        api_data = {
            "product_name": "Test Product",
            "brands": "Test Brand"
        }
        
        result = format_api_response(api_data)
        
        assert result["product_name"] == "Test Product"
        assert result["brands"] == "Test Brand"
        assert result["barcode"] == ""
        assert result["nutritional_info"] == {}
    
    def test_format_empty_response(self):
        """Test formatting empty response."""
        result = format_api_response(None)
        
        assert result == {}
    
    def test_format_response_with_missing_fields(self):
        """Test formatting response with missing optional fields."""
        api_data = {
            "product_name": "Test Product"
        }
        
        result = format_api_response(api_data)
        
        assert result["product_name"] == "Test Product"
        assert result["brands"] == "Unknown"
        assert result["categories"] == ""


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
