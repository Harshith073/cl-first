import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:5000/api';

export const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem('refresh_token');
        if (!refreshToken) {
          throw new Error('No refresh token');
        }

        const response = await axios.post(`${API_URL}/auth/refresh`, {}, {
          headers: {
            Authorization: `Bearer ${refreshToken}`,
          },
        });

        const { access_token } = response.data;
        localStorage.setItem('access_token', access_token);

        originalRequest.headers.Authorization = `Bearer ${access_token}`;
        return api(originalRequest);
      } catch (err) {
        // Refresh failed, logout user
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('user');
        window.location.href = '/login';
        return Promise.reject(err);
      }
    }

    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (username: string, email: string, password: string) =>
    api.post('/auth/register', { username, email, password }),

  login: (username: string, password: string) =>
    api.post('/auth/login', { username, password }),

  getCurrentUser: () => api.get('/auth/me'),
};

// Expenses API
export const expensesAPI = {
  getAll: (params?: any) => api.get('/expenses', { params }),

  getById: (id: number) => api.get(`/expenses/${id}`),

  create: (expense: any) => api.post('/expenses', expense),

  update: (id: number, expense: any) => api.put(`/expenses/${id}`, expense),

  delete: (id: number) => api.delete(`/expenses/${id}`),

  importCSV: (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/expenses/import/csv', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  exportCSV: () =>
    api.get('/expenses/export/csv', { responseType: 'blob' }),

  getCategories: () => api.get('/expenses/categories'),
};

// Insights API
export const insightsAPI = {
  getOverview: () => api.get('/insights/overview'),

  getMonthlySummary: (month?: number, year?: number) =>
    api.get('/insights/monthly', { params: { month, year } }),

  getComparison: (months?: number) =>
    api.get('/insights/comparison', { params: { months } }),

  getCategoryInsights: (category: string) =>
    api.get(`/insights/category/${category}`),

  getRecommendations: () => api.get('/insights/recommendations'),
};

// ML Predictions API
export const mlAPI = {
  predictNextMonth: () => api.get('/ml/predict/next-month'),

  predictCategoryTrend: (category: string, months?: number) =>
    api.get(`/ml/predict/category/${category}`, { params: { months } }),

  detectAnomalies: (threshold?: number) =>
    api.get('/ml/anomalies', { params: { threshold } }),

  categorizeExpense: (description: string, amount?: number) =>
    api.post('/ml/categorize', { description, amount }),

  categorizeBatch: (expenses: any[]) =>
    api.post('/ml/categorize/batch', { expenses }),
};
