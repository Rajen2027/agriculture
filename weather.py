import random

weather_data = {
    "kolkata": {
        "temperature": 31,
        "humidity": 72,
        "condition": "Cloudy",
        "wind": 12
    },
    "howrah": {
        "temperature": 30,
        "humidity": 75,
        "condition": "Rainy",
        "wind": 10
    },
    "durgapur": {
        "temperature": 34,
        "humidity": 55,
        "condition": "Sunny",
        "wind": 8
    },
    "siliguri": {
        "temperature": 26,
        "humidity": 80,
        "condition": "Rainy",
        "wind": 6
    },
    "midnapore": {
        "temperature": 32,
        "humidity": 65,
        "condition": "Sunny",
        "wind": 9
    }
}


def get_weather(city):

    city = city.strip().lower()

    if city in weather_data:
        return weather_data[city]

    return {
        "temperature": random.randint(25, 36),
        "humidity": random.randint(45, 90),
        "condition": random.choice(
            ["Sunny", "Cloudy", "Rainy"]
        ),
        "wind": random.randint(3, 15)
    }