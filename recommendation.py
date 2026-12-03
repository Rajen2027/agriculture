def farming_advice(weather):

    advice = []

    # Temperature
    if weather["temperature"] >= 35:
        advice.append("🌞 Temperature is very high. Irrigate your crops regularly.")

    elif weather["temperature"] <= 15:
        advice.append("🥶 Low temperature detected. Protect sensitive crops.")

    else:
        advice.append("✅ Temperature is suitable for crop growth.")

    # Humidity
    if weather["humidity"] >= 80:
        advice.append("💧 High humidity. Monitor crops for fungal diseases.")

    elif weather["humidity"] <= 30:
        advice.append("🌵 Humidity is low. Increase irrigation if required.")

    # Weather Condition
    condition = weather["condition"].lower()

    if "rain" in condition:
        advice.append("🌧 Rain expected. Avoid pesticide spraying today.")

    elif "cloud" in condition:
        advice.append("☁ Cloudy weather. Monitor crop moisture.")

    elif "clear" in condition:
        advice.append("☀ Clear sky. Good day for farming activities.")

    # Wind
    if weather["wind"] > 10:
        advice.append("🌬 Strong wind detected. Avoid spraying pesticides or fertilizers.")

    if len(advice) == 0:
        advice.append("🌱 Weather conditions are normal for farming.")

    return advice