
from backend.services.risk_engine import calculate_winter_risk


# Example winter conditions
result = calculate_winter_risk(
    temperature=6,
    visibility=300,
    aqi=220,
    wind_speed=35
)

print("\n===== WINTERSHIELD AI =====")
print("Winter Risk Assessment")
print("=========================")

print("Risk Level:", result["risk_level"])
print("Risk Score:", result["risk_score"])

print("\nRisk Reasons:")
for reason in result["reasons"]:
    print("-", reason)

print("\nRecommended Precautions:")
for precaution in result["precautions"]:
    print("-", precaution)
