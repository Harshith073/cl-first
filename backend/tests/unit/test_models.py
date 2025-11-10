"""Unit tests for database models"""
import pytest
from datetime import date
from app.models.user import User
from app.models.expense import Expense


class TestUserModel:
    """Tests for User model"""

    def test_create_user(self, app):
        """Test user creation"""
        user = User(username='newuser', email='new@example.com')
        user.set_password('password123')
        assert user.username == 'newuser'
        assert user.email == 'new@example.com'
        assert user.password_hash is not None

    def test_password_hashing(self, app):
        """Test password hashing and verification"""
        user = User(username='testuser', email='test@example.com')
        user.set_password('secret')
        assert user.check_password('secret')
        assert not user.check_password('wrong')

    def test_user_to_dict(self, test_user):
        """Test user serialization"""
        user_dict = test_user.to_dict()
        assert user_dict['username'] == 'testuser'
        assert user_dict['email'] == 'test@example.com'
        assert 'password_hash' not in user_dict


class TestExpenseModel:
    """Tests for Expense model"""

    def test_create_expense(self, app, test_user):
        """Test expense creation"""
        expense = Expense(
            user_id=test_user.id,
            description='Coffee',
            amount=4.50,
            category='Food & Dining',
            date=date.today()
        )
        assert expense.description == 'Coffee'
        assert expense.amount == 4.50

    def test_expense_to_dict(self, test_expense):
        """Test expense serialization"""
        expense_dict = test_expense.to_dict()
        assert expense_dict['description'] == 'Test Grocery Shopping'
        assert expense_dict['amount'] == 125.50
        assert expense_dict['category'] == 'Food & Dining'
