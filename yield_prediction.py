def predict_yield(crop, area):
    crop = crop.lower()

    yields = {
        "rice": 4.5,
        "wheat": 3.2,
        "maize": 5.8,
        "potato": 25,
        "tomato": 30
    }

    if crop in yields:
        return area * yields[crop]

    return None