# Smart Budgeting App - Backend

Flask-based REST API with ML-powered expense categorization and spending predictions.

## Features

- RESTful API with Flask
- SQLAlchemy ORM with SQLite
- JWT authentication
- ML-based expense categorization
- Spending prediction algorithms
- CSV import/export
- Comprehensive insights engine

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the server:
```bash
python run.py
```

Server will start on `http://localhost:5000`

## Project Structure

```
backend/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models/              # Database models
│   │   ├── user.py          # User model
│   │   └── expense.py       # Expense model
│   ├── routes/              # API endpoints
│   │   ├── auth.py          # Authentication routes
│   │   ├── expenses.py      # Expense CRUD routes
│   │   ├── insights.py      # Insights routes
│   │   └── ml_predictions.py # ML prediction routes
│   ├── ml/                  # Machine Learning
│   │   ├── categorizer.py   # Expense categorizer
│   │   └── predictor.py     # Spending predictor
│   └── utils/               # Utilities
│       └── csv_handler.py   # CSV import/export
├── config.py                # Configuration
├── run.py                   # Application entry point
└── requirements.txt         # Dependencies
```

## API Documentation

### Authentication

#### Register
```http
POST /api/auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "john_doe",
  "password": "password123"
}
```

### Expenses

#### Get All Expenses
```http
GET /api/expenses
Authorization: Bearer <token>

Query Parameters:
- category: Filter by category
- start_date: Filter from date (YYYY-MM-DD)
- end_date: Filter to date (YYYY-MM-DD)
- limit: Limit results
```

#### Create Expense
```http
POST /api/expenses
Authorization: Bearer <token>
Content-Type: application/json

{
  "description": "Grocery shopping",
  "amount": 125.50,
  "category": "Food & Dining",  // Optional, will auto-categorize
  "date": "2024-01-15",
  "notes": "Weekly groceries",
  "is_recurring": false
}
```

#### Import CSV
```http
POST /api/expenses/import/csv
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: <csv-file>
```

#### Export CSV
```http
GET /api/expenses/export/csv
Authorization: Bearer <token>
```

### Insights

#### Get Overview
```http
GET /api/insights/overview
Authorization: Bearer <token>
```

#### Get Monthly Summary
```http
GET /api/insights/monthly?month=1&year=2024
Authorization: Bearer <token>
```

#### Get Recommendations
```http
GET /api/insights/recommendations
Authorization: Bearer <token>
```

### ML Predictions

#### Predict Next Month
```http
GET /api/ml/predict/next-month
Authorization: Bearer <token>
```

#### Categorize Expense
```http
POST /api/ml/categorize
Authorization: Bearer <token>
Content-Type: application/json

{
  "description": "Starbucks coffee",
  "amount": 5.50
}
```

#### Detect Anomalies
```http
GET /api/ml/anomalies?threshold=2.0
Authorization: Bearer <token>
```

## ML Models

### Expense Categorizer

Uses keyword matching with confidence scoring:

```python
from app.ml.categorizer import ExpenseCategorizer

categorizer = ExpenseCategorizer()
category = categorizer.categorize("Starbucks Coffee", 5.50)
# Returns: "Food & Dining"

confidence = categorizer.get_category_confidence("Starbucks Coffee")
# Returns: {"Food & Dining": 1.0, "Entertainment": 0.2, ...}
```

### Spending Predictor

Uses time series analysis and statistical methods:

```python
from app.ml.predictor import SpendingPredictor

predictor = SpendingPredictor()

# Predict next month
prediction = predictor.predict_next_month(expenses)
# Returns: {
#   "total_predicted": 1250.00,
#   "by_category": {...},
#   "confidence": "medium"
# }

# Detect anomalies
anomalies = predictor.identify_anomalies(expenses, threshold=2.0)
# Returns list of unusual expenses
```

## Database Models

### User
- `id`: Integer, Primary Key
- `username`: String, Unique
- `email`: String, Unique
- `password_hash`: String
- `created_at`: DateTime
- `updated_at`: DateTime

### Expense
- `id`: Integer, Primary Key
- `user_id`: Foreign Key to User
- `description`: String
- `amount`: Float
- `category`: String
- `date`: Date
- `notes`: Text
- `is_recurring`: Boolean
- `created_at`: DateTime
- `updated_at`: DateTime

## Configuration

Environment variables in `.env`:

```
FLASK_ENV=development
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///budgeting_app.db
PORT=5000
```

## Development

### Adding a New Route

1. Create route in `app/routes/`
2. Register blueprint in `app/__init__.py`
3. Add to API documentation

### Adding a New Model

1. Create model in `app/models/`
2. Import in `app/models/__init__.py`
3. Run migrations

### Running Migrations

```bash
flask db init
flask db migrate -m "Description"
flask db upgrade
```

## Testing

```bash
pytest
```

## Deployment

For production:
1. Set `FLASK_ENV=production`
2. Use a production database (PostgreSQL)
3. Set secure SECRET_KEY and JWT_SECRET_KEY
4. Use a production WSGI server (gunicorn)

```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

## License

MIT License
