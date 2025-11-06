# Smart Budgeting App - Frontend

Next.js 14 application with TypeScript, Tailwind CSS, and interactive data visualizations.

## Features

- Modern Next.js 14 with App Router
- TypeScript for type safety
- Tailwind CSS for styling
- Recharts for data visualization
- Zustand for state management
- JWT authentication
- Responsive design
- Real-time data updates

## Setup

1. Install dependencies:
```bash
npm install
# or
yarn install
```

2. Set up environment variables:
```bash
cp .env.local.example .env.local
# Edit .env.local with your API URL
```

3. Run development server:
```bash
npm run dev
# or
yarn dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── page.tsx            # Landing page
│   │   ├── login/              # Login page
│   │   ├── register/           # Register page
│   │   ├── dashboard/          # Dashboard pages
│   │   │   ├── page.tsx        # Main dashboard
│   │   │   ├── expenses/       # Expenses management
│   │   │   ├── insights/       # Insights page
│   │   │   └── predictions/    # Predictions page
│   │   ├── layout.tsx          # Root layout
│   │   └── globals.css         # Global styles
│   ├── components/             # React components
│   │   ├── Navbar.tsx          # Navigation bar
│   │   ├── CategoryPieChart.tsx
│   │   └── MonthlyBarChart.tsx
│   ├── lib/                    # Libraries
│   │   └── api.ts              # API client
│   ├── store/                  # State management
│   │   └── authStore.ts        # Auth store
│   └── types/                  # TypeScript types
│       └── index.ts            # Type definitions
├── public/                     # Static files
├── package.json
├── tsconfig.json
├── tailwind.config.js
└── next.config.js
```

## Pages

### Landing Page (`/`)
- Hero section
- Feature showcase
- Call-to-action buttons

### Authentication
- `/login` - User login
- `/register` - User registration

### Dashboard (`/dashboard`)
- Overview with key metrics
- Category breakdown chart
- Monthly comparison chart
- Recent expenses table
- Next month prediction

### Expenses (`/dashboard/expenses`)
- Complete expense list
- Add/Edit/Delete expenses
- CSV import/export
- Auto-categorization

### Insights (`/dashboard/insights`)
- Spending recommendations
- Category analysis
- Detailed breakdowns
- Trend indicators

### Predictions (`/dashboard/predictions`)
- Next month forecast
- Category trends
- Anomaly detection
- 6-month predictions

## Components

### Navbar
Navigation component with user info and logout.

```tsx
import Navbar from '@/components/Navbar';

<Navbar />
```

### CategoryPieChart
Pie chart for category distribution.

```tsx
import CategoryPieChart from '@/components/CategoryPieChart';

<CategoryPieChart data={{
  "Food & Dining": 500,
  "Transportation": 200,
  "Shopping": 300
}} />
```

### MonthlyBarChart
Bar chart for monthly comparisons.

```tsx
import MonthlyBarChart from '@/components/MonthlyBarChart';

<MonthlyBarChart data={[
  { month_name: "January", total: 1500, count: 45 },
  { month_name: "February", total: 1200, count: 38 }
]} />
```

## API Client

The API client (`src/lib/api.ts`) provides methods for all backend endpoints:

```typescript
import { expensesAPI, insightsAPI, mlAPI } from '@/lib/api';

// Get all expenses
const expenses = await expensesAPI.getAll();

// Create expense
const newExpense = await expensesAPI.create({
  description: "Grocery",
  amount: 100,
  date: "2024-01-15"
});

// Get insights
const insights = await insightsAPI.getOverview();

// Predict next month
const prediction = await mlAPI.predictNextMonth();
```

## State Management

Using Zustand for authentication state:

```typescript
import { useAuthStore } from '@/store/authStore';

function Component() {
  const { user, isAuthenticated, login, logout } = useAuthStore();

  // Login
  await login(username, password);

  // Logout
  logout();

  return <div>Welcome {user?.username}</div>;
}
```

## Styling

### Tailwind CSS Classes

Custom utility classes defined in `globals.css`:

```css
.btn              - Base button
.btn-primary      - Primary button
.btn-secondary    - Secondary button
.btn-danger       - Danger button
.input            - Input field
.card             - Card container
.label            - Form label
```

### Usage

```tsx
<button className="btn btn-primary">
  Click me
</button>

<input className="input" type="text" />

<div className="card">
  <h2 className="label">Title</h2>
  <p>Content</p>
</div>
```

## TypeScript Types

All types are defined in `src/types/index.ts`:

```typescript
import { Expense, User, SpendingInsights } from '@/types';

const expense: Expense = {
  description: "Coffee",
  amount: 5.50,
  category: "Food & Dining",
  date: "2024-01-15"
};
```

## Authentication Flow

1. User registers or logs in
2. JWT tokens stored in localStorage
3. Tokens added to API requests
4. Automatic token refresh on expiry
5. Redirect to login if refresh fails

## Data Visualization

### Recharts Integration

```tsx
import {
  PieChart, Pie, BarChart, Bar,
  LineChart, Line, XAxis, YAxis,
  CartesianGrid, Tooltip, Legend
} from 'recharts';

<PieChart width={400} height={300}>
  <Pie data={data} dataKey="value" />
</PieChart>
```

## CSV Import/Export

### Import
1. Click "Import CSV"
2. Select CSV file
3. Auto-categorization applied
4. Bulk import completed

### Export
1. Click "Export CSV"
2. CSV file downloaded
3. All expenses included

### CSV Format
```csv
date,description,amount,category,notes
2024-01-15,Grocery,125.50,Food & Dining,Weekly
```

## Development

### Running Development Server
```bash
npm run dev
```

### Building for Production
```bash
npm run build
npm start
```

### Linting
```bash
npm run lint
```

## Environment Variables

Create `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:5000/api
```

## Deployment

### Vercel (Recommended)

1. Push to GitHub
2. Import on Vercel
3. Set environment variables
4. Deploy

### Other Platforms

```bash
npm run build
npm start
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Responsive Design

- Mobile-first approach
- Breakpoints: sm, md, lg, xl, 2xl
- Touch-friendly interfaces
- Adaptive layouts

## Performance

- Code splitting with Next.js
- Lazy loading components
- Optimized images
- Efficient re-renders

## Accessibility

- Semantic HTML
- ARIA labels
- Keyboard navigation
- Screen reader support

## License

MIT License
