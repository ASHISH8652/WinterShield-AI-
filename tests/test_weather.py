
"""
WinterShield AI - Backend API Tests

Tests the basic health endpoint.
"""

from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


# ============================================
# 1. HEALTH CHECK TEST
# ============================================

def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"

    assert data["project"] == "WinterShield AI"
