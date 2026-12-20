
"""
WinterShield AI - Winter Risk Engine

Prototype rule-based environmental risk assessment.

These thresholds are illustrative project rules,
not official government warning thresholds.
"""

def calculate_winter_risk(
    temperature,
    visibility,
    aqi,
    wind_speed
):
    risk_score = 0
    reasons = []
    precautions = []
    indicators = {}

    # 1. Temperature assessment
    if temperature < 5:
        points = 3
        reasons.append("Extremely low temperature detected.")
        precautions.append(
            "Wear adequate warm clothing and limit prolonged cold exposure."
        )
    elif temperature < 10:
        points = 2
        reasons.append("Very low temperature detected.")
        precautions.append(
            "Wear suitable warm clothing and protect yourself from cold."
        )
    elif temperature < 15:
        points = 1
        reasons.append("Cool temperature conditions detected.")
        precautions.append(
            "Consider wearing an additional layer of clothing."
        )
    else:
        points = 0

    indicators["temperature"] = points
    risk_score += points

    # 2. Visibility assessment
    if visibility < 500:
        points = 3
        reasons.append("Extremely poor visibility detected.")
        precautions.append(
            "Avoid unnecessary travel during extremely poor visibility."
        )
    elif visibility < 1000:
        points = 2
        reasons.append("Very poor visibility detected.")
        precautions.append(
            "Avoid unnecessary travel and follow local travel advisories."
        )
    elif visibility < 3000:
        points = 1
        reasons.append("Reduced visibility detected.")
        precautions.append(
            "Remain cautious while travelling."
        )
    else:
        points = 0

    indicators["visibility"] = points
    risk_score += points

    # 3. Air quality assessment (US AQI)
    if aqi > 300:
        points = 3
        reasons.append("Hazardous air quality detected.")
        precautions.append(
            "Minimize outdoor exposure and follow official health advisories."
        )
    elif aqi > 200:
        points = 2
        reasons.append("Very unhealthy air quality detected.")
        precautions.append(
            "Reduce outdoor activity and follow local air-quality advisories."
        )
    elif aqi >= 151:
        points = 2
        reasons.append("Unhealthy air quality detected.")
        precautions.append(
            "Reduce prolonged outdoor exposure, especially for sensitive groups."
        )
    elif aqi >= 101:
        points = 1
        reasons.append("Air quality may affect sensitive groups.")
        precautions.append(
            "Sensitive individuals should consider limiting prolonged outdoor activity."
        )
    else:
        points = 0

    indicators["air_quality"] = points
    risk_score += points

    # 4. Wind speed assessment
    if wind_speed >= 40:
        points = 2
        reasons.append("Very strong wind conditions detected.")
        precautions.append(
            "Take precautions around trees and temporary structures."
        )
    elif wind_speed >= 30:
        points = 1
        reasons.append("Strong wind conditions detected.")
        precautions.append(
            "Remain cautious around trees and temporary structures."
        )
    else:
        points = 0

    indicators["wind"] = points
    risk_score += points

    # 5. Overall risk classification
    if risk_score >= 5:
        risk_level = "HIGH"
    elif risk_score >= 2:
        risk_level = "MODERATE"
    else:
        risk_level = "LOW"

    # Default messages
    if not reasons:
        reasons.append(
            "No elevated risk indicators detected by this prototype."
        )

    if not precautions:
        precautions.append(
            "Continue monitoring local weather and official advisories."
        )

    return {
        "risk_level": risk_level,
        "risk_score": risk_score,
        "indicators": indicators,
        "reasons": reasons,
        "precautions": precautions
    }
