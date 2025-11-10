"""Integration tests for expense endpoints"""
import pytest
from datetime import date


class TestExpenseEndpoints:
    """Tests for expense API endpoints"""

    def test_create_expense(self, client, auth_headers):
        """Test creating a new expense"""
        response = client.post('/api/expenses',
            headers=auth_headers,
            json={
                'description': 'Grocery Shopping',
                'amount': 125.50,
                'category': 'Food & Dining',
                'date': '2024-01-15',
                'notes': 'Weekly groceries'
            }
        )
        assert response.status_code == 201
        assert response.json['expense']['description'] == 'Grocery Shopping'

    def test_get_all_expenses(self, client, auth_headers, test_expense):
        """Test getting all expenses"""
        response = client.get('/api/expenses', headers=auth_headers)
        assert response.status_code == 200
        assert 'expenses' in response.json
        assert len(response.json['expenses']) > 0

    def test_get_expense_by_id(self, client, auth_headers, test_expense):
        """Test getting a specific expense"""
        response = client.get(f'/api/expenses/{test_expense.id}',
                              headers=auth_headers)
        assert response.status_code == 200
        assert response.json['expense']['id'] == test_expense.id

    def test_update_expense(self, client, auth_headers, test_expense):
        """Test updating an expense"""
        response = client.put(f'/api/expenses/{test_expense.id}',
            headers=auth_headers,
            json={
                'description': 'Updated Description',
                'amount': 150.00
            }
        )
        assert response.status_code == 200
        assert response.json['expense']['description'] == 'Updated Description'

    def test_delete_expense(self, client, auth_headers, test_expense):
        """Test deleting an expense"""
        response = client.delete(f'/api/expenses/{test_expense.id}',
                                 headers=auth_headers)
        assert response.status_code == 200

        # Verify deletion
        get_response = client.get(f'/api/expenses/{test_expense.id}',
                                   headers=auth_headers)
        assert get_response.status_code == 404

    def test_unauthorized_access(self, client):
        """Test accessing expenses without authentication"""
        response = client.get('/api/expenses')
        assert response.status_code == 401
