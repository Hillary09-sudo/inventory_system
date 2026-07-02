"""
Mock database module for inventory management system.
Simulates a product database similar to OpenFoodFacts API structure.
"""

# Mock inventory database
MOCK_INVENTORY = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brands": "Silk",
        "barcode": "0025000428001",
        "categories": "Plant-based beverages",
        "ingredients_text": "Filtered water, almonds, cane sugar, sea salt, potassium chloride",
        "quantity_in_stock": 50,
        "price": 4.99,
        "nutritional_info": {
            "energy_kcal": 30,
            "protein_g": 1,
            "fat_g": 2.5,
            "carbohydrates_g": 1
        }
    },
    {
        "id": 2,
        "product_name": "Whole Wheat Bread",
        "brands": "Nature's Own",
        "barcode": "0070000019009",
        "categories": "Breads",
        "ingredients_text": "Whole wheat flour, water, yeast, salt, dextrose",
        "quantity_in_stock": 30,
        "price": 2.99,
        "nutritional_info": {
            "energy_kcal": 250,
            "protein_g": 9,
            "fat_g": 3,
            "carbohydrates_g": 48
        }
    },
    {
        "id": 3,
        "product_name": "Greek Yogurt",
        "brands": "Fage",
        "barcode": "0716184042065",
        "categories": "Dairy products",
        "ingredients_text": "Milk, live cultures, whey",
        "quantity_in_stock": 45,
        "price": 5.99,
        "nutritional_info": {
            "energy_kcal": 100,
            "protein_g": 20,
            "fat_g": 0,
            "carbohydrates_g": 7
        }
    },
    {
        "id": 4,
        "product_name": "Organic Spinach",
        "brands": "Fresh Farms",
        "barcode": "0070560803047",
        "categories": "Vegetables",
        "ingredients_text": "100% Spinach",
        "quantity_in_stock": 60,
        "price": 3.49,
        "nutritional_info": {
            "energy_kcal": 23,
            "protein_g": 2.7,
            "fat_g": 0.4,
            "carbohydrates_g": 3.6
        }
    }
]

# Counter for generating new IDs
_id_counter = max([item["id"] for item in MOCK_INVENTORY]) if MOCK_INVENTORY else 0


def get_next_id():
    """Generate the next available ID."""
    global _id_counter
    _id_counter += 1
    return _id_counter


def reset_database():
    """Reset database to initial state (useful for testing)."""
    global _id_counter, MOCK_INVENTORY
    MOCK_INVENTORY = [
        {
            "id": 1,
            "product_name": "Organic Almond Milk",
            "brands": "Silk",
            "barcode": "0025000428001",
            "categories": "Plant-based beverages",
            "ingredients_text": "Filtered water, almonds, cane sugar, sea salt, potassium chloride",
            "quantity_in_stock": 50,
            "price": 4.99,
            "nutritional_info": {
                "energy_kcal": 30,
                "protein_g": 1,
                "fat_g": 2.5,
                "carbohydrates_g": 1
            }
        },
        {
            "id": 2,
            "product_name": "Whole Wheat Bread",
            "brands": "Nature's Own",
            "barcode": "0070000019009",
            "categories": "Breads",
            "ingredients_text": "Whole wheat flour, water, yeast, salt, dextrose",
            "quantity_in_stock": 30,
            "price": 2.99,
            "nutritional_info": {
                "energy_kcal": 250,
                "protein_g": 9,
                "fat_g": 3,
                "carbohydrates_g": 48
            }
        },
        {
            "id": 3,
            "product_name": "Greek Yogurt",
            "brands": "Fage",
            "barcode": "0716184042065",
            "categories": "Dairy products",
            "ingredients_text": "Milk, live cultures, whey",
            "quantity_in_stock": 45,
            "price": 5.99,
            "nutritional_info": {
                "energy_kcal": 100,
                "protein_g": 20,
                "fat_g": 0,
                "carbohydrates_g": 7
            }
        },
        {
            "id": 4,
            "product_name": "Organic Spinach",
            "brands": "Fresh Farms",
            "barcode": "0070560803047",
            "categories": "Vegetables",
            "ingredients_text": "100% Spinach",
            "quantity_in_stock": 60,
            "price": 3.49,
            "nutritional_info": {
                "energy_kcal": 23,
                "protein_g": 2.7,
                "fat_g": 0.4,
                "carbohydrates_g": 3.6
            }
        }
    ]
    _id_counter = 4
