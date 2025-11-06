import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict
from collections import defaultdict

class SpendingPredictor:
    """
    ML-based spending predictor using time series analysis and statistical methods.
    Predicts future spending patterns based on historical data.
    """

    def __init__(self):
        self.min_data_points = 3  # Minimum expenses needed for prediction

    def predict_next_month(self, expenses: List[Dict]) -> Dict:
        """
        Predict spending for the next month based on historical data.

        Args:
            expenses: List of expense dictionaries with 'date', 'amount', 'category'

        Returns:
            Dictionary with predictions by category and total
        """
        if not expenses or len(expenses) < self.min_data_points:
            return {
                'total_predicted': 0,
                'by_category': {},
                'confidence': 'low',
                'message': 'Not enough data for accurate predictions'
            }

        # Convert to DataFrame for easier processing
        df = pd.DataFrame(expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')

        # Group by month and category
        monthly_category = df.groupby(['month', 'category'])['amount'].sum().reset_index()
        monthly_total = df.groupby('month')['amount'].sum().reset_index()

        # Predict by category using moving average
        predictions_by_category = {}
        for category in df['category'].unique():
            category_data = monthly_category[monthly_category['category'] == category]['amount']

            if len(category_data) >= self.min_data_points:
                # Use exponential moving average for better recent trend capture
                prediction = self._exponential_moving_average(category_data.values)
            elif len(category_data) > 0:
                # Use simple average if not enough data points
                prediction = category_data.mean()
            else:
                prediction = 0

            predictions_by_category[category] = round(prediction, 2)

        # Overall prediction
        total_predicted = sum(predictions_by_category.values())

        # Determine confidence based on data consistency
        confidence = self._calculate_confidence(monthly_total['amount'].values)

        return {
            'total_predicted': round(total_predicted, 2),
            'by_category': predictions_by_category,
            'confidence': confidence,
            'message': f'Prediction based on {len(monthly_total)} months of data'
        }

    def predict_category_trend(self, expenses: List[Dict], category: str, months: int = 3) -> Dict:
        """
        Predict spending trend for a specific category.

        Args:
            expenses: List of expense dictionaries
            category: Category to analyze
            months: Number of months to predict ahead

        Returns:
            Dictionary with trend analysis and predictions
        """
        category_expenses = [e for e in expenses if e.get('category') == category]

        if len(category_expenses) < self.min_data_points:
            return {
                'category': category,
                'trend': 'unknown',
                'predictions': [],
                'message': 'Not enough data for this category'
            }

        df = pd.DataFrame(category_expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')

        monthly = df.groupby('month')['amount'].sum().reset_index()
        amounts = monthly['amount'].values

        # Calculate trend
        if len(amounts) >= 2:
            trend_slope = np.polyfit(range(len(amounts)), amounts, 1)[0]
            if trend_slope > 5:
                trend = 'increasing'
            elif trend_slope < -5:
                trend = 'decreasing'
            else:
                trend = 'stable'
        else:
            trend = 'unknown'

        # Predict future months
        predictions = []
        last_value = amounts[-1]

        for i in range(1, months + 1):
            # Use exponential smoothing for prediction
            predicted = self._exponential_moving_average(amounts, alpha=0.3)
            predictions.append(round(predicted, 2))

        return {
            'category': category,
            'trend': trend,
            'historical_average': round(np.mean(amounts), 2),
            'recent_average': round(np.mean(amounts[-3:]), 2) if len(amounts) >= 3 else round(np.mean(amounts), 2),
            'predictions': predictions
        }

    def identify_anomalies(self, expenses: List[Dict], threshold: float = 2.0) -> List[Dict]:
        """
        Identify unusual spending patterns (anomalies).

        Args:
            expenses: List of expense dictionaries
            threshold: Standard deviation multiplier for anomaly detection

        Returns:
            List of anomalous expenses
        """
        if len(expenses) < 10:
            return []

        df = pd.DataFrame(expenses)
        df['date'] = pd.to_datetime(df['date'])

        anomalies = []

        # Check anomalies by category
        for category in df['category'].unique():
            category_df = df[df['category'] == category]
            amounts = category_df['amount'].values

            if len(amounts) < 5:
                continue

            mean_amount = np.mean(amounts)
            std_amount = np.std(amounts)

            if std_amount == 0:
                continue

            # Find expenses that are more than threshold * std away from mean
            for _, row in category_df.iterrows():
                z_score = abs((row['amount'] - mean_amount) / std_amount)
                if z_score > threshold:
                    anomaly = row.to_dict()
                    anomaly['z_score'] = round(z_score, 2)
                    anomaly['expected_range'] = [
                        round(mean_amount - threshold * std_amount, 2),
                        round(mean_amount + threshold * std_amount, 2)
                    ]
                    anomalies.append(anomaly)

        return sorted(anomalies, key=lambda x: x['z_score'], reverse=True)

    def get_spending_insights(self, expenses: List[Dict]) -> Dict:
        """
        Generate comprehensive insights about spending patterns.

        Args:
            expenses: List of expense dictionaries

        Returns:
            Dictionary with various insights
        """
        if not expenses:
            return {'message': 'No expenses to analyze'}

        df = pd.DataFrame(expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')
        df['day_of_week'] = df['date'].dt.day_name()

        # Category breakdown
        category_totals = df.groupby('category')['amount'].sum().to_dict()
        total_spending = sum(category_totals.values())

        category_percentages = {
            cat: round((amt / total_spending) * 100, 2)
            for cat, amt in category_totals.items()
        }

        # Top category
        top_category = max(category_totals, key=category_totals.get)

        # Average daily spending
        date_range = (df['date'].max() - df['date'].min()).days or 1
        avg_daily = total_spending / date_range

        # Most common day for spending
        spending_by_day = df.groupby('day_of_week')['amount'].sum().to_dict()
        most_spending_day = max(spending_by_day, key=spending_by_day.get)

        # Monthly trend
        monthly_totals = df.groupby('month')['amount'].sum().values
        if len(monthly_totals) >= 2:
            recent_trend = 'increasing' if monthly_totals[-1] > monthly_totals[-2] else 'decreasing'
        else:
            recent_trend = 'stable'

        return {
            'total_spending': round(total_spending, 2),
            'category_breakdown': {
                cat: round(amt, 2) for cat, amt in category_totals.items()
            },
            'category_percentages': category_percentages,
            'top_category': top_category,
            'average_daily_spending': round(avg_daily, 2),
            'most_spending_day': most_spending_day,
            'monthly_trend': recent_trend,
            'number_of_transactions': len(expenses),
            'average_transaction': round(df['amount'].mean(), 2),
            'largest_transaction': round(df['amount'].max(), 2)
        }

    def _exponential_moving_average(self, data: np.ndarray, alpha: float = 0.3) -> float:
        """Calculate exponential moving average"""
        if len(data) == 0:
            return 0

        ema = data[0]
        for value in data[1:]:
            ema = alpha * value + (1 - alpha) * ema

        return ema

    def _calculate_confidence(self, monthly_totals: np.ndarray) -> str:
        """Calculate confidence level based on data variance"""
        if len(monthly_totals) < 3:
            return 'low'

        cv = np.std(monthly_totals) / np.mean(monthly_totals) if np.mean(monthly_totals) > 0 else 1

        if cv < 0.2:
            return 'high'
        elif cv < 0.5:
            return 'medium'
        else:
            return 'low'
