'use client';

import Link from 'next/link';
import { useEffect } from 'react';
import { useAuthStore } from '@/store/authStore';
import { useRouter } from 'next/navigation';

export default function Home() {
  const { isAuthenticated, isLoading, loadUser } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    loadUser();
  }, [loadUser]);

  useEffect(() => {
    if (!isLoading && isAuthenticated) {
      router.push('/dashboard');
    }
  }, [isAuthenticated, isLoading, router]);

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 to-white">
      {/* Header */}
      <header className="container mx-auto px-4 py-6">
        <div className="flex justify-between items-center">
          <h1 className="text-2xl font-bold text-primary-900">Smart Budgeting</h1>
          <div className="space-x-4">
            <Link href="/login" className="btn btn-secondary">
              Login
            </Link>
            <Link href="/register" className="btn btn-primary">
              Sign Up
            </Link>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <main className="container mx-auto px-4 py-16">
        <div className="text-center max-w-4xl mx-auto">
          <h2 className="text-5xl font-bold text-gray-900 mb-6">
            Take Control of Your Finances with AI
          </h2>
          <p className="text-xl text-gray-600 mb-8">
            Automatically categorize expenses, predict spending patterns, and get
            actionable insights powered by machine learning.
          </p>
          <Link href="/register" className="btn btn-primary text-lg px-8 py-3">
            Get Started Free
          </Link>
        </div>

        {/* Features */}
        <div className="grid md:grid-cols-3 gap-8 mt-20">
          <div className="card text-center">
            <div className="text-4xl mb-4">🤖</div>
            <h3 className="text-xl font-bold mb-2">Auto Categorization</h3>
            <p className="text-gray-600">
              ML-powered expense categorization saves you time and effort
            </p>
          </div>

          <div className="card text-center">
            <div className="text-4xl mb-4">📊</div>
            <h3 className="text-xl font-bold mb-2">Smart Predictions</h3>
            <p className="text-gray-600">
              Predict future spending and identify patterns in your expenses
            </p>
          </div>

          <div className="card text-center">
            <div className="text-4xl mb-4">💡</div>
            <h3 className="text-xl font-bold mb-2">Actionable Insights</h3>
            <p className="text-gray-600">
              Get personalized recommendations to optimize your budget
            </p>
          </div>

          <div className="card text-center">
            <div className="text-4xl mb-4">📈</div>
            <h3 className="text-xl font-bold mb-2">Visual Analytics</h3>
            <p className="text-gray-600">
              Beautiful charts and graphs to understand your spending
            </p>
          </div>

          <div className="card text-center">
            <div className="text-4xl mb-4">📤</div>
            <h3 className="text-xl font-bold mb-2">Import & Export</h3>
            <p className="text-gray-600">
              Easy CSV import/export for seamless data management
            </p>
          </div>

          <div className="card text-center">
            <div className="text-4xl mb-4">🔒</div>
            <h3 className="text-xl font-bold mb-2">Secure & Private</h3>
            <p className="text-gray-600">
              Your financial data is encrypted and protected
            </p>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="container mx-auto px-4 py-8 mt-20 text-center text-gray-600">
        <p>&copy; 2024 Smart Budgeting App. All rights reserved.</p>
      </footer>
    </div>
  );
}
