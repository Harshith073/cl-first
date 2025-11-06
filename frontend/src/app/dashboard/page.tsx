'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/store/authStore';
import { insightsAPI, mlAPI, expensesAPI } from '@/lib/api';
import { SpendingInsights, MonthlyPrediction, Expense } from '@/types';
import Navbar from '@/components/Navbar';
import CategoryPieChart from '@/components/CategoryPieChart';
import MonthlyBarChart from '@/components/MonthlyBarChart';
import toast from 'react-hot-toast';

export default function Dashboard() {
  const { isAuthenticated, isLoading, loadUser } = useAuthStore();
  const router = useRouter();
  const [insights, setInsights] = useState<SpendingInsights | null>(null);
  const [prediction, setPrediction] = useState<MonthlyPrediction | null>(null);
  const [comparison, setComparison] = useState<any>(null);
  const [recentExpenses, setRecentExpenses] = useState<Expense[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadUser();
  }, [loadUser]);

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/login');
    }
  }, [isAuthenticated, isLoading, router]);

  useEffect(() => {
    if (isAuthenticated) {
      loadDashboardData();
    }
  }, [isAuthenticated]);

  const loadDashboardData = async () => {
    setLoading(true);
    try {
      const [insightsRes, predictionRes, comparisonRes, expensesRes] = await Promise.all([
        insightsAPI.getOverview().catch(() => null),
        mlAPI.predictNextMonth().catch(() => null),
        insightsAPI.getComparison(6).catch(() => null),
        expensesAPI.getAll({ limit: 10 }).catch(() => null),
      ]);

      if (insightsRes) setInsights(insightsRes.data);
      if (predictionRes) setPrediction(predictionRes.data);
      if (comparisonRes) setComparison(comparisonRes.data);
      if (expensesRes) setRecentExpenses(expensesRes.data.expenses);
    } catch (error: any) {
      toast.error('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  if (isLoading || loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading dashboard...</p>
        </div>
      </div>
    );
  }

  if (!insights) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="container mx-auto px-4 py-8">
          <div className="card text-center">
            <div className="text-6xl mb-4">📊</div>
            <h2 className="text-2xl font-bold mb-4">No Data Yet</h2>
            <p className="text-gray-600 mb-6">
              Start by adding your first expense to see insights!
            </p>
            <button
              onClick={() => router.push('/dashboard/expenses')}
              className="btn btn-primary"
            >
              Add Expense
            </button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Total Spending</h3>
            <p className="text-3xl font-bold text-gray-900">
              ${insights.total_spending.toFixed(2)}
            </p>
          </div>

          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Transactions</h3>
            <p className="text-3xl font-bold text-gray-900">
              {insights.number_of_transactions}
            </p>
          </div>

          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Top Category</h3>
            <p className="text-2xl font-bold text-gray-900">{insights.top_category}</p>
            <p className="text-sm text-gray-600">
              {insights.category_percentages[insights.top_category].toFixed(1)}% of total
            </p>
          </div>

          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Avg per Day</h3>
            <p className="text-3xl font-bold text-gray-900">
              ${insights.average_daily_spending.toFixed(2)}
            </p>
          </div>
        </div>

        {/* Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          <div className="card">
            <h2 className="text-xl font-bold mb-4">Spending by Category</h2>
            <CategoryPieChart data={insights.category_breakdown} />
          </div>

          {comparison && (
            <div className="card">
              <h2 className="text-xl font-bold mb-4">Monthly Comparison</h2>
              <MonthlyBarChart data={comparison.comparison.reverse()} />
            </div>
          )}
        </div>

        {/* Prediction */}
        {prediction && (
          <div className="card mb-8">
            <h2 className="text-xl font-bold mb-4">Next Month Prediction</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <h3 className="text-sm font-medium text-gray-600 mb-2">
                  Predicted Total
                </h3>
                <p className="text-3xl font-bold text-primary-600">
                  ${prediction.total_predicted.toFixed(2)}
                </p>
              </div>
              <div>
                <h3 className="text-sm font-medium text-gray-600 mb-2">Confidence</h3>
                <p className="text-2xl font-bold capitalize text-gray-900">
                  {prediction.confidence}
                </p>
              </div>
              <div>
                <h3 className="text-sm font-medium text-gray-600 mb-2">Based on</h3>
                <p className="text-sm text-gray-700">{prediction.message}</p>
              </div>
            </div>
          </div>
        )}

        {/* Recent Expenses */}
        <div className="card">
          <div className="flex justify-between items-center mb-4">
            <h2 className="text-xl font-bold">Recent Expenses</h2>
            <button
              onClick={() => router.push('/dashboard/expenses')}
              className="btn btn-secondary"
            >
              View All
            </button>
          </div>

          {recentExpenses.length > 0 ? (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-4 py-2 text-left text-sm font-medium text-gray-600">
                      Date
                    </th>
                    <th className="px-4 py-2 text-left text-sm font-medium text-gray-600">
                      Description
                    </th>
                    <th className="px-4 py-2 text-left text-sm font-medium text-gray-600">
                      Category
                    </th>
                    <th className="px-4 py-2 text-right text-sm font-medium text-gray-600">
                      Amount
                    </th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {recentExpenses.map((expense) => (
                    <tr key={expense.id}>
                      <td className="px-4 py-3 text-sm text-gray-900">
                        {new Date(expense.date).toLocaleDateString()}
                      </td>
                      <td className="px-4 py-3 text-sm text-gray-900">
                        {expense.description}
                      </td>
                      <td className="px-4 py-3 text-sm">
                        <span className="px-2 py-1 bg-primary-100 text-primary-800 rounded-full text-xs">
                          {expense.category}
                        </span>
                      </td>
                      <td className="px-4 py-3 text-sm text-right font-medium text-gray-900">
                        ${expense.amount.toFixed(2)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <p className="text-center text-gray-600 py-8">No expenses yet</p>
          )}
        </div>
      </div>
    </div>
  );
}
