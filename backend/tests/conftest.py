"""Pytest configuration and fixtures"""
import pytest
from app import create_app, db
from app.models.user import User
from app.models.expense import Expense
from datetime import datetime, date


@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('testing')

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Create test CLI runner"""
    return app.test_cli_runner()


@pytest.fixture
def test_user(app):
    """Create a test user"""
    user = User(username='testuser', email='test@example.com')
    user.set_password('testpassword123')
    db.session.add(user)
    db.session.commit()
    return user


@pytest.fixture
def auth_headers(client, test_user):
    """Get authentication headers for test user"""
    response = client.post('/api/auth/login', json={
        'username': 'testuser',
        'password': 'testpassword123'
    })
    token = response.json['access_token']
    return {'Authorization': f'Bearer {token}'}


@pytest.fixture
def test_expense(app, test_user):
    """Create a test expense"""
    expense = Expense(
        user_id=test_user.id,
        description='Test Grocery Shopping',
        amount=125.50,
        category='Food & Dining',
        date=date(2024, 1, 15),
        notes='Test expense'
    )
    db.session.add(expense)
    db.session.commit()
    return expense
