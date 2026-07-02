"""
External API integration module for fetching product data from OpenFoodFacts API.
"""

import requests
from typing import Dict, Optional


class OpenFoodFactsAPI:
    """Integration with OpenFoodFacts API to fetch product details."""
    
    BASE_URL = "https://world.openfoodfacts.org"
    SEARCH_ENDPOINT = "/api/v0/products"
    
    @staticmethod
    def fetch_by_barcode(barcode: str) -> Optional[Dict]:
        """
        Fetch product details by barcode from OpenFoodFacts API.
        
        Args:
            barcode: Product barcode (UPC/EAN)
            
        Returns:
            Product data if found, None otherwise
        """
        try:
            url = f"{OpenFoodFactsAPI.BASE_URL}{OpenFoodFactsAPI.SEARCH_ENDPOINT}/{barcode}.json"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == 1:  # Success status
                    return data.get("product")
            return None
        except requests.RequestException as e:
            print(f"Error fetching from OpenFoodFacts API: {e}")
            return None
    
    @staticmethod
    def fetch_by_name(product_name: str) -> Optional[Dict]:
        """
        Fetch product details by name from OpenFoodFacts API.
        
        Args:
            product_name: Name of the product to search
            
        Returns:
            First matching product data if found, None otherwise
        """
        try:
            url = f"{OpenFoodFactsAPI.BASE_URL}/cgi/search.pl"
            params = {
                "search_terms": product_name,
                "search_simple": 1,
                "action": "process",
                "json": 1
            }
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                products = data.get("products", [])
                if products:
                    return products[0]  # Return first match
            return None
        except requests.RequestException as e:
            print(f"Error fetching from OpenFoodFacts API: {e}")
            return None


def format_api_response(api_data: Dict) -> Dict:
    """
    Format OpenFoodFacts API response to match our inventory structure.
    
    Args:
        api_data: Raw data from OpenFoodFacts API
        
    Returns:
        Formatted product data
    """
    if not api_data:
        return {}
    
    formatted = {
        "product_name": api_data.get("product_name", "Unknown"),
        "brands": api_data.get("brands", "Unknown"),
        "barcode": api_data.get("code", ""),
        "categories": api_data.get("categories", ""),
        "ingredients_text": api_data.get("ingredients_text", ""),
        "nutritional_info": {}
    }
    
    # Extract nutritional information if available
    if "nutriments" in api_data:
        nutriments = api_data["nutriments"]
        formatted["nutritional_info"] = {
            "energy_kcal": nutriments.get("energy-kcal", 0),
            "protein_g": nutriments.get("proteins", 0),
            "fat_g": nutriments.get("fat", 0),
            "carbohydrates_g": nutriments.get("carbohydrates", 0)
        }
    
    return formatted
