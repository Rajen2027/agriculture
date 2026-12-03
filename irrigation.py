def irrigation_advice(moisture, temperature):

    if moisture < 30:
        return "🚰 Irrigation Needed Immediately."

    elif moisture < 50 and temperature > 35:
        return "💧 Irrigation Recommended Today."

    elif moisture >= 50 and moisture <= 70:
        return "✅ Soil Moisture is Sufficient."

    elif moisture > 70:
        return "⚠️ Do Not Irrigate. Soil is Already Wet."

    return "No Recommendation Available."