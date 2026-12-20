
"""
WinterShield AI - Risk Engine Tests

Tests rule-based winter risk calculations.
"""

from backend.services.risk_engine import calculate_winter_risk


# ============================================
# 1. LOW RISK TEST
# ============================================

def test_low_winter_risk():

    result = calculate_winter_risk(
        temperature=22,
        visibility=10000,
        aqi=40,
        wind_speed=10
    )

    assert result["risk_level"] == "LOW"


# ============================================
# 2. MODERATE RISK TEST
# ============================================

def test_moderate_winter_risk():

    result = calculate_winter_risk(
        temperature=8,
        visibility=5000,
        aqi=80,
        wind_speed=15
    )

    assert result["risk_level"] == "MODERATE"


# ============================================
# 3. HIGH RISK TEST
# ============================================

def test_high_winter_risk():

    result = calculate_winter_risk(
        temperature=2,
        visibility=300,
        aqi=250,
        wind_speed=45
    )

    assert result["risk_level"] == "HIGH"
