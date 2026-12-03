def recommend_fertilizer(crop):
    print(crop)
    print(type(crop))
    crop = crop.lower()

    if "rice" in crop:
        return [
            "Urea",
            "DAP",
            "MOP"
        ]

    elif "wheat" in crop:
        return [
            "Urea",
            "NPK 20:20:20"
        ]

    elif "tomato" in crop:
        return [
            "Vermicompost",
            "NPK 19:19:19"
        ]

    else:
        return [
            "Organic Compost"
        ]