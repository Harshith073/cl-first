'use client';

import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { useAuthStore } from '@/store/authStore';
import toast from 'react-hot-toast';

export default function Navbar() {
  const { user, logout } = useAuthStore();
  const router = useRouter();

  const handleLogout = () => {
    logout();
    toast.success('Logged out successfully');
    router.push('/');
  };

  return (
    <nav className="bg-white shadow-md">
      <div className="container mx-auto px-4 py-4">
        <div className="flex justify-between items-center">
          <Link href="/dashboard" className="text-2xl font-bold text-primary-900">
            Smart Budgeting
          </Link>

          <div className="flex items-center space-x-6">
            <Link href="/dashboard" className="text-gray-700 hover:text-primary-600">
              Dashboard
            </Link>
            <Link href="/dashboard/expenses" className="text-gray-700 hover:text-primary-600">
              Expenses
            </Link>
            <Link href="/dashboard/insights" className="text-gray-700 hover:text-primary-600">
              Insights
            </Link>
            <Link href="/dashboard/predictions" className="text-gray-700 hover:text-primary-600">
              Predictions
            </Link>

            <div className="flex items-center space-x-4">
              <span className="text-gray-600">Hi, {user?.username}</span>
              <button onClick={handleLogout} className="btn btn-secondary">
                Logout
              </button>
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
}
