# Inventory Management System

A comprehensive inventory management solution featuring a Flask-based REST API, CLI interface, and real-time product data integration from OpenFoodFacts API.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
  - [Running the API](#running-the-api)
  - [Running the CLI](#running-the-cli)
  - [API Endpoints](#api-endpoints)
- [Testing](#testing)
- [Examples](#examples)
- [Contributing](#contributing)

## ✨ Features

- **CRUD Operations**: Add, view, update, and delete inventory items
- **External API Integration**: Fetch product details from OpenFoodFacts API
- **REST API**: RESTful endpoints for programmatic access
- **CLI Interface**: User-friendly command-line interface for inventory management
- **Mock Database**: In-memory storage with sample data
- **Comprehensive Tests**: Unit tests with 80%+ code coverage
- **Error Handling**: Robust error handling for API failures and invalid inputs
- **Real-time Data**: Search and retrieve product details by barcode or name

## 📁 Project Structure

```
inventory_system/
├── app.py                    # Flask REST API application
├── cli.py                    # Command-line interface
├── external_api.py           # OpenFoodFacts API integration
├── mock_database.py          # Mock inventory database
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── .gitignore               # Git ignore file
└── tests/
    ├── __init__.py
    ├── test_app.py          # API endpoint tests
    └── test_external_api.py # External API integration tests
```

## 🔧 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Steps

1. **Clone or navigate to the project directory**:

```bash
cd inventory_system
```

2. **Create a virtual environment** (recommended):

```bash
python -m venv venv
```

3. **Activate the virtual environment**:

**On Linux/Mac**:
```bash
source venv/bin/activate
```

**On Windows**:
```bash
venv\Scripts\activate
```

4. **Install dependencies**:

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

No additional configuration is required for basic usage. The application includes:

- Default API URL: `http://localhost:5000`
- Mock database with sample inventory items
- CORS enabled for cross-origin requests

### Optional Environment Variables

Create a `.env` file in the project root (optional):

```env
FLASK_ENV=development
FLASK_DEBUG=true
API_PORT=5000
```

## 📖 Usage

### Running the API

Start the Flask API server:

```bash
python app.py
```

Expected output:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
```

The API will be available at `http://localhost:5000`

**Check API health**:
```bash
curl http://localhost:5000/health
```

### Running the CLI

Open a new terminal (keep the API server running) and start the CLI:

```bash
python cli.py
```

The CLI will present an interactive menu with the following options:

1. View All Items
2. View Item Details
3. Add New Item
4. Update Item
5. Delete Item
6. Search by Barcode (OpenFoodFacts)
7. Search by Name (OpenFoodFacts)
8. Exit

### API Endpoints

#### Health Check

- **GET** `/health`
  - Check if API is running
  - Response: `{"status": "healthy"}`

#### Inventory Management

**Get All Items**
- **GET** `/inventory`
- Response: Returns array of all inventory items

**Get Single Item**
- **GET** `/inventory/<id>`
- Parameters: `id` (integer) - Item ID
- Response: Single inventory item or 404 if not found

**Add New Item**
- **POST** `/inventory`
- Request Body:
```json
{
  "product_name": "Organic Almond Milk",
  "brands": "Silk",
  "barcode": "0025000428001",
  "categories": "Plant-based beverages",
  "ingredients_text": "Filtered water, almonds, cane sugar...",
  "price": 4.99,
  "quantity_in_stock": 50,
  "nutritional_info": {
    "energy_kcal": 30,
    "protein_g": 1,
    "fat_g": 2.5,
    "carbohydrates_g": 1
  }
}
```

**Update Item**
- **PATCH** `/inventory/<id>`
- Parameters: `id` (integer) - Item ID
- Request Body: Any fields to update (all fields optional)
```json
{
  "price": 5.99,
  "quantity_in_stock": 100
}
```

**Delete Item**
- **DELETE** `/inventory/<id>`
- Parameters: `id` (integer) - Item ID

#### External API Integration

**Search by Barcode**
- **GET** `/inventory/search/barcode/<barcode>`
- Parameters: `barcode` (string) - Product barcode
- Response: Formatted product data from OpenFoodFacts

**Search by Name**
- **POST** `/inventory/search/name`
- Request Body:
```json
{
  "product_name": "Almond Milk"
}
```
- Response: First matching product from OpenFoodFacts

## 🧪 Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run Tests with Coverage

```bash
pytest tests/ --cov=. --cov-report=html
```

This generates a detailed coverage report in `htmlcov/index.html`

### Run Specific Test File

```bash
pytest tests/test_app.py -v
pytest tests/test_external_api.py -v
```

### Test Coverage

The test suite includes:

- **CRUD Operations**: 15+ tests
- **API Error Handling**: 8+ tests
- **External API Integration**: 10+ tests
- **Data Validation**: 6+ tests

## 📝 Examples

### Example 1: Add an Item via API

```bash
curl -X POST http://localhost:5000/inventory \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Organic Milk",
    "brands": "Fresh Farms",
    "price": 3.99,
    "quantity_in_stock": 25
  }'
```

### Example 2: Update Item Price

```bash
curl -X PATCH http://localhost:5000/inventory/1 \
  -H "Content-Type: application/json" \
  -d '{
    "price": 4.99
  }'
```

### Example 3: Search Product by Barcode

```bash
curl http://localhost:5000/inventory/search/barcode/0025000428001
```

### Example 4: View All Inventory Items

```bash
curl http://localhost:5000/inventory | python -m json.tool
```

## 📊 Sample Data

The mock database includes 4 pre-loaded items:

1. **Organic Almond Milk** - Silk Brand (ID: 1)
   - Price: $4.99
   - Stock: 50 units

2. **Whole Wheat Bread** - Nature's Own (ID: 2)
   - Price: $2.99
   - Stock: 30 units

3. **Greek Yogurt** - Fage (ID: 3)
   - Price: $5.99
   - Stock: 45 units

4. **Organic Spinach** - Fresh Farms (ID: 4)
   - Price: $3.49
   - Stock: 60 units

## 🔐 Error Handling

The API includes comprehensive error handling:

- **400 Bad Request**: Invalid input or missing required fields
- **404 Not Found**: Item or endpoint not found
- **500 Internal Server Error**: Server-side errors

Example error response:
```json
{
  "status": "error",
  "message": "Item with ID 99999 not found"
}
```

## 🚀 Performance Considerations

- Mock database uses in-memory storage (suitable for testing/development)
- For production, consider using a database like PostgreSQL or MongoDB
- External API calls include timeout handling (10 seconds)
- CORS is enabled for all origins (restrict in production)

## 📚 Dependencies

- **Flask 3.0.0**: Web framework
- **Flask-CORS 4.0.0**: Cross-origin support
- **requests 2.31.0**: HTTP requests library
- **pytest 7.4.3**: Testing framework
- **pytest-cov 4.1.0**: Code coverage tool
- **python-dotenv 1.0.0**: Environment variable management
- **tabulate**: CLI table formatting (optional, for enhanced UI)

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Create a new branch for features/fixes
2. Write tests for new functionality
3. Ensure all tests pass before submitting
4. Include clear commit messages
5. Update documentation as needed

## 📄 License

This project is open source and available under the MIT License.

## ✅ Checklist

- [x] Flask REST API with CRUD operations
- [x] OpenFoodFacts API integration
- [x] CLI interface with menu-driven navigation
- [x] Mock database with sample data
- [x] Comprehensive unit tests (40+ tests)
- [x] Error handling and validation
- [x] Complete documentation
- [x] Code comments and docstrings
- [x] .gitignore file for version control

## 🆘 Troubleshooting

### API Connection Error in CLI

**Problem**: "Cannot connect to API. Make sure the server is running"

**Solution**: 
1. Ensure Flask app is running: `python app.py`
2. Check if port 5000 is available
3. Verify no firewall is blocking localhost:5000

### Import Errors

**Problem**: "ModuleNotFoundError: No module named 'flask'"

**Solution**: 
1. Ensure virtual environment is activated
2. Install requirements: `pip install -r requirements.txt`

### OpenFoodFacts API Errors

**Problem**: "Cannot fetch from OpenFoodFacts API"

**Solution**:
1. Check internet connection
2. Verify OpenFoodFacts API is accessible
3. Try searching with different product names/barcodes

## 📞 Support

For issues or questions, please check:
1. The troubleshooting section above
2. Test files for usage examples
3. API endpoint documentation in README

---

**Last Updated**: July 2024
**Version**: 1.0.0
