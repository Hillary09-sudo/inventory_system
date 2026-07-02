"""
CLI-based interface for interacting with the inventory management system API.
Allows users to manage inventory items from the command line.
"""

import requests
import json
from typing import Optional, Dict
from tabulate import tabulate


class InventoryCLI:
    """CLI interface for inventory management."""
    
    def __init__(self, api_url: str = "http://localhost:5000"):
        """Initialize CLI with API base URL."""
        self.api_url = api_url
        self.session = requests.Session()
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Optional[Dict]:
        """Make HTTP request to API."""
        try:
            url = f"{self.api_url}{endpoint}"
            
            if method == "GET":
                response = self.session.get(url)
            elif method == "POST":
                response = self.session.post(url, json=data)
            elif method == "PATCH":
                response = self.session.patch(url, json=data)
            elif method == "DELETE":
                response = self.session.delete(url)
            else:
                print("Invalid HTTP method")
                return None
            
            if response.status_code >= 400:
                error_data = response.json() if response.content else {}
                print(f"Error: {error_data.get('message', 'Unknown error')}")
                return None
            
            return response.json()
        
        except requests.ConnectionError:
            print("Error: Cannot connect to API. Make sure the server is running on", self.api_url)
            return None
        except Exception as e:
            print(f"Error: {str(e)}")
            return None
    
    def check_health(self) -> bool:
        """Check if API is accessible."""
        response = self._make_request("GET", "/health")
        return response is not None
    
    def view_all_items(self):
        """View all inventory items."""
        response = self._make_request("GET", "/inventory")
        
        if response and response.get("status") == "success":
            items = response.get("data", [])
            
            if not items:
                print("No items in inventory")
                return
            
            # Prepare table data
            table_data = []
            for item in items:
                table_data.append([
                    item["id"],
                    item["product_name"],
                    item["brands"],
                    item.get("barcode", "N/A"),
                    item["quantity_in_stock"],
                    f"${item['price']:.2f}"
                ])
            
            headers = ["ID", "Product Name", "Brand", "Barcode", "Stock", "Price"]
            print("\n" + tabulate(table_data, headers=headers, tablefmt="grid"))
            print(f"\nTotal items: {response.get('count', 0)}\n")
    
    def view_item(self, item_id: int):
        """View details of a specific item."""
        response = self._make_request("GET", f"/inventory/{item_id}")
        
        if response and response.get("status") == "success":
            item = response.get("data", {})
            
            print("\n" + "="*50)
            print(f"Product ID: {item['id']}")
            print(f"Product Name: {item['product_name']}")
            print(f"Brand: {item['brands']}")
            print(f"Barcode: {item.get('barcode', 'N/A')}")
            print(f"Categories: {item.get('categories', 'N/A')}")
            print(f"Stock Quantity: {item['quantity_in_stock']}")
            print(f"Price: ${item['price']:.2f}")
            print(f"Ingredients: {item.get('ingredients_text', 'N/A')}")
            
            if item.get("nutritional_info"):
                print("\nNutritional Information (per serving):")
                for key, value in item["nutritional_info"].items():
                    print(f"  {key}: {value}")
            
            print("="*50 + "\n")
    
    def add_item(self):
        """Add a new inventory item."""
        print("\n--- Add New Inventory Item ---")
        
        try:
            product_name = input("Product Name: ").strip()
            if not product_name:
                print("Product name cannot be empty")
                return
            
            brands = input("Brand: ").strip()
            barcode = input("Barcode (optional): ").strip()
            categories = input("Categories (optional): ").strip()
            ingredients = input("Ingredients (optional): ").strip()
            
            price = float(input("Price ($): "))
            quantity = int(input("Quantity in Stock: "))
            
            data = {
                "product_name": product_name,
                "brands": brands,
                "barcode": barcode,
                "categories": categories,
                "ingredients_text": ingredients,
                "price": price,
                "quantity_in_stock": quantity
            }
            
            response = self._make_request("POST", "/inventory", data)
            
            if response and response.get("status") == "success":
                item = response.get("data", {})
                print(f"✓ Item added successfully! (ID: {item['id']})\n")
            
        except ValueError:
            print("Invalid input. Please enter valid numbers for price and quantity.\n")
        except Exception as e:
            print(f"Error: {str(e)}\n")
    
    def update_item(self):
        """Update an existing inventory item."""
        print("\n--- Update Inventory Item ---")
        
        try:
            item_id = int(input("Enter Item ID to update: "))
            
            # First, get the current item
            response = self._make_request("GET", f"/inventory/{item_id}")
            if not response or response.get("status") != "success":
                return
            
            current_item = response.get("data", {})
            
            print(f"\nCurrent details for '{current_item['product_name']}':")
            print(f"  Price: ${current_item['price']:.2f}")
            print(f"  Stock: {current_item['quantity_in_stock']}")
            
            print("\nLeave empty to keep current value:")
            
            # Get updates
            updates = {}
            
            new_price = input("New Price ($, press Enter to skip): ").strip()
            if new_price:
                updates["price"] = float(new_price)
            
            new_quantity = input("New Quantity in Stock (press Enter to skip): ").strip()
            if new_quantity:
                updates["quantity_in_stock"] = int(new_quantity)
            
            new_product_name = input("New Product Name (press Enter to skip): ").strip()
            if new_product_name:
                updates["product_name"] = new_product_name
            
            if not updates:
                print("No updates provided.\n")
                return
            
            response = self._make_request("PATCH", f"/inventory/{item_id}", updates)
            
            if response and response.get("status") == "success":
                print(f"✓ Item updated successfully!\n")
            
        except ValueError:
            print("Invalid input. Please enter valid numbers.\n")
        except Exception as e:
            print(f"Error: {str(e)}\n")
    
    def delete_item(self):
        """Delete an inventory item."""
        print("\n--- Delete Inventory Item ---")
        
        try:
            item_id = int(input("Enter Item ID to delete: "))
            
            # Confirm deletion
            response = self._make_request("GET", f"/inventory/{item_id}")
            if not response or response.get("status") != "success":
                return
            
            item = response.get("data", {})
            confirm = input(f"Are you sure you want to delete '{item['product_name']}'? (yes/no): ").strip().lower()
            
            if confirm != "yes":
                print("Deletion cancelled.\n")
                return
            
            response = self._make_request("DELETE", f"/inventory/{item_id}")
            
            if response and response.get("status") == "success":
                print(f"✓ Item deleted successfully!\n")
            
        except ValueError:
            print("Invalid input. Please enter a valid item ID.\n")
        except Exception as e:
            print(f"Error: {str(e)}\n")
    
    def search_api_by_barcode(self):
        """Search for product in OpenFoodFacts API by barcode."""
        print("\n--- Search Product by Barcode (OpenFoodFacts) ---")
        
        barcode = input("Enter Barcode: ").strip()
        if not barcode:
            print("Barcode cannot be empty.\n")
            return
        
        response = self._make_request("GET", f"/inventory/search/barcode/{barcode}")
        
        if response and response.get("status") == "success":
            product = response.get("data", {})
            
            print("\n" + "="*50)
            print("Product Found in OpenFoodFacts:")
            print(f"Product Name: {product.get('product_name', 'N/A')}")
            print(f"Brand: {product.get('brands', 'N/A')}")
            print(f"Categories: {product.get('categories', 'N/A')}")
            print(f"Ingredients: {product.get('ingredients_text', 'N/A')}")
            
            if product.get("nutritional_info"):
                print("\nNutritional Information:")
                for key, value in product["nutritional_info"].items():
                    print(f"  {key}: {value}")
            
            print("="*50 + "\n")
            
            # Ask if user wants to add to inventory
            add = input("Would you like to add this product to inventory? (yes/no): ").strip().lower()
            if add == "yes":
                self._add_from_api(product)
    
    def search_api_by_name(self):
        """Search for product in OpenFoodFacts API by name."""
        print("\n--- Search Product by Name (OpenFoodFacts) ---")
        
        product_name = input("Enter Product Name: ").strip()
        if not product_name:
            print("Product name cannot be empty.\n")
            return
        
        response = self._make_request("POST", "/inventory/search/name", {"product_name": product_name})
        
        if response and response.get("status") == "success":
            product = response.get("data", {})
            
            print("\n" + "="*50)
            print("Product Found in OpenFoodFacts:")
            print(f"Product Name: {product.get('product_name', 'N/A')}")
            print(f"Brand: {product.get('brands', 'N/A')}")
            print(f"Categories: {product.get('categories', 'N/A')}")
            print(f"Ingredients: {product.get('ingredients_text', 'N/A')}")
            
            if product.get("nutritional_info"):
                print("\nNutritional Information:")
                for key, value in product["nutritional_info"].items():
                    print(f"  {key}: {value}")
            
            print("="*50 + "\n")
            
            # Ask if user wants to add to inventory
            add = input("Would you like to add this product to inventory? (yes/no): ").strip().lower()
            if add == "yes":
                self._add_from_api(product)
    
    def _add_from_api(self, product: Dict):
        """Add product from API to inventory."""
        try:
            price = float(input("Enter Price ($): "))
            quantity = int(input("Enter Quantity in Stock: "))
            
            data = {
                "product_name": product.get("product_name", ""),
                "brands": product.get("brands", ""),
                "barcode": product.get("barcode", ""),
                "categories": product.get("categories", ""),
                "ingredients_text": product.get("ingredients_text", ""),
                "price": price,
                "quantity_in_stock": quantity,
                "nutritional_info": product.get("nutritional_info", {})
            }
            
            response = self._make_request("POST", "/inventory", data)
            
            if response and response.get("status") == "success":
                item = response.get("data", {})
                print(f"✓ Product added to inventory successfully! (ID: {item['id']})\n")
        
        except ValueError:
            print("Invalid input. Please enter valid numbers.\n")
        except Exception as e:
            print(f"Error: {str(e)}\n")
    
    def run(self):
        """Run the CLI application."""
        print("\n" + "="*60)
        print("Welcome to Inventory Management System CLI")
        print("="*60)
        
        # Check if API is running
        if not self.check_health():
            print("\nWarning: Cannot connect to API server.")
            print("Make sure the Flask app is running: python app.py")
            return
        
        print("\n✓ Connected to API server\n")
        
        while True:
            print("\n--- Main Menu ---")
            print("1. View All Items")
            print("2. View Item Details")
            print("3. Add New Item")
            print("4. Update Item")
            print("5. Delete Item")
            print("6. Search by Barcode (OpenFoodFacts)")
            print("7. Search by Name (OpenFoodFacts)")
            print("8. Exit")
            
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == "1":
                self.view_all_items()
            elif choice == "2":
                try:
                    item_id = int(input("Enter Item ID: "))
                    self.view_item(item_id)
                except ValueError:
                    print("Invalid input. Please enter a valid item ID.\n")
            elif choice == "3":
                self.add_item()
            elif choice == "4":
                self.update_item()
            elif choice == "5":
                self.delete_item()
            elif choice == "6":
                self.search_api_by_barcode()
            elif choice == "7":
                self.search_api_by_name()
            elif choice == "8":
                print("\nThank you for using Inventory Management System!")
                print("="*60 + "\n")
                break
            else:
                print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    try:
        cli = InventoryCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
