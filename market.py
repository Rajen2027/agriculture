def get_market_price(crop):

    prices = {
        "Rice": "₹2500 / Quintal",
        "Wheat": "₹2400 / Quintal",
        "Maize": "₹2200 / Quintal",
        "Potato": "₹1800 / Quintal",
        "Tomato": "₹2500 / Quintal",
        "Unknown": "Price Not Available"
    }

    return prices.get(crop, "Price Not Available")