def ask_ai(question):
    if not question.strip():
        return "Please enter a farming question."

    return f"""
🌾 Farming Advice

Your Question:
{question}

Recommendation:
- Use healthy certified seeds.
-  Irrigate according to soil moisture.
-  Apply balanced fertilizer based on soil testing.
-  Regularly inspect crops for pests and diseases.
-  Contact your local agriculture office for region-specific guidance.
"""