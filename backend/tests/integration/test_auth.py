"""Integration tests for authentication endpoints"""
import pytest


class TestAuthEndpoints:
    """Tests for authentication API endpoints"""

    def test_register_success(self, client):
        """Test successful user registration"""
        response = client.post('/api/auth/register', json={
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'password123'
        })
        assert response.status_code == 201
        assert 'access_token' in response.json
        assert 'user' in response.json

    def test_register_duplicate_username(self, client, test_user):
        """Test registration with existing username"""
        response = client.post('/api/auth/register', json={
            'username': 'testuser',
            'email': 'different@example.com',
            'password': 'password123'
        })
        assert response.status_code == 409
        assert 'error' in response.json

    def test_register_invalid_data(self, client):
        """Test registration with invalid data"""
        response = client.post('/api/auth/register', json={
            'username': 'test',
            'password': '123'  # Too short
        })
        assert response.status_code == 400

    def test_login_success(self, client, test_user):
        """Test successful login"""
        response = client.post('/api/auth/login', json={
            'username': 'testuser',
            'password': 'testpassword123'
        })
        assert response.status_code == 200
        assert 'access_token' in response.json
        assert 'refresh_token' in response.json

    def test_login_invalid_credentials(self, client, test_user):
        """Test login with invalid credentials"""
        response = client.post('/api/auth/login', json={
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        assert response.status_code == 401

    def test_get_current_user(self, client, auth_headers):
        """Test getting current user info"""
        response = client.get('/api/auth/me', headers=auth_headers)
        assert response.status_code == 200
        assert response.json['user']['username'] == 'testuser'

    def test_refresh_token(self, client, test_user):
        """Test token refresh"""
        # Login to get refresh token
        login_response = client.post('/api/auth/login', json={
            'username': 'testuser',
            'password': 'testpassword123'
        })
        refresh_token = login_response.json['refresh_token']

        # Refresh token
        response = client.post('/api/auth/refresh',
                               headers={'Authorization': f'Bearer {refresh_token}'})
        assert response.status_code == 200
        assert 'access_token' in response.json
