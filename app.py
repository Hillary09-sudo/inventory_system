"""
Flask-based REST API for inventory management system.
Provides CRUD endpoints for managing inventory items.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from typing import Tuple, Dict, Any
from mock_database import MOCK_INVENTORY, get_next_id
from external_api import OpenFoodFactsAPI, format_api_response

# Initialize Flask application
app = Flask(__name__)
CORS(app)


# Helper functions
def find_item_by_id(item_id: int) -> int:
    """Find the index of an item by ID."""
    for idx, item in enumerate(MOCK_INVENTORY):
        if item["id"] == item_id:
            return idx
    return -1


def validate_inventory_item(data: Dict) -> Tuple[bool, str]:
    """Validate inventory item data."""
    required_fields = ["product_name", "brands", "price", "quantity_in_stock"]
    
    for field in required_fields:
        if field not in data or data[field] is None:
            return False, f"Missing required field: {field}"
    
    try:
        float(data["price"])
        int(data["quantity_in_stock"])
    except (ValueError, TypeError):
        return False, "Price must be a number and quantity must be an integer"
    
    if data["price"] < 0 or data["quantity_in_stock"] < 0:
        return False, "Price and quantity cannot be negative"
    
    return True, ""


# ==================== CRUD Endpoints ====================

@app.route("/inventory", methods=["GET"])
def get_all_items():
    """GET /inventory - Fetch all inventory items."""
    return jsonify({
        "status": "success",
        "data": MOCK_INVENTORY,
        "count": len(MOCK_INVENTORY)
    }), 200


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id: int):
    """GET /inventory/<id> - Fetch a single inventory item."""
    idx = find_item_by_id(item_id)
    
    if idx == -1:
        return jsonify({
            "status": "error",
            "message": f"Item with ID {item_id} not found"
        }), 404
    
    return jsonify({
        "status": "success",
        "data": MOCK_INVENTORY[idx]
    }), 200


@app.route("/inventory", methods=["POST"])
def add_item():
    """POST /inventory - Add a new inventory item."""
    data = request.get_json()
    
    if not data:
        return jsonify({
            "status": "error",
            "message": "Request body cannot be empty"
        }), 400
    
    # Validate required fields
    is_valid, error_msg = validate_inventory_item(data)
    if not is_valid:
        return jsonify({
            "status": "error",
            "message": error_msg
        }), 400
    
    # Create new item
    new_item = {
        "id": get_next_id(),
        "product_name": data["product_name"],
        "brands": data.get("brands", ""),
        "barcode": data.get("barcode", ""),
        "categories": data.get("categories", ""),
        "ingredients_text": data.get("ingredients_text", ""),
        "quantity_in_stock": int(data["quantity_in_stock"]),
        "price": float(data["price"]),
        "nutritional_info": data.get("nutritional_info", {})
    }
    
    MOCK_INVENTORY.append(new_item)
    
    return jsonify({
        "status": "success",
        "message": "Item added successfully",
        "data": new_item
    }), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id: int):
    """PATCH /inventory/<id> - Update an inventory item."""
    idx = find_item_by_id(item_id)
    
    if idx == -1:
        return jsonify({
            "status": "error",
            "message": f"Item with ID {item_id} not found"
        }), 404
    
    data = request.get_json()
    if not data:
        return jsonify({
            "status": "error",
            "message": "Request body cannot be empty"
        }), 400
    
    # Update allowed fields
    allowed_fields = ["product_name", "brands", "price", "quantity_in_stock", 
                     "barcode", "categories", "ingredients_text", "nutritional_info"]
    
    for field in allowed_fields:
        if field in data:
            if field in ["price", "quantity_in_stock"]:
                try:
                    if field == "price":
                        MOCK_INVENTORY[idx][field] = float(data[field])
                    else:
                        MOCK_INVENTORY[idx][field] = int(data[field])
                except (ValueError, TypeError):
                    return jsonify({
                        "status": "error",
                        "message": f"Invalid value for {field}"
                    }), 400
            else:
                MOCK_INVENTORY[idx][field] = data[field]
    
    return jsonify({
        "status": "success",
        "message": "Item updated successfully",
        "data": MOCK_INVENTORY[idx]
    }), 200


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id: int):
    """DELETE /inventory/<id> - Delete an inventory item."""
    idx = find_item_by_id(item_id)
    
    if idx == -1:
        return jsonify({
            "status": "error",
            "message": f"Item with ID {item_id} not found"
        }), 404
    
    deleted_item = MOCK_INVENTORY.pop(idx)
    
    return jsonify({
        "status": "success",
        "message": "Item deleted successfully",
        "data": deleted_item
    }), 200


# ==================== External API Integration Endpoints ====================

@app.route("/inventory/search/barcode/<barcode>", methods=["GET"])
def search_by_barcode(barcode: str):
    """GET /inventory/search/barcode/<barcode> - Search product by barcode from OpenFoodFacts."""
    try:
        api_data = OpenFoodFactsAPI.fetch_by_barcode(barcode)
        
        if not api_data:
            return jsonify({
                "status": "error",
                "message": f"Product with barcode {barcode} not found in OpenFoodFacts"
            }), 404
        
        formatted_data = format_api_response(api_data)
        
        return jsonify({
            "status": "success",
            "data": formatted_data
        }), 200
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route("/inventory/search/name", methods=["POST"])
def search_by_name():
    """POST /inventory/search/name - Search product by name from OpenFoodFacts."""
    data = request.get_json()
    
    if not data or "product_name" not in data:
        return jsonify({
            "status": "error",
            "message": "Product name is required"
        }), 400
    
    try:
        product_name = data["product_name"]
        api_data = OpenFoodFactsAPI.fetch_by_name(product_name)
        
        if not api_data:
            return jsonify({
                "status": "error",
                "message": f"Product '{product_name}' not found in OpenFoodFacts"
            }), 404
        
        formatted_data = format_api_response(api_data)
        
        return jsonify({
            "status": "success",
            "data": formatted_data
        }), 200
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# ==================== Health Check ====================

@app.route("/health", methods=["GET"])
def health_check():
    """GET /health - Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "message": "Inventory API is running"
    }), 200


# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return jsonify({
        "status": "error",
        "message": "Internal server error"
    }), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
