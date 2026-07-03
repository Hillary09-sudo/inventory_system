# Inventory Management System

A Flask-based REST API for inventory management with CLI interface and OpenFoodFacts API integration.

## ✨ Features

- CRUD operations for inventory management
- OpenFoodFacts API integration for product search
- Interactive CLI interface
- 40+ unit tests
- Error handling and validation

## 🚀 Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Run API Server

```bash
python app.py
```
API runs at `http://localhost:5000`

### Run CLI

```bash
python cli.py
```

### Run Tests

```bash
pytest tests/ -v
```

## � API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/inventory` | Get all items |
| GET | `/inventory/<id>` | Get single item |
| POST | `/inventory` | Create new item |
| PATCH | `/inventory/<id>` | Update item |
| DELETE | `/inventory/<id>` | Delete item |
| GET | `/inventory/search/barcode/<barcode>` | Search by barcode |
| POST | `/inventory/search/name` | Search by name |



## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

Test suite includes 40+ tests covering:
- CRUD operations
- API error handling
- External API integration
- Data validation

## 📚 CLI Commands

The interactive CLI menu provides:
1. View all items
2. View item details
3. Add new item
4. Update item
5. Delete item
6. Search by barcode (OpenFoodFacts)
7. Search by name (OpenFoodFacts)
8. Exit

## 📦 Dependencies

- Flask 3.0.0
- requests 2.31.0
- pytest 7.4.3
- python-dotenv 1.0.0

See `requirements.txt` for full list.

## 🆘 Troubleshooting

**Cannot connect to API in CLI:**
- Ensure Flask app is running: `python app.py`
- Check if port 5000 is available

**ModuleNotFoundError:**
- Activate virtual environment
- Run: `pip install -r requirements.txt`

**OpenFoodFacts API errors:**
- Check internet connection
- Try different product names/barcodes

## 📄 License

MIT License
