
"""
WinterShield AI - AI Assistant Tests

Tests the local rule-based fallback assistant.
"""

import pytest

from backend.services.fallback_ai_service import (
    get_fallback_response,
    analyse_environment
)


# ============================================
# 1. FOG SAFETY TEST
# ============================================

def test_fog_safety_response():

    result = get_fallback_response(
        "What precautions should I take during dense fog?"
    )

    assert result["success"] is True
    assert result["mode"] == "LOCAL_FALLBACK"
    assert "fog" in result["response"].lower()


# ============================================
# 2. ENVIRONMENTAL CONTEXT TEST
# ============================================

def test_environmental_context():

    context = {
        "temperature": 8.5,
        "visibility": 650,
        "aqi": 182,
        "wind_speed": 35,
        "risk_level": "HIGH"
    }

    findings = analyse_environment(context)

    assert any("8.5" in item for item in findings)
    assert any("650" in item for item in findings)
    assert any("182" in item for item in findings)
    assert any("35.0" in item for item in findings)
    assert any("HIGH" in item for item in findings)


# ============================================
# 3. CONTEXT-AWARE RESPONSE TEST
# ============================================

def test_context_aware_response():

    context = {
        "location": "Bhubaneswar, Odisha",
        "temperature": 8.5,
        "visibility": 650,
        "aqi": 182,
        "wind_speed": 35,
        "risk_level": "HIGH"
    }

    result = get_fallback_response(
        "What precautions should I take?",
        environmental_context=context
    )

    assert result["success"] is True
    assert result["mode"] == "LOCAL_FALLBACK"
    assert "Bhubaneswar" in result["response"]
    assert "650" in result["response"]
    assert "182" in result["response"]


# ============================================
# 4. EMPTY MESSAGE VALIDATION TEST
# ============================================

def test_empty_message_rejected():

    with pytest.raises(ValueError):

        get_fallback_response("")


# ============================================
# 5. GENERAL QUESTION TEST
# ============================================

def test_general_question():

    result = get_fallback_response(
        "What precautions should I take?"
    )

    assert result["success"] is True
    assert "winter safety" in result["response"].lower()
