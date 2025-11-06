# Smart Budgeting App

A comprehensive budgeting application with AI-powered expense categorization, spending predictions, and actionable financial insights.

![Smart Budgeting App](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features

### 🤖 AI-Powered Categorization
- Automatic expense categorization using ML algorithms
- Keyword-based pattern recognition
- Confidence scoring for category suggestions

### 📊 Smart Predictions
- Next month spending predictions
- Category-specific trend analysis
- Anomaly detection for unusual expenses
- Time series forecasting

### 💡 Actionable Insights
- Comprehensive spending analysis
- Category breakdown with percentages
- Monthly comparison charts
- Personalized recommendations

### 📈 Data Visualization
- Interactive pie charts for category distribution
- Bar charts for monthly comparisons
- Line charts for trend forecasting
- Responsive Recharts integration

### 📤 Import & Export
- CSV import for bulk expense upload
- CSV export for data backup
- Auto-categorization during import
- Format validation and error handling

### 🔒 Secure Authentication
- JWT-based authentication
- Password hashing with bcrypt
- Token refresh mechanism
- Protected API routes

## Tech Stack

### Frontend
- **Framework**: Next.js 14 (React 18)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Charts**: Recharts
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Forms**: React Hook Form
- **Notifications**: React Hot Toast

### Backend
- **Framework**: Flask (Python)
- **Database**: SQLite (with SQLAlchemy ORM)
- **Authentication**: Flask-JWT-Extended
- **ML Libraries**: Pandas, NumPy, Scikit-learn
- **CORS**: Flask-CORS
- **Migrations**: Flask-Migrate

## Project Structure

```
smart-budgeting-app/
├── backend/
│   ├── app/
│   │   ├── models/          # Database models
│   │   ├── routes/          # API endpoints
│   │   ├── ml/              # ML models
│   │   └── utils/           # Utility functions
│   ├── config.py            # Configuration
│   ├── run.py               # Application entry point
│   └── requirements.txt     # Python dependencies
│
└── frontend/
    ├── src/
    │   ├── app/             # Next.js pages
    │   ├── components/      # React components
    │   ├── lib/             # API client
    │   ├── store/           # State management
    │   └── types/           # TypeScript types
    ├── package.json         # Node dependencies
    └── tailwind.config.js   # Tailwind configuration
```

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file (optional):
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run the Flask server:
```bash
python run.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
# or
yarn install
```

3. Create a `.env.local` file:
```bash
cp .env.local.example .env.local
# Edit .env.local with your API URL
```

4. Run the development server:
```bash
npm run dev
# or
yarn dev
```

The frontend will run on `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/refresh` - Refresh access token
- `GET /api/auth/me` - Get current user

### Expenses
- `GET /api/expenses` - Get all expenses
- `GET /api/expenses/:id` - Get expense by ID
- `POST /api/expenses` - Create expense
- `PUT /api/expenses/:id` - Update expense
- `DELETE /api/expenses/:id` - Delete expense
- `POST /api/expenses/import/csv` - Import from CSV
- `GET /api/expenses/export/csv` - Export to CSV
- `GET /api/expenses/categories` - Get all categories

### Insights
- `GET /api/insights/overview` - Get spending insights
- `GET /api/insights/monthly` - Get monthly summary
- `GET /api/insights/comparison` - Compare months
- `GET /api/insights/category/:category` - Category insights
- `GET /api/insights/recommendations` - Get recommendations

### ML Predictions
- `GET /api/ml/predict/next-month` - Predict next month
- `GET /api/ml/predict/category/:category` - Category trend
- `GET /api/ml/anomalies` - Detect anomalies
- `POST /api/ml/categorize` - Categorize expense
- `POST /api/ml/categorize/batch` - Batch categorization

## Features in Detail

### Expense Categorization

The app uses a sophisticated keyword-based ML model to automatically categorize expenses:

- **Food & Dining**: Restaurants, groceries, coffee shops
- **Transportation**: Uber, gas, parking, public transit
- **Shopping**: Amazon, retail stores, clothing
- **Entertainment**: Movies, streaming services, events
- **Utilities**: Electric, water, internet, phone
- **Healthcare**: Doctor, pharmacy, medical
- **Housing**: Rent, mortgage, maintenance
- **Education**: School, books, courses
- **Personal Care**: Salon, gym, spa
- **Travel**: Hotels, flights, vacation
- **Subscriptions**: Monthly services, memberships

### Spending Predictions

The prediction engine uses:
- **Exponential Moving Average** for trend analysis
- **Time Series Analysis** for pattern recognition
- **Statistical Methods** for confidence scoring
- **Anomaly Detection** using z-score analysis

### Data Import/Export

CSV format for import:
```csv
date,description,amount,category,notes
2024-01-15,Grocery Shopping,125.50,Food & Dining,Weekly groceries
2024-01-16,Gas Station,45.00,Transportation,
```

## Screenshots

### Dashboard
Comprehensive overview with charts and statistics

### Expenses
Full CRUD operations with CSV import/export

### Insights
Detailed analysis and personalized recommendations

### Predictions
ML-powered forecasts and anomaly detection

## Development

### Running Tests
```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Building for Production

```bash
# Frontend
cd frontend
npm run build
npm start

# Backend
cd backend
# Set FLASK_ENV=production in .env
python run.py
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Acknowledgments

- Recharts for beautiful data visualization
- Flask ecosystem for robust backend
- Next.js for amazing developer experience
- Tailwind CSS for rapid UI development

## Support

For issues and questions, please open an issue on GitHub.

---

Built with ❤️ using React, Next.js, Flask, and Machine Learning
