def analyze_soil(ph, moisture):
    result = ""

    if ph < 6:
        result += "🌱 Soil is acidic.\n"
    elif ph > 7.5:
        result += "🌱 Soil is alkaline.\n"
    else:
        result += "🌱 Soil pH is good.\n"

    if moisture < 30:
        result += "💧 Soil is dry. Irrigation recommended."
    elif moisture > 70:
        result += "💧 Soil is too wet."
    else:
        result += "💧 Soil moisture is normal."

    return result