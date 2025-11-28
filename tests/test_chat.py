"""Tests for the Chat API"""
import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_endpoint():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "ollama_connected" in data
    assert data["status"] == "ok"


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data
    assert "endpoints" in data


def test_chat_empty_message():
    """Test chat with empty message - should return validation error"""
    response = client.post("/chat", json={"message": ""})
    assert response.status_code == 422  # Validation error


def test_chat_valid_message():
    """Test chat with valid message"""
    response = client.post("/chat", json={"message": "Hello"})
    # Will fail if Ollama is not running, which is expected in test environment
    # Just check that it either succeeds or gives a service unavailable error
    assert response.status_code in [200, 503]


def test_chat_response_format():
    """Test that chat response has correct format"""
    response = client.post("/chat", json={"message": "Olá"})
    if response.status_code == 200:
        data = response.json()
        assert "response" in data
        assert isinstance(data["response"], str)


def test_chat_missing_message_field():
    """Test chat without message field - should return validation error"""
    response = client.post("/chat", json={})
    assert response.status_code == 422
