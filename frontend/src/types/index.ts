export interface User {
  id: number;
  username: string;
  email: string;
  created_at: string;
  updated_at: string;
}

export interface Expense {
  id?: number;
  user_id?: number;
  description: string;
  amount: number;
  category: string;
  date: string;
  notes?: string;
  is_recurring?: boolean;
  created_at?: string;
  updated_at?: string;
}

export interface AuthResponse {
  message: string;
  user: User;
  access_token: string;
  refresh_token: string;
}

export interface SpendingInsights {
  total_spending: number;
  category_breakdown: Record<string, number>;
  category_percentages: Record<string, number>;
  top_category: string;
  average_daily_spending: number;
  most_spending_day: string;
  monthly_trend: 'increasing' | 'decreasing' | 'stable';
  number_of_transactions: number;
  average_transaction: number;
  largest_transaction: number;
}

export interface MonthlyPrediction {
  total_predicted: number;
  by_category: Record<string, number>;
  confidence: 'low' | 'medium' | 'high';
  message: string;
}

export interface CategoryTrend {
  category: string;
  trend: 'increasing' | 'decreasing' | 'stable' | 'unknown';
  historical_average: number;
  recent_average: number;
  predictions: number[];
}

export interface Recommendation {
  type: 'warning' | 'info' | 'alert' | 'tip' | 'success';
  title: string;
  message: string;
  priority: 'low' | 'medium' | 'high';
  details?: any;
}

export interface MonthlySummary {
  month: number;
  year: number;
  total: number;
  count: number;
  by_category: Record<string, {
    total: number;
    count: number;
    expenses: Expense[];
  }>;
  average_per_day: number;
}
