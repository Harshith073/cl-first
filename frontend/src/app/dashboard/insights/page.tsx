'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/store/authStore';
import { insightsAPI } from '@/lib/api';
import { Recommendation } from '@/types';
import Navbar from '@/components/Navbar';
import CategoryPieChart from '@/components/CategoryPieChart';
import toast from 'react-hot-toast';

export default function InsightsPage() {
  const { isAuthenticated, isLoading, loadUser } = useAuthStore();
  const router = useRouter();
  const [overview, setOverview] = useState<any>(null);
  const [recommendations, setRecommendations] = useState<Recommendation[]>([]);
  const [monthlyData, setMonthlyData] = useState<any>(null);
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
      loadInsights();
    }
  }, [isAuthenticated]);

  const loadInsights = async () => {
    setLoading(true);
    try {
      const [overviewRes, recRes, monthlyRes] = await Promise.all([
        insightsAPI.getOverview(),
        insightsAPI.getRecommendations(),
        insightsAPI.getMonthlySummary(),
      ]);

      setOverview(overviewRes.data);
      setRecommendations(recRes.data.recommendations);
      setMonthlyData(monthlyRes.data);
    } catch (error: any) {
      toast.error('Failed to load insights');
    } finally {
      setLoading(false);
    }
  };

  const getRecommendationColor = (type: string) => {
    switch (type) {
      case 'warning':
        return 'bg-yellow-100 border-yellow-400 text-yellow-800';
      case 'alert':
        return 'bg-red-100 border-red-400 text-red-800';
      case 'info':
        return 'bg-blue-100 border-blue-400 text-blue-800';
      case 'success':
        return 'bg-green-100 border-green-400 text-green-800';
      default:
        return 'bg-gray-100 border-gray-400 text-gray-800';
    }
  };

  const getRecommendationIcon = (type: string) => {
    switch (type) {
      case 'warning':
        return '⚠️';
      case 'alert':
        return '🚨';
      case 'info':
        return 'ℹ️';
      case 'success':
        return '✅';
      case 'tip':
        return '💡';
      default:
        return '📌';
    }
  };

  if (isLoading || loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading insights...</p>
        </div>
      </div>
    );
  }

  if (!overview) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="container mx-auto px-4 py-8">
          <div className="card text-center">
            <p className="text-gray-600">No insights available. Add some expenses first!</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Insights & Recommendations</h1>

        {/* Recommendations */}
        <div className="mb-8">
          <h2 className="text-2xl font-bold mb-4">Recommendations</h2>
          <div className="space-y-4">
            {recommendations.map((rec, index) => (
              <div
                key={index}
                className={`p-4 border-l-4 rounded-r-lg ${getRecommendationColor(rec.type)}`}
              >
                <div className="flex items-start">
                  <span className="text-2xl mr-3">{getRecommendationIcon(rec.type)}</span>
                  <div className="flex-1">
                    <h3 className="font-bold text-lg mb-1">{rec.title}</h3>
                    <p className="mb-2">{rec.message}</p>
                    {rec.details && (
                      <div className="mt-2 text-sm">
                        <details>
                          <summary className="cursor-pointer font-medium">
                            View details
                          </summary>
                          <pre className="mt-2 overflow-auto">
                            {JSON.stringify(rec.details, null, 2)}
                          </pre>
                        </details>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Overview Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Total Spending</h3>
            <p className="text-3xl font-bold text-gray-900">
              ${overview.total_spending.toFixed(2)}
            </p>
          </div>

          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Average Transaction</h3>
            <p className="text-3xl font-bold text-gray-900">
              ${overview.average_transaction.toFixed(2)}
            </p>
          </div>

          <div className="card">
            <h3 className="text-sm font-medium text-gray-600 mb-2">Largest Transaction</h3>
            <p className="text-3xl font-bold text-gray-900">
              ${overview.largest_transaction.toFixed(2)}
            </p>
          </div>
        </div>

        {/* Category Breakdown */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          <div className="card">
            <h2 className="text-xl font-bold mb-4">Spending by Category</h2>
            <CategoryPieChart data={overview.category_breakdown} />
          </div>

          <div className="card">
            <h2 className="text-xl font-bold mb-4">Category Details</h2>
            <div className="space-y-3">
              {Object.entries(overview.category_breakdown).map(([category, amount]: any) => (
                <div key={category} className="flex justify-between items-center">
                  <span className="font-medium">{category}</span>
                  <div className="text-right">
                    <div className="font-bold">${amount.toFixed(2)}</div>
                    <div className="text-sm text-gray-600">
                      {overview.category_percentages[category].toFixed(1)}%
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Additional Insights */}
        <div className="card">
          <h2 className="text-xl font-bold mb-4">Additional Insights</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h3 className="font-medium text-gray-700 mb-2">Spending Trend</h3>
              <p className="text-2xl font-bold capitalize">{overview.monthly_trend}</p>
            </div>

            <div>
              <h3 className="font-medium text-gray-700 mb-2">Most Active Day</h3>
              <p className="text-2xl font-bold">{overview.most_spending_day}</p>
            </div>

            <div>
              <h3 className="font-medium text-gray-700 mb-2">Daily Average</h3>
              <p className="text-2xl font-bold">
                ${overview.average_daily_spending.toFixed(2)}
              </p>
            </div>

            <div>
              <h3 className="font-medium text-gray-700 mb-2">Total Transactions</h3>
              <p className="text-2xl font-bold">{overview.number_of_transactions}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
