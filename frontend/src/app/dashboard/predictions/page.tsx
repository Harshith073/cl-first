'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/store/authStore';
import { mlAPI, expensesAPI } from '@/lib/api';
import Navbar from '@/components/Navbar';
import toast from 'react-hot-toast';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';

export default function PredictionsPage() {
  const { isAuthenticated, isLoading, loadUser } = useAuthStore();
  const router = useRouter();
  const [prediction, setPrediction] = useState<any>(null);
  const [anomalies, setAnomalies] = useState<any[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<string>('');
  const [categoryTrend, setCategoryTrend] = useState<any>(null);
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
      loadPredictions();
    }
  }, [isAuthenticated]);

  useEffect(() => {
    if (selectedCategory) {
      loadCategoryTrend();
    }
  }, [selectedCategory]);

  const loadPredictions = async () => {
    setLoading(true);
    try {
      const [predRes, anomalyRes, catRes] = await Promise.all([
        mlAPI.predictNextMonth(),
        mlAPI.detectAnomalies(),
        expensesAPI.getCategories(),
      ]);

      setPrediction(predRes.data);
      setAnomalies(anomalyRes.data.anomalies);
      setCategories(catRes.data.categories);

      if (catRes.data.categories.length > 0) {
        setSelectedCategory(catRes.data.categories[0]);
      }
    } catch (error: any) {
      toast.error('Failed to load predictions');
    } finally {
      setLoading(false);
    }
  };

  const loadCategoryTrend = async () => {
    try {
      const response = await mlAPI.predictCategoryTrend(selectedCategory, 6);
      setCategoryTrend(response.data);
    } catch (error: any) {
      console.error('Failed to load category trend');
    }
  };

  if (isLoading || loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading predictions...</p>
        </div>
      </div>
    );
  }

  if (!prediction) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="container mx-auto px-4 py-8">
          <div className="card text-center">
            <p className="text-gray-600">
              Not enough data for predictions. Add more expenses first!
            </p>
          </div>
        </div>
      </div>
    );
  }

  // Prepare chart data for category trends
  const trendChartData = categoryTrend
    ? categoryTrend.predictions.map((pred: number, index: number) => ({
        month: `Month +${index + 1}`,
        predicted: pred,
        historical: categoryTrend.historical_average,
        recent: categoryTrend.recent_average,
      }))
    : [];

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />

      <div className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">
          ML Predictions & Forecasts
        </h1>

        {/* Next Month Prediction */}
        <div className="card mb-8">
          <h2 className="text-2xl font-bold mb-4">Next Month Prediction</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
            <div className="bg-primary-50 p-6 rounded-lg">
              <h3 className="text-sm font-medium text-gray-600 mb-2">
                Predicted Total Spending
              </h3>
              <p className="text-4xl font-bold text-primary-600">
                ${prediction.total_predicted.toFixed(2)}
              </p>
            </div>

            <div className="bg-gray-50 p-6 rounded-lg">
              <h3 className="text-sm font-medium text-gray-600 mb-2">Confidence Level</h3>
              <p className="text-3xl font-bold capitalize text-gray-900">
                {prediction.confidence}
              </p>
              <p className="text-sm text-gray-600 mt-2">{prediction.message}</p>
            </div>

            <div className="bg-gray-50 p-6 rounded-lg">
              <h3 className="text-sm font-medium text-gray-600 mb-2">Top Category</h3>
              <p className="text-2xl font-bold text-gray-900">
                {Object.keys(prediction.by_category).reduce((a, b) =>
                  prediction.by_category[a] > prediction.by_category[b] ? a : b
                )}
              </p>
            </div>
          </div>

          <div>
            <h3 className="font-bold mb-3">Predicted by Category</h3>
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
              {Object.entries(prediction.by_category).map(([category, amount]: any) => (
                <div key={category} className="bg-gray-50 p-4 rounded-lg">
                  <p className="text-sm text-gray-600 mb-1">{category}</p>
                  <p className="text-xl font-bold">${amount.toFixed(2)}</p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Category Trend Analysis */}
        <div className="card mb-8">
          <h2 className="text-2xl font-bold mb-4">Category Trend Analysis</h2>

          <div className="mb-4">
            <label className="label">Select Category</label>
            <select
              className="input"
              value={selectedCategory}
              onChange={(e) => setSelectedCategory(e.target.value)}
            >
              {categories.map((cat) => (
                <option key={cat} value={cat}>
                  {cat}
                </option>
              ))}
            </select>
          </div>

          {categoryTrend && (
            <>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                <div className="bg-gray-50 p-4 rounded-lg">
                  <h3 className="text-sm font-medium text-gray-600 mb-1">Trend</h3>
                  <p className="text-2xl font-bold capitalize">{categoryTrend.trend}</p>
                </div>

                <div className="bg-gray-50 p-4 rounded-lg">
                  <h3 className="text-sm font-medium text-gray-600 mb-1">
                    Historical Average
                  </h3>
                  <p className="text-2xl font-bold">
                    ${categoryTrend.historical_average.toFixed(2)}
                  </p>
                </div>

                <div className="bg-gray-50 p-4 rounded-lg">
                  <h3 className="text-sm font-medium text-gray-600 mb-1">
                    Recent Average
                  </h3>
                  <p className="text-2xl font-bold">
                    ${categoryTrend.recent_average.toFixed(2)}
                  </p>
                </div>
              </div>

              <div>
                <h3 className="font-bold mb-3">6-Month Forecast</h3>
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={trendChartData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis />
                    <Tooltip formatter={(value) => `$${value}`} />
                    <Legend />
                    <Line
                      type="monotone"
                      dataKey="predicted"
                      stroke="#0ea5e9"
                      name="Predicted"
                      strokeWidth={2}
                    />
                    <Line
                      type="monotone"
                      dataKey="historical"
                      stroke="#6b7280"
                      name="Historical Avg"
                      strokeDasharray="5 5"
                    />
                    <Line
                      type="monotone"
                      dataKey="recent"
                      stroke="#10b981"
                      name="Recent Avg"
                      strokeDasharray="3 3"
                    />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </>
          )}
        </div>

        {/* Anomalies */}
        <div className="card">
          <h2 className="text-2xl font-bold mb-4">
            Unusual Expenses Detected ({anomalies.length})
          </h2>

          {anomalies.length > 0 ? (
            <div className="space-y-3">
              {anomalies.map((anomaly, index) => (
                <div key={index} className="bg-red-50 border border-red-200 p-4 rounded-lg">
                  <div className="flex justify-between items-start">
                    <div>
                      <p className="font-bold text-lg">{anomaly.description}</p>
                      <p className="text-sm text-gray-600">
                        Category: {anomaly.category} | Date:{' '}
                        {new Date(anomaly.date).toLocaleDateString()}
                      </p>
                      <p className="text-sm text-gray-600 mt-1">
                        Expected range: ${anomaly.expected_range[0].toFixed(2)} - $
                        {anomaly.expected_range[1].toFixed(2)}
                      </p>
                    </div>
                    <div className="text-right">
                      <p className="text-2xl font-bold text-red-600">
                        ${anomaly.amount.toFixed(2)}
                      </p>
                      <p className="text-sm text-gray-600">
                        {anomaly.z_score}σ from average
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-center text-gray-600 py-8">
              No unusual expenses detected. Your spending is consistent!
            </p>
          )}
        </div>
      </div>
    </div>
  );
}
