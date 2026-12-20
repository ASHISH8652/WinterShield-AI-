
"""
WinterShield AI - Context-Aware Local Safety Assistant

Provides rule-based winter safety responses when
Amazon Bedrock is temporarily unavailable.

Uses dashboard environmental readings when supplied.
This is a local rule-based assistant, not a generative AI model.
"""

import re


# ============================================
# 1. ENVIRONMENTAL CONTEXT ANALYSIS
# ============================================

def analyse_environment(environmental_context):

    if not isinstance(environmental_context, dict):
        return []

    findings = []

    def get_number(key):

        value = environmental_context.get(key)

        if isinstance(value, bool):
            return None

        try:
            return float(value) if value is not None else None

        except (TypeError, ValueError):
            return None

    temperature = get_number("temperature")
    visibility = get_number("visibility")
    aqi = get_number("aqi")
    wind_speed = get_number("wind_speed")

    if temperature is not None:

        if temperature < 5:

            findings.append(
                f"Temperature: {temperature:.1f}°C — very cold conditions. "
                "Wear several warm layers and limit prolonged exposure."
            )

        elif temperature < 10:

            findings.append(
                f"Temperature: {temperature:.1f}°C — cold conditions. "
                "Wear warm clothing and protect your hands and head."
            )

        elif temperature < 15:

            findings.append(
                f"Temperature: {temperature:.1f}°C — cool conditions. "
                "Consider wearing an extra layer outdoors."
            )

        else:

            findings.append(
                f"Temperature: {temperature:.1f}°C."
            )

    if visibility is not None:

        if visibility < 500:

            findings.append(
                f"Visibility: {visibility:.0f} metres — extremely reduced "
                "estimated visibility. Avoid unnecessary travel."
            )

        elif visibility < 1000:

            findings.append(
                f"Visibility: {visibility:.0f} metres — low estimated "
                "visibility. Take extra care if travelling."
            )

        elif visibility < 3000:

            findings.append(
                f"Visibility: {visibility:.0f} metres — reduced estimated "
                "visibility. Allow extra travel time."
            )

        else:

            findings.append(
                f"Visibility: {visibility:.0f} metres."
            )

    if aqi is not None:

        if aqi > 300:

            findings.append(
                f"US AQI: {aqi:.0f} — hazardous air quality. "
                "Avoid outdoor exertion and follow official health advisories."
            )

        elif aqi > 200:

            findings.append(
                f"US AQI: {aqi:.0f} — very unhealthy air quality. "
                "Reduce outdoor exposure."
            )

        elif aqi > 150:

            findings.append(
                f"US AQI: {aqi:.0f} — unhealthy air quality. "
                "Reduce prolonged outdoor activity."
            )

        elif aqi > 100:

            findings.append(
                f"US AQI: {aqi:.0f} — unhealthy for sensitive groups. "
                "Sensitive individuals should reduce outdoor exertion."
            )

        elif aqi > 50:

            findings.append(
                f"US AQI: {aqi:.0f} — moderate air quality."
            )

        else:

            findings.append(
                f"US AQI: {aqi:.0f} — good air quality."
            )

    if wind_speed is not None:

        if wind_speed >= 40:

            findings.append(
                f"Wind speed: {wind_speed:.1f} km/h — strong winds. "
                "Take care outdoors and follow local weather advisories."
            )

        elif wind_speed >= 30:

            findings.append(
                f"Wind speed: {wind_speed:.1f} km/h — relatively strong winds."
            )

        else:

            findings.append(
                f"Wind speed: {wind_speed:.1f} km/h."
            )

    risk_level = environmental_context.get("risk_level")

    if isinstance(risk_level, str) and risk_level.strip():

        findings.append(
            f"Dashboard winter risk assessment: {risk_level.upper()}."
        )

    return findings


# ============================================
# 2. RESPONSE GENERATION
# ============================================

def get_fallback_response(
    user_message,
    conversation_history=None,
    environmental_context=None
):

    if not isinstance(user_message, str) or not user_message.strip():

        raise ValueError("Please enter a valid message.")

    message = user_message.strip().lower()

    findings = analyse_environment(environmental_context)

    location = None

    if isinstance(environmental_context, dict):

        location = environmental_context.get("location")

    context_header = ""

    if findings:

        context_header = "Dashboard environmental readings:\n"

        if isinstance(location, str) and location.strip():

            context_header += f"Location: {location}\n"

        context_header += "\n".join(
            f"- {finding}" for finding in findings
        )

        context_header += (
            "\n\nNote: These are dashboard estimates, not "
            "guaranteed real-time road or personal exposure conditions."
        )

    no_data_notice = (
        "\n\nThe dashboard has not supplied environmental readings "
        "for this response."
        if not findings else ""
    )

    # ============================================
    # 3. ODIA LANGUAGE
    # ============================================

    is_odia = bool(re.search(r"[\u0B00-\u0B7F]", user_message))

    if is_odia:

        answer = (
            "ନମସ୍କାର! ମୁଁ WinterShield AI। "
            "ଶୀତ ଋତୁରେ ଗରମ ପୋଷାକ ପିନ୍ଧନ୍ତୁ, "
            "ଘନ କୁହୁଡ଼ିରେ ଅତ୍ୟାବଶ୍ୟକ ନହେଲେ ଯାତ୍ରା ଏଡ଼ାନ୍ତୁ "
            "ଏବଂ ବାୟୁ ପ୍ରଦୂଷଣ ଅଧିକ ଥିଲେ ବାହାରେ କମ୍ ସମୟ ରୁହନ୍ତୁ।"
        )

        if context_header:

            answer += "\n\n" + context_header

    # ============================================
    # 4. GREETINGS
    # ============================================

    elif any(word in message for word in [
        "hello", "hi", "hey", "good morning",
        "good evening", "namaste"
    ]):

        answer = (
            "Hello! Welcome to WinterShield AI.\n\n"
            "I can help with cold weather, fog, air quality, "
            "winter travel and winter assistance.\n\n"
            "I can also interpret environmental readings "
            "received from your dashboard."
        )

        if context_header:

            answer += "\n\n" + context_header

    # ============================================
    # 5. AIR QUALITY
    # ============================================

    elif any(word in message for word in [
        "aqi", "air quality", "pollution",
        "polluted", "smog", "bad air"
    ]):

        answer = (
            "Air quality precautions:\n\n"
            "1. Reduce prolonged outdoor activities when pollution is high.\n"
            "2. Children, older adults and sensitive individuals "
            "should take extra care.\n"
            "3. Consider a well-fitting particulate respirator "
            "when outdoor exposure is unavoidable.\n"
            "4. Keep indoor air as clean as possible.\n"
            "5. Follow official local air-quality advisories."
        )

        if findings:

            answer += "\n\n" + context_header

        else:

            answer += no_data_notice

    # ============================================
    # 6. FOG AND VISIBILITY
    # ============================================

    elif any(word in message for word in [
        "fog", "foggy", "mist",
        "visibility", "dense fog"
    ]):

        answer = (
            "Fog and visibility precautions:\n\n"
            "1. Avoid unnecessary travel during dense fog.\n"
            "2. Reduce vehicle speed and maintain extra distance.\n"
            "3. Use appropriate vehicle lights.\n"
            "4. Avoid sudden braking and overtaking.\n"
            "5. Follow official traffic and weather advisories."
        )

        if findings:

            answer += "\n\n" + context_header

        else:

            answer += no_data_notice

        answer += (
            "\n\nA weather-model visibility estimate does not "
            "guarantee actual road visibility."
        )

    # ============================================
    # 7. COLD WEATHER
    # ============================================

    elif any(word in message for word in [
        "cold", "winter", "temperature",
        "chilly", "chill", "hypothermia"
    ]):

        answer = (
            "Cold weather precautions:\n\n"
            "1. Wear warm, layered clothing.\n"
            "2. Protect your head, hands and feet.\n"
            "3. Keep yourself and your living space dry.\n"
            "4. Check on children, older adults and vulnerable people.\n"
            "5. Avoid prolonged exposure to extreme cold.\n"
            "6. Seek urgent medical help if someone develops "
            "confusion, severe drowsiness or other signs of "
            "serious cold exposure."
        )

        if findings:

            answer += "\n\n" + context_header

        else:

            answer += no_data_notice

    # ============================================
    # 8. TRAVEL SAFETY
    # ============================================

    elif any(word in message for word in [
        "travel", "drive", "driving",
        "road", "journey", "commute"
    ]):

        answer = (
            "Winter travel precautions:\n\n"
            "1. Check official weather and traffic alerts.\n"
            "2. Avoid unnecessary travel during dense fog.\n"
            "3. Drive slowly and maintain a safe distance.\n"
            "4. Carry warm clothing and drinking water.\n"
            "5. Inform someone about your journey."
        )

        if findings:

            answer += "\n\n" + context_header

        else:

            answer += no_data_notice

        answer += (
            "\n\nThis assistant cannot verify whether a particular "
            "route is currently safe."
        )

    # ============================================
    # 9. WINTER ASSISTANCE
    # ============================================

    elif any(word in message for word in [
        "blanket", "warm clothes", "shelter",
        "assistance", "help", "clothing",
        "winter resources"
    ]):

        answer = (
            "You can explore the WinterShield Help Network "
            "on the dashboard.\n\n"
            "It currently contains demonstration assistance "
            "centres and sample inventory. You can submit a "
            "demonstration assistance request and track its ID.\n\n"
            "Important: These records are not verified real-world "
            "services, and submitting a request does not arrange "
            "actual delivery."
        )

    # ============================================
    # 10. GENERAL WINTER SAFETY
    # ============================================

    else:

        if findings:

            location_text = ""

            if isinstance(environmental_context, dict):

                location = environmental_context.get("location")

                if isinstance(location, str) and location.strip():

                    location_text = f"Location: {location}\n\n"

            answer = (
                "Based on your current dashboard readings, "
                "here are the precautions you should take:\n\n"
                + location_text
                + "\n".join(
                    f"{index}. {finding}"
                    for index, finding in enumerate(findings, start=1)
                )
                + "\n\nAdditional precautions:\n"
                "1. Check official local weather and air-quality advisories.\n"
                "2. Avoid unnecessary outdoor exposure when conditions are poor.\n"
                "3. Keep warm clothing and drinking water available.\n"
                "4. Recheck environmental readings before travelling.\n\n"
                "These readings are estimates and do not guarantee "
                "personal safety or actual road conditions."
            )

        else:

            answer = (
                "I can help with these winter safety topics:\n\n"
                "- Cold weather precautions\n"
                "- Fog and visibility safety\n"
                "- Air quality and pollution\n"
                "- Winter travel precautions\n"
                "- Blankets and warm clothing assistance\n\n"
                "Try asking: 'Based on my current environmental "
                "conditions, what precautions should I take?'"
            )

            answer += no_data_notice

    # ============================================
    # 11. RETURN RESPONSE
    # ============================================

    return {
        "success": True,
        "assistant": "WinterShield AI",
        "response": answer,
        "model": "local-rule-based-fallback",
        "mode": "LOCAL_FALLBACK",
        "notice": (
            "Amazon Bedrock is currently unavailable. "
            "This response was generated using predefined "
            "rules and, when available, dashboard environmental readings."
        )
    }
