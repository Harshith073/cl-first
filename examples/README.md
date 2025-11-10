# Examples

This directory contains example files and usage guides for the Smart Budgeting App.

## Sample Data

### sample_expenses.csv

A sample CSV file containing example expense data that can be imported into the application.

**Usage:**
1. Login to your account
2. Navigate to the Expenses page
3. Click "Import CSV"
4. Select the `sample_expenses.csv` file
5. The expenses will be automatically categorized and imported

**Format:**
```csv
date,description,amount,category,notes
YYYY-MM-DD,Description,123.45,Category Name,Optional notes
```

## API Examples

### Authentication

#### Register a New User
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "securepassword123"
  }'
```

#### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "securepassword123"
  }'
```

Save the `access_token` from the response for subsequent requests.

### Expenses

#### Create an Expense
```bash
curl -X POST http://localhost:5000/api/expenses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "description": "Grocery Shopping",
    "amount": 125.50,
    "category": "Food & Dining",
    "date": "2024-01-15",
    "notes": "Weekly groceries"
  }'
```

#### Get All Expenses
```bash
curl -X GET http://localhost:5000/api/expenses \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Get Expense by ID
```bash
curl -X GET http://localhost:5000/api/expenses/1 \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Update an Expense
```bash
curl -X PUT http://localhost:5000/api/expenses/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "description": "Updated Description",
    "amount": 150.00
  }'
```

#### Delete an Expense
```bash
curl -X DELETE http://localhost:5000/api/expenses/1 \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Insights

#### Get Spending Overview
```bash
curl -X GET http://localhost:5000/api/insights/overview \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Get Monthly Summary
```bash
curl -X GET http://localhost:5000/api/insights/monthly?year=2024&month=1 \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Get Recommendations
```bash
curl -X GET http://localhost:5000/api/insights/recommendations \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### ML Predictions

#### Categorize an Expense
```bash
curl -X POST http://localhost:5000/api/ml/categorize \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "description": "Starbucks coffee"
  }'
```

#### Predict Next Month Spending
```bash
curl -X GET http://localhost:5000/api/ml/predict/next-month \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Detect Anomalies
```bash
curl -X GET http://localhost:5000/api/ml/anomalies \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Docker Examples

### Build and Run with Docker Compose
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Rebuild images
docker-compose build --no-cache

# Run with specific profile (e.g., nginx)
docker-compose --profile with-nginx up -d
```

### Individual Container Commands
```bash
# Build backend image
docker build -t budgeting-backend ./backend

# Run backend container
docker run -p 5000:5000 \
  -e FLASK_ENV=production \
  -e SECRET_KEY=your-secret-key \
  budgeting-backend

# Build frontend image
docker build -t budgeting-frontend ./frontend

# Run frontend container
docker run -p 3000:3000 \
  -e NEXT_PUBLIC_API_URL=http://backend:5000 \
  budgeting-frontend
```

## Testing Examples

### Run All Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# E2E tests
npm run test:e2e
```

### Run Specific Tests
```bash
# Backend - specific test file
pytest tests/unit/test_models.py

# Backend - specific test function
pytest tests/unit/test_models.py::TestUserModel::test_create_user

# Frontend - specific test file
npm test -- src/__tests__/example.test.tsx

# E2E - specific browser
npm run test:e2e -- --project=chromium
```

## Development Workflow Examples

### Pre-commit Hooks
```bash
# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files

# Skip hooks (not recommended)
git commit --no-verify -m "message"
```

### Code Quality
```bash
# Backend formatting
cd backend
black .
isort .
flake8 .
mypy app/

# Frontend formatting
cd frontend
npm run format
npm run lint:fix
npm run type-check
```

## Production Deployment Example

### Using Docker Swarm
```bash
# Initialize swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml budgeting

# Check services
docker service ls

# Scale service
docker service scale budgeting_backend=3

# Remove stack
docker stack rm budgeting
```

### Using Kubernetes
```yaml
# Coming soon - Kubernetes deployment examples
```

## Environment Configuration Examples

See `.env.example` files for complete configuration options.

### Development
```bash
FLASK_ENV=development
DEBUG=True
DATABASE_URL=sqlite:///budgeting_app.db
```

### Production
```bash
FLASK_ENV=production
DEBUG=False
DATABASE_URL=postgresql://user:pass@host:5432/dbname
SECRET_KEY=generated-secret-key
JWT_SECRET_KEY=generated-jwt-secret
SENTRY_DSN=your-sentry-dsn
```

---

For more examples and documentation, see the [main README](../README.md).
