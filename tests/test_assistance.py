
"""
WinterShield AI - Assistance Service Tests

Tests assistance request validation and DynamoDB interactions
using mocked tables. No real AWS records are created.
"""

import pytest

from unittest.mock import Mock

from backend.services import assistance_service


# ============================================
# 1. MOCK DYNAMODB REQUEST TABLE
# ============================================

@pytest.fixture
def mock_requests_table(monkeypatch):

    mock_table = Mock()

    monkeypatch.setattr(
        assistance_service,
        "requests_table",
        mock_table
    )

    return mock_table


# ============================================
# 2. VALID REQUEST TEST
# ============================================

def test_create_valid_assistance_request(mock_requests_table):

    request_data = {
        "resource": "Blankets",
        "quantity": 2,
        "location": "Bhubaneswar",
        "description": "Need blankets for winter."
    }

    result = assistance_service.create_assistance_request(
        request_data
    )

    assert result["request_id"].startswith("REQ-")
    assert result["resource"] == "Blankets"
    assert result["quantity"] == 2
    assert result["location"] == "Bhubaneswar"
    assert result["status"] == "DEMO_REQUEST_RECEIVED"
    assert result["is_demo"] is True

    mock_requests_table.put_item.assert_called_once()


# ============================================
# 3. INVALID RESOURCE TEST
# ============================================

def test_invalid_resource_rejected(mock_requests_table):

    request_data = {
        "resource": "Food",
        "quantity": 2,
        "location": "Bhubaneswar"
    }

    with pytest.raises(ValueError):

        assistance_service.create_assistance_request(
            request_data
        )

    mock_requests_table.put_item.assert_not_called()


# ============================================
# 4. INVALID QUANTITY TEST
# ============================================

@pytest.mark.parametrize("quantity", [0, -1, 101, True, 2.5, "2"])
def test_invalid_quantity_rejected(
    quantity,
    mock_requests_table
):

    request_data = {
        "resource": "Blankets",
        "quantity": quantity,
        "location": "Bhubaneswar"
    }

    with pytest.raises(ValueError):

        assistance_service.create_assistance_request(
            request_data
        )

    mock_requests_table.put_item.assert_not_called()


# ============================================
# 5. MISSING LOCATION TEST
# ============================================

@pytest.mark.parametrize("location", ["", "   ", None, 123])
def test_invalid_location_rejected(
    location,
    mock_requests_table
):

    request_data = {
        "resource": "Blankets",
        "quantity": 2,
        "location": location
    }

    with pytest.raises(ValueError):

        assistance_service.create_assistance_request(
            request_data
        )

    mock_requests_table.put_item.assert_not_called()


# ============================================
# 6. INVALID DESCRIPTION TEST
# ============================================

def test_invalid_description_rejected(mock_requests_table):

    request_data = {
        "resource": "Blankets",
        "quantity": 2,
        "location": "Bhubaneswar",
        "description": "A" * 501
    }

    with pytest.raises(ValueError):

        assistance_service.create_assistance_request(
            request_data
        )

    mock_requests_table.put_item.assert_not_called()


# ============================================
# 7. INVALID REQUEST DATA TEST
# ============================================

@pytest.mark.parametrize("request_data", [None, [], "invalid", 123])
def test_invalid_request_data_rejected(
    request_data,
    mock_requests_table
):

    with pytest.raises(ValueError):

        assistance_service.create_assistance_request(
            request_data
        )

    mock_requests_table.put_item.assert_not_called()


# ============================================
# 8. REQUEST ID VALIDATION TEST
# ============================================

@pytest.mark.parametrize("request_id", ["", "   ", None, 123])
def test_invalid_request_id_rejected(request_id):

    with pytest.raises(ValueError):

        assistance_service.get_request_by_id(request_id)


# ============================================
# 9. REQUEST RETRIEVAL TEST
# ============================================

def test_get_request_by_id(monkeypatch):

    mock_table = Mock()

    mock_table.get_item.return_value = {
        "Item": {
            "request_id": "REQ-123456789ABC",
            "resource": "Blankets",
            "quantity": 2,
            "status": "DEMO_REQUEST_RECEIVED",
            "is_demo": True
        }
    }

    monkeypatch.setattr(
        assistance_service,
        "requests_table",
        mock_table
    )

    result = assistance_service.get_request_by_id(
        "REQ-123456789ABC"
    )

    assert result["request_id"] == "REQ-123456789ABC"
    assert result["resource"] == "Blankets"

    mock_table.get_item.assert_called_once_with(
        Key={"request_id": "REQ-123456789ABC"}
    )


# ============================================
# 10. REQUEST NOT FOUND TEST
# ============================================

def test_request_not_found(monkeypatch):

    mock_table = Mock()

    mock_table.get_item.return_value = {}

    monkeypatch.setattr(
        assistance_service,
        "requests_table",
        mock_table
    )

    result = assistance_service.get_request_by_id(
        "REQ-UNKNOWN"
    )

    assert result is None
